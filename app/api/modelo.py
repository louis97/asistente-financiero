"""Carga y predicción del modelo técnico (probabilidad de que el precio toque la entrada en 60 sesiones)."""
import json
import threading

import joblib
import numpy as np
import pandas as pd
import sklearn

from app.api import config
import comunes as cm   # noqa: E402  (config agrega notebooks/ al sys.path)

CLAVES_META = ["algoritmo", "variables", "k_grid", "cortes_decil_sigma", "tasa_ref_por_decil_k",
               "calibracion_prueba", "version_sklearn"]
TOL_P = 1e-9                                  # tolerancia al comparar probabilidades (la misma hoja puede diferir en el último bit)
_cache: tuple | None = None
_lock = threading.Lock()


def cargar_modelo() -> tuple:
    """(pipeline, metadata); se carga una vez. Detiene el arranque con un mensaje claro si algo no coincide."""
    global _cache
    with _lock:
        if _cache is not None:
            return _cache
        ruta_meta, ruta_mod = config.MODELO_DIR / "metadata.json", config.MODELO_DIR / "modelo.joblib"
        if not ruta_meta.exists() or not ruta_mod.exists():
            raise RuntimeError(f"Falta el modelo en {config.MODELO_DIR} (modelo.joblib y metadata.json)")
        meta = json.loads(ruta_meta.read_text(encoding="utf-8"))
        for clave in CLAVES_META:
            if clave not in meta:
                raise RuntimeError(f"metadata.json no tiene la clave «{clave}»")
        if list(meta["variables"]) != list(cm.VARIABLES):
            raise RuntimeError(f"Las variables del modelo {meta['variables']} no coinciden con las de comunes.py {cm.VARIABLES}")
        if meta["version_sklearn"] != sklearn.__version__:
            raise RuntimeError(f"La versión de scikit-learn del modelo ({meta['version_sklearn']}) no coincide con la instalada "
                               f"({sklearn.__version__}); reentrene el modelo o instale esa versión")
        pipe = joblib.load(ruta_mod)
        _agregar_p_media(pipe, meta)
        meta["escalera"] = _escalera(pipe, meta)
        _cache = (pipe, meta)
        return _cache


def n_hojas(pipe) -> int | None:
    """Hojas del árbol de decisión del pipeline; None si el algoritmo ganador no es un árbol."""
    paso = pipe.steps[-1][1]
    return int(paso.get_n_leaves()) if hasattr(paso, "get_n_leaves") else None


def _agregar_p_media(pipe, meta: dict) -> None:
    """Agrega `p_media` (el valor que dio el modelo en cada tramo de la prueba) a `calibracion_prueba`, sin reejecutar nb07.
    Con un árbol cada tramo es una hoja: se toma el valor de las hojas, de menor a mayor, y se asigna a los tramos en orden.
    Se comprueba que cada hoja caiga dentro de su tramo y, con tolerancia (no con igualdad), que coincida con `p_media` de
    data/resultados/nb07.json; si algo no coincide el arranque se detiene. Si el algoritmo no es un árbol no se inventa."""
    paso = pipe.steps[-1][1]
    tramos = meta["calibracion_prueba"]
    if n_hojas(pipe) != len(tramos):
        return
    arbol = paso.tree_
    hojas = np.flatnonzero(arbol.children_left == -1)
    valor = arbol.value[hojas, 0, :]
    p_hojas = np.sort(valor[:, 1] / valor.sum(axis=1))
    for t, p in zip(tramos, p_hojas):
        if not (t["tramo_lo"] - TOL_P <= p <= t["tramo_hi"] + TOL_P):
            raise RuntimeError(f"La hoja {p:.4f} del árbol no cae en su tramo [{t['tramo_lo']:.4f}; {t['tramo_hi']:.4f}] de metadata.json")
        t["p_media"] = float(p)
    try:
        ref = json.loads((config.ROOT / "data" / "resultados" / "nb07.json").read_text(encoding="utf-8"))["calibracion"]["arbol"]["tramos"]
    except (OSError, KeyError, ValueError):
        return                                                       # sin nb07.json no hay con qué comparar; las hojas ya cumplen su tramo
    if len(ref) != len(tramos) or not np.allclose([r["p_media"] for r in ref], p_hojas, atol=TOL_P):
        raise RuntimeError("Las hojas del árbol no coinciden con p_media de data/resultados/nb07.json")


def _escalera(pipe, meta: dict) -> dict | None:
    """Datos de la frase «el árbol es una escalera en k»: umbrales del árbol en k (des-estandarizados con el scaler del pipeline),
    tasa de toque de la prueba por k y AUC dentro de cada k (árbol y línea base), todo de nb07.json. None si no hay árbol de 4 hojas
    o si nb07.json no coincide con la rejilla del modelo (la pantalla omite entonces la frase)."""
    if n_hojas(pipe) != 4:
        return None
    try:
        nb = json.loads((config.ROOT / "data" / "resultados" / "nb07.json").read_text(encoding="utf-8"))
        tasa = {k: v["tasa_toque"] for k, v in nb["prueba"]["arbol"]["por_k"].items()}
        auc = {"arbol": nb["auc_dentro_de_k"]["Árbol"], "linea_base": nb["auc_dentro_de_k"]["Línea base decil × k"]}
    except (OSError, KeyError, ValueError, TypeError):
        return None
    if sorted(float(k) for k in tasa) != sorted(float(k) for k in meta["k_grid"]):
        return None
    escala, arbol = pipe.steps[0][1], pipe.steps[-1][1].tree_
    i = list(cm.VARIABLES).index("k")
    umbrales = arbol.threshold[(arbol.feature == i) & (arbol.children_left != -1)]
    return {"cortes_k": sorted(float(u * escala.scale_[i] + escala.mean_[i]) for u in umbrales),
            "tasa_toque_por_k": tasa, "auc_por_k": auc}


def k_rejilla(k: float, meta: dict) -> float:
    """El k de la rejilla de entrenamiento más cercano."""
    grilla = np.array(meta["k_grid"], dtype=float)
    return float(grilla[np.argmin(np.abs(grilla - k))])


def prob_toque(pipe, fila_variables: dict, k: float) -> float:
    """predict_proba del pipeline con las variables de la última fila del panel y el k del nivel."""
    X = pd.DataFrame([{**fila_variables, "k": k}])[list(cm.VARIABLES)]
    return float(pipe.predict_proba(X)[:, 1][0])


def linea_base(sigma252: float, k: float, meta: dict) -> float:
    """Tasa de toque del entrenamiento en el decil de σ252 de hoy y en el k de la rejilla más cercano."""
    cortes = np.asarray(meta["cortes_decil_sigma"], dtype=float)
    decil = int(np.searchsorted(cortes, sigma252, side="left"))          # (a, b]: igual que pd.cut del entrenamiento
    return float(meta["tasa_ref_por_decil_k"][str(k_rejilla(k, meta))][decil])


def ic_prob(prob: float, meta: dict) -> tuple[float, float]:
    """IC95 de la tasa observada en la prueba para el tramo de probabilidad donde cae `prob` (no envuelve a `prob`)."""
    tramos = meta["calibracion_prueba"]
    for t in tramos:
        if prob <= t["tramo_hi"] + TOL_P:
            return float(t["ic_lo"]), float(t["ic_hi"])
    return float(tramos[-1]["ic_lo"]), float(tramos[-1]["ic_hi"])


def simulacion_prueba() -> dict | None:
    """Evaluación de la simulación de las salidas en la prueba (fuente única: data/resultados/nb08.json).
    Devuelve, por distancia k (en volatilidades), lo que dijo la simulación, lo que pasó y la mejora frente a la referencia.
    Si el archivo falta o no tiene la forma esperada devuelve None (la pantalla dice «sin datos de evaluación»)."""
    try:
        res = json.loads((config.ROOT / "data" / "resultados" / "nb08.json").read_text(encoding="utf-8"))
        prueba = res["evaluacion_simulacion"]["prueba"]
        return {"horizonte_semanas": cm.SIM_HORIZONTE_SEMANAS,
                "por_k": [{"k": float(k), "prob_media": v["prob_media"], "tasa_obs": v["tasa_obs"], "bss": v["bss"],
                           "bss_ic95": v["ic"]["bss"][1:], "n_origenes": v["n_origenes"], "calibracion": v["calibracion"]}
                          for k, v in sorted(prueba.items(), key=lambda kv: float(kv[0]))],
                "diferencia_por_empresa": res.get("diferencia_por_empresa_prueba")}      # dijo − pasó por empresa y en conjunto; None si no está
    except (OSError, KeyError, ValueError, TypeError, IndexError):
        return None
