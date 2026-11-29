"""Secciones de la pantalla. Aquí solo se presenta: todo cálculo (lecturas, riesgo, modelo) viene de la API."""
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
import pandas as pd
import streamlit as st

from app.dashboard.cliente import ErrorAcceso, ErrorServicio, ErrorValidacion
from app.dashboard.textos import (ALGORITMOS, COMO_LEER_SIMULACION, COMO_LEER_TECNICA, ESCALERA_ARBOL, NOMBRES_NIVEL, TOOLTIP_AUC_ESCALERA, DISCLAIMER, GLOSARIO_BOLSILLO,
                                  LEYENDA_ASESORIA, NOTA_FUNDAMENTAL, PERIODO_PRUEBA, PREGUNTAS, SUBTITULO_BANNER, TOOLTIPS, VOL_52S)

# Paleta del mockup (validada con el validador de dataviz: azul y naranja separables con visión normal y con daltonismo)
AZUL, NARANJA = "#1f6aa5", "#c2571a"
FONDO_AZUL, FONDO_NARANJA, TINTA = "#e6f0f9", "#fbece2", "#1b2a38"
VERDE, ROJO = "#2e7d32", "#b00020"
SIN_DATO = "no disponible"


# ------------------------------------------------------------------ formato (coma decimal, punto de miles)
def _es(texto: str) -> str:
    return texto.replace(",", "_").replace(".", ",").replace("_", ".")


def num(x, dec=2, sufijo=""):
    return SIN_DATO if x is None else _es(f"{x:,.{dec}f}").replace("-", "−") + sufijo


def pct(x, dec=None):
    """Fracción → «21 %»; con un decimal si es menor que 10 %."""
    if x is None:
        return SIN_DATO
    d = dec if dec is not None else (1 if abs(x) < 0.1 else 0)
    return _es(f"{x * 100:.{d}f}").replace("-", "−") + " %"


def usd(x):
    return "$" + num(x, 2)


def rango(lo, hi):
    if lo is None or hi is None:
        return SIN_DATO
    d = 1 if min(abs(lo), abs(hi)) < 0.1 else 0                    # mismos decimales en los dos extremos
    return f"{pct(lo, d)[:-2]}–{pct(hi, d)}"


def pctil(x):
    return None if x is None else ("p100 (máx.)" if round(x * 100) == 100 else f"p{round(x * 100)}")


def _nombre(n):
    return n["nombre"][:1].upper() + n["nombre"][1:]


# ------------------------------------------------------------------ banner, encabezado y avisos
def banner():
    st.markdown(f":red[**{DISCLAIMER}** {SUBTITULO_BANNER}]")     # el color :red[] se adapta al tema claro u oscuro
    st.caption(LEYENDA_ASESORIA)


def _instantanea(fuente):
    return "datos de la instantánea, no de la actualización diaria" if fuente == "snapshot" else "datos de la actualización diaria"


def encabezado(res):
    lec = res["lecturas"]
    pe, pb = lec["pe_actual"], lec["pb_actual"]
    izq, der = st.columns([4, 1.3])
    izq.markdown(f"### {lec['ticker']}  |  Precio: {usd(lec['precio'])}  |  P/E (TTM): "
                 f"{num(pe, 1, 'x')}  |  P/B: {num(pb, 1, 'x')}", help=TOOLTIPS["P/E"] + " " + TOOLTIPS["P/B"])
    if lec["industria_validada"]:
        der.markdown(f"<span style='background:{VERDE};color:white;padding:4px 10px;border-radius:6px;font-weight:700'>"
                     f"Industria: consumo defensivo (industria piloto)</span>", unsafe_allow_html=True)
    else:
        der.markdown(f"<span style='background:{ROJO};color:white;padding:4px 10px;border-radius:6px;font-weight:700'>"
                     f"industria no validada</span>", unsafe_allow_html=True)
    st.markdown(f"**Datos al {lec['fecha_dato']}** · {_instantanea(lec['fuente_datos'])}")
    if res["origen"] == "ejemplo":
        st.caption("Niveles de ejemplo (-20 %, -12 %, -4 %, +8 %, +16 % y +28 % del precio actual); no son una sugerencia. "
                   "Cámbialos abajo, en «Editar niveles».")
    elif res["origen"] == "guardados":
        st.caption("Niveles guardados por ti.")


def avisos(res):
    lec = res["lecturas"]
    if res["acceso"] == "invalido":
        st.error("Credenciales inválidas")
    for a in lec["advertencias"]:
        st.warning(a)
    if any((n.get("tecnica") or {}).get("fuera_rango") for n in lec["niveles"]):
        st.caption(TOOLTIPS["fuera del rango entrenado"])      # una sola explicación general; cada aviso trae las cifras del nivel
    for a in res.get("avisos", []):
        st.warning(a)
    if not lec["industria_validada"]:
        st.warning("Industria no validada: el modelo técnico y la simulación no se han probado en esta industria, "
                   "así que las probabilidades de las dos últimas columnas llevan esta advertencia. "
                   "La lectura fundamental y el panel de riesgo sí se muestran.")


def franja_glosario():
    with st.expander("Cómo leer esta pantalla (glosario de bolsillo)", expanded=False):
        for t, d in GLOSARIO_BOLSILLO.items():
            st.markdown(f"**{t}:** {d}")


# ------------------------------------------------------------------ tabla de 6 niveles
def _motivo(advertencias, *claves, defecto):
    for a in advertencias:
        if any(c in a.lower() for c in claves):
            return a.split(": ", 1)[-1] if ": " in a else a
    return defecto


def _fila(i, n, adv, industria_validada):
    es_ent = n["tipo"] == "entrada"
    # Fundamental
    if n["pe_implicito"] is None:
        fund = f"{SIN_DATO}: " + _motivo(adv, "utilidad", "p/e", defecto="sin datos de utilidad por acción")
    else:
        partes = [f"{pctil(n['percentil_historia']) or SIN_DATO} historia",
                  f"{pctil(n['percentil_industria'])} industria" if n["percentil_industria"] is not None else "industria sin comparar"]
        if n["percentil_pe_norm"] is not None:
            partes.append(f"P/E normalizado {pctil(n['percentil_pe_norm'])}")
        fund = " · ".join(partes) + (f" → ver Nota {i + 1}" if es_ent else "")
    # Técnica (solo entradas) y probabilística (solo salidas)
    tec, prob = "—", "—"
    if es_ent:
        t = n["tecnica"]
        pref = {"lejos": "como máximo ", "cerca": "al menos "}.get(t.get("fuera_rango") if t else None, "")
        cal = "" if pref else f" · rango observado desde 2019 {rango(t['ic_lo'], t['ic_hi'])}" if t else ""
        tec = (f"{pref}{pct(t['prob'])} · línea base {pref}{pct(t['linea_base'])}{cal}" if t and t["prob"] is not None else
               f"{SIN_DATO}: " + _motivo(adv, "técnica", "historia", defecto="sin lectura técnica para este nivel"))
    else:
        p = n["probabilistica"]
        fuera = " · fuera de lo probado" if p and p.get("fuera_rango") else ""         # el aviso de arriba trae las cifras del nivel
        prob = (f"{pct(p['prob'])} · precisión del cálculo {rango(p['ic_lo'], p['ic_hi'])}{fuera}" if p and p["prob"] is not None else
                f"{SIN_DATO}: " + _motivo(adv, "probabilística", "simulación", "historia", defecto="sin simulación para este nivel"))
    return {"Nivel": f"{_nombre(n)} ({n['tipo']})", "Precio": usd(n["precio"]),
            "% vs. precio actual": ("+" if n["pct_vs_actual"] > 0 else "") + pct(n["pct_vs_actual"], 0),
            "P/E (TTM)": num(n["pe_implicito"], 1, "x"), "P/B": num(n["pb_implicito"], 1, "x"),
            "Fundamental (percentiles)": fund,
            "Prob. de tocar en 60 días (técnica)": tec,
            "Prob. de alcanzar la salida (simulación)": prob}


def _dif_simulacion(sim):
    """Puntos que la simulación prometió de más en la prueba (dicho − pasado), por distancia de la salida."""
    return [x["prob_media"] - x["tasa_obs"] for x in (sim or {}).get("por_k", [])]


def _escalera(modelo):
    """Frase de la escalera del árbol con los datos de /modelo (bloque `escalera`); vacía si falta o el modelo no es un árbol de 4 hojas."""
    e = modelo.get("escalera")
    if not e or modelo.get("n_hojas") != 4:
        return ""
    ks = sorted(e["tasa_toque_por_k"], key=float)
    mayores = [k for k in ks if float(k) >= min(e["cortes_k"])]
    tasas = f"en la prueba, {', '.join(pct(e['tasa_toque_por_k'][k], 0) + ' a ' + num(float(k), 1).removesuffix(',0') for k in mayores[:-1])} y " \
            f"{pct(e['tasa_toque_por_k'][mayores[-1]], 0)} a {num(float(mayores[-1]), 1).removesuffix(',0')}"
    cortes = " y ".join(_g(c) for c in e["cortes_k"])
    return ESCALERA_ARBOL.format(cortes=cortes, kmax=_g(float(ks[-1])), tasas=tasas)


def _g(x):
    """Número con coma decimal y sin ceros sobrantes (0,75; 1,25; 2)."""
    return f"{x:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def _tooltip_auc(modelo):
    """Tooltip del AUC; la aclaración de «dentro de una misma distancia» sale del bloque `escalera` de /modelo y se omite si falta."""
    e, m = modelo.get("escalera"), modelo.get("metricas_prueba") or {}
    extra = ""
    if e and modelo.get("n_hojas") == 4 and m.get("auc") is not None:
        extra = TOOLTIP_AUC_ESCALERA.format(auc=num(m["auc"], 2), arbol=num(e["auc_por_k"]["arbol"]["media de los 4 k"], 2),
                                            base=num(e["auc_por_k"]["linea_base"]["media de los 4 k"], 2))
    return TOOLTIPS["AUC"] + extra


def _como_leer_tecnica(res):
    """Línea bajo la tabla con la primera entrada que tenga rango; vacía si ninguna lo tiene."""
    lec = res["lecturas"]
    for n in lec["niveles"][:3]:
        t = n.get("tecnica")
        if not t or t.get("prob") is None or t.get("fuera_rango") or t.get("ic_lo") is None or not t.get("k"):
            continue
        vol = abs(math.log(1 + n["pct_vs_actual"])) / t["k"]        # 1 volatilidad de 60 días: k = ln(precio/nivel) / vol
        arbol = _escalera(res.get("modelo") or {})
        return COMO_LEER_TECNICA.format(nombre=n["nombre"], p=pct(t["prob"]), precio=usd(n["precio"]), base=pct(t["linea_base"]),
                                        rango=rango(t["ic_lo"], t["ic_hi"]), escalera=arbol,
                                        vol=f" (lo que {lec['ticker']} se mueve típicamente en 60 días: {pct(vol, 1)})")
    return ""


def _puntos(difs):
    """Diferencias dijo − pasó (fracciones) en puntos: «de 12 a 14 puntos de menos»; si cambian de signo, se dan con signo."""
    pts = [round(d * 100) for d in difs]
    if min(pts) > 0 or max(pts) < 0:
        a, b = min(abs(x) for x in pts), max(abs(x) for x in pts)
        return (f"{a} puntos" if a == b else f"de {a} a {b} puntos") + (" de más" if min(pts) > 0 else " de menos")
    firmado = lambda x: f"{x:+d}".replace("-", "−") if x else "0"
    return f"entre {firmado(min(pts))} y {firmado(max(pts))} puntos según la distancia"


def _frase_prueba(ticker, sim):
    """Qué prometió de más o de menos la simulación en la prueba: primero el caso propio (si es de la piloto), luego el promedio de las empresas."""
    difs = _dif_simulacion(sim)
    if not difs or min(difs) <= 0:
        return ""
    de = (sim or {}).get("diferencia_por_empresa") or {}
    ic = de.get("diferencia_ic") or {}
    n_emp = next(iter(ic.values()))["n_empresas"] if ic else None            # sin diferencia_ic no se afirma cuántas son
    propia = (de.get("por_empresa") or {}).get(ticker)
    txt = f"; en la prueba desde 2019, en {ticker} prometió {_puntos([propia[k]['diferencia'] for k in sorted(propia, key=float)])}; " if propia else "; en la prueba desde 2019 "
    txt += f"en promedio de las {n_emp} empresas" if n_emp else "en promedio de las empresas"
    txt += f" prometió {_puntos(difs)}"
    if ic:
        pos = [ic[k]["empresas_diferencia_positiva"] for k in sorted(ic, key=float)]
        txt += f", pero no en todas (de más en {', '.join(map(str, pos[:-1]))} y {pos[-1]} de las {n_emp}, según la distancia de la salida)"
    return txt + ". Léela como optimista en el promedio de las empresas, no como un error fijo"


def _como_leer_simulacion(res):
    """Línea bajo la tabla con la primera salida dentro de lo probado (o la primera con probabilidad); la prueba sale de /modelo y se omite si no llega."""
    lec = res["lecturas"]
    con_prob = [n for n in lec["niveles"][3:] if (n.get("probabilistica") or {}).get("prob") is not None]
    if not con_prob:
        return ""
    n = next((x for x in con_prob if not x["probabilistica"].get("fuera_rango")), con_prob[0])
    p = n["probabilistica"]
    prueba = "" if p.get("fuera_rango") else _frase_prueba(lec["ticker"], (res.get("modelo") or {}).get("simulacion_prueba"))
    return COMO_LEER_SIMULACION.format(ticker=lec["ticker"], p=pct(p["prob"]), precio=usd(n["precio"]),
                                       rango=rango(p["ic_lo"], p["ic_hi"]), prueba=prueba)


def tabla_niveles(res):
    lec = res["lecturas"]
    st.markdown("**Seis niveles del usuario** (3 de entrada, en azul, y 3 de salida, en naranja)")
    st.caption(PREGUNTAS["tabla"])
    filas = [_fila(i, n, lec["advertencias"], lec["industria_validada"]) for i, n in enumerate(lec["niveles"])]
    df = pd.DataFrame(filas)
    tipos = [n["tipo"] for n in lec["niveles"]]

    def colorear(fila):
        fondo = FONDO_AZUL if tipos[fila.name] == "entrada" else FONDO_NARANJA
        return [f"background-color: {fondo}; color: {TINTA}"] * len(fila)

    cols = list(df.columns)
    ayudas = {cols[0]: TOOLTIPS["nivel"] + " " + " ".join(TOOLTIPS["nivel: " + n] for n in NOMBRES_NIVEL), cols[2]: TOOLTIPS["% vs. precio actual"], cols[3]: TOOLTIPS["P/E"],
              cols[4]: TOOLTIPS["P/B"], cols[5]: "Percentil del P/E del nivel en la historia de la empresa y frente a la industria, solo si hay P/E. " + TOOLTIPS["percentil: historia e industria"] + " " + TOOLTIPS["P/E normalizado"],
              cols[6]: TOOLTIPS["lectura técnica"] + " " + TOOLTIPS["modelo técnico"] + " Después de «·»: la línea base y el rango observado desde 2019: " + TOOLTIPS["rango observado desde 2019"],
              cols[7]: "Probabilidad de alcanzar la salida en 52 semanas, solo salidas. " + TOOLTIPS["lectura probabilística"] + " " + TOOLTIPS["precisión del cálculo"] + " " + TOOLTIPS["horizonte 52 semanas"]}
    cfg = {c: st.column_config.TextColumn(c, help=ayudas.get(c), width="large" if i >= 5 else "medium") for i, c in enumerate(cols)}
    st.dataframe(df.style.apply(colorear, axis=1), column_config=cfg, hide_index=True, width="stretch")
    for linea in (_como_leer_tecnica(res), _como_leer_simulacion(res)):
        if linea:
            st.caption(linea)


def notas_fundamental(res):
    lec = res["lecturas"]
    with st.container(border=True):
        st.markdown("**Notas de la columna Fundamental** (solo entradas)")
        if any(n["lectura_trampa"] for n in lec["niveles"][:3]):
            st.markdown(NOTA_FUNDAMENTAL)
        for i, n in enumerate(lec["niveles"][:3]):
            if n["lectura_trampa"]:
                txt = n["lectura_trampa"]
            elif not lec["industria_validada"]:
                txt = "sin nota: el ticker está fuera de la industria piloto."
            elif n["pe_implicito"] is None:
                txt = "sin nota: " + _motivo(lec["advertencias"], "utilidad", "p/e", defecto="sin datos de utilidad por acción")
            else:
                txt = "sin nota para este nivel."
            st.markdown(f"**Nota {i + 1} ({_nombre(n)}).** {txt}")


# ------------------------------------------------------------------ panel de riesgo
def _txt_caida(rg):
    fondo = f"el fondo fue el {rg['caida_maxima_fecha']}; " if rg.get("caida_maxima_fecha") else ""
    if rg.get("recuperacion_semanas") is not None:
        rec = f"tardó {rg['recuperacion_semanas']} semanas, desde el fondo, en volver al máximo previo"
    elif rg.get("caida_maxima_fecha"):
        rec = "aún no se recupera"
    else:
        rec = "sin dato de recuperación"
    return f"mayor caída acumulada desde un máximo en la historia semanal; {fondo}{rec}."


def panel_riesgo(rg):
    st.markdown("**Panel de riesgo** (descriptivo, con datos pasados)")
    st.caption(PREGUNTAS["riesgo"])
    fc = rg["frec_caidas_fuertes"]
    filas = [
        ("Cuánto se mueve en un año típico (volatilidad)", pct(rg["vol_anual"]), TOOLTIPS["σ (volatilidad)"],
         "desviación típica anual de los retornos diarios del último año."),
        (f"Semana mala (1 de cada 20 cae al menos esto, desde {(rg.get('desde') or '')[:4] or 'el inicio de los datos'})", pct(rg["p5_semanal"]),
         TOOLTIPS["semana mala"], "percentil 5 del retorno semanal de toda la historia."),
        ("Caídas semanales fuertes: observadas vs esperadas", f"{pct(fc['observada'])} vs {pct(fc['esperada'])}",
         TOOLTIPS["caídas semanales fuertes"], "semanas con caída fuerte: observadas frente a las esperadas si fueran independientes y con forma normal."),
        (f"Peor caída desde un pico (desde {(rg.get('desde') or '')[:4] or 'el inicio de los datos'})", pct(rg["caida_maxima"]),
         TOOLTIPS["caída máxima"], _txt_caida(rg)),
        ("Cuánto de su variación semanal se asocia con el mercado y el sector (R² · ΔR²)",
         f"R² {num(rg['r2_mercado_sector'])} · ΔR² {num(rg['delta_r2_sector'])}", TOOLTIPS["R² y ΔR²"],
         "mercado = S&P 500 (SPY); sector = XLP, consumo defensivo. Fuera de la piloto solo se compara con el SPY."),
    ]
    for etiqueta, valor, ayuda, expl in filas:
        c1, c2 = st.columns([3, 1.4])
        c1.markdown(f"**{etiqueta}**", help=ayuda)
        c2.markdown(f"<div style='text-align:right;font-weight:700'>{valor}</div>", unsafe_allow_html=True)
        st.caption(expl)


# ------------------------------------------------------------------ gráficos (matplotlib, tinta fija sobre fondo blanco)
def _separar_etiquetas(ys, hueco):
    """Ordena de abajo hacia arriba y empuja las etiquetas para que no se pisen; devuelve las y finales en el orden dado."""
    orden = sorted(range(len(ys)), key=lambda k: ys[k])
    final = {}
    prev = None
    for k in orden:
        y = ys[k] if prev is None else max(ys[k], prev + hueco)
        final[k] = prev = y
    return [final[k] for k in range(len(ys))]


def figura_niveles(serie, lec):
    fechas = pd.to_datetime(serie["fechas"])
    cierres = serie["cierres"]
    fig, ax = plt.subplots(figsize=(9, 4.4), dpi=110, facecolor="white")
    ax.set_facecolor("white")
    ax.plot(fechas, cierres, color="#2b2b2b", lw=1.3, label="Precio diario")
    span = fechas[-1] - fechas[0]
    x_lab = fechas[-1] + span * 0.015
    niveles = lec["niveles"]
    precios = [n["precio"] for n in niveles] + [lec["precio"]]
    lo, hi = min(min(cierres), *precios), max(max(cierres), *precios)
    pad = (hi - lo) * 0.05
    ax.set_ylim(lo - pad, hi + pad)
    colores = [AZUL if n["tipo"] == "entrada" else NARANJA for n in niveles] + ["#2b2b2b"]
    textos = [f"{_nombre(n)} {usd(n['precio'])}" for n in niveles] + [f"Actual {usd(lec['precio'])}"]
    ys = _separar_etiquetas(precios, (hi - lo) * 0.055)
    for n, p, c, t, y in zip(niveles + [None], precios, colores, textos, ys):
        if n is None:
            ax.axhline(p, color=c, lw=0.8, ls=":")
            ax.plot([fechas[-1]], [p], "o", color=c, ms=6, mec="white", mew=1.5, zorder=5)
        else:
            ax.axhline(p, color=c, lw=1.4, ls="--", xmax=0.99)
        ax.plot([fechas[-1], x_lab], [p, y], color=c, lw=0.8, clip_on=False)
        ax.text(x_lab, y, t, va="center", ha="left", fontsize=8, color="#333333", clip_on=False)
    ax.set_xlim(fechas[0], fechas[-1])
    ax.plot([], [], color=AZUL, ls="--", lw=1.4, label="Niveles de entrada")
    ax.plot([], [], color=NARANJA, ls="--", lw=1.4, label="Niveles de salida")
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.01), frameon=False, fontsize=8, labelcolor="#333333", ncol=3)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: f"${v:,.0f}"))
    ax.grid(axis="y", color="#e3e3e3", lw=0.6)
    ax.tick_params(colors="#555555", labelsize=8, length=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#bbbbbb")
    fig.subplots_adjust(left=0.07, right=0.80, top=0.91, bottom=0.09)
    return fig


def _posicion(lec):
    ent = max((n for n in lec["niveles"] if n["tipo"] == "entrada"), key=lambda n: n["precio"])
    sal = min((n for n in lec["niveles"] if n["tipo"] == "salida"), key=lambda n: n["precio"])
    return (f"Posición: precio actual {usd(lec['precio'])}, entre {_nombre(ent)} {usd(ent['precio'])} y "
            f"{_nombre(sal)} {usd(sal['precio'])} (descriptivo, sin veredicto).")


def grafico_niveles(res):
    st.markdown("**Precio diario, últimos 5 años, y los 6 niveles** (azul: entrada, naranja: salida)")
    st.caption(PREGUNTAS["grafico"])
    fig = figura_niveles(res["serie"], res["lecturas"])
    st.pyplot(fig, width="stretch")
    plt.close(fig)
    st.caption(_posicion(res["lecturas"]))


def figura_calibracion(modelo):
    """Un punto por tramo: lo que dio el modelo (promedio del grupo, horizontal) frente a lo que pasó (vertical), con la barra del rango probable."""
    tramos = [t for t in modelo["calibracion_prueba"] if t.get("p_media") is not None]
    fig, ax = plt.subplots(figsize=(4.6, 4.0), dpi=110, facecolor="white")
    ax.set_facecolor("white")
    ax.plot([0, 0.65], [0, 0.65], color="#888888", ls="--", lw=1, label="Acierto perfecto")
    for k, t in enumerate(tramos):
        ax.errorbar(t["p_media"], t["tasa_obs"], yerr=[[t["tasa_obs"] - t["ic_lo"]], [t["ic_hi"] - t["tasa_obs"]]], fmt="o", color=AZUL, ms=6,
                    capsize=3, lw=1.6, label="Lo que pasó de verdad (barra: rango probable)" if k == 0 else None)
    ax.set_xlim(0, 0.65)
    ax.set_ylim(0, 0.65)            # mismos límites: la diagonal queda a 45°; el rango más alto llega a 0,60
    ax.set_xlabel("Lo que dijo el modelo", fontsize=8, color="#333333")
    ax.set_ylabel("Lo que pasó de verdad", fontsize=8, color="#333333")
    f = mt.FuncFormatter(lambda v, _: f"{v * 100:.0f} %")
    ax.xaxis.set_major_formatter(f)
    ax.yaxis.set_major_formatter(f)
    ax.grid(color="#e3e3e3", lw=0.6)
    ax.tick_params(colors="#555555", labelsize=8, length=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#bbbbbb")
    ax.legend(loc="lower right", frameon=False, fontsize=7.5, labelcolor="#333333")
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ recuadro de desempeño del modelo
def _ic(lo, hi):
    return f"IC95 [{num(lo, 3)}; {num(hi, 3)}]"


def _explicacion(modelo, m):
    """Por qué la línea base rinde igual o mejor, con cifras y conteos leídos del modelo."""
    deciles, dist, hojas = len(modelo["cortes_decil_sigma"]) + 1, len(modelo["k_grid"]), modelo.get("n_hojas")
    lo, hi = m["delta_auc_ic95"]
    orden = ("ordena un poco peor" if hi < 0 else "ordena un poco mejor" if lo > 0 else "ordena igual")
    simple = (f"El árbol es más simple (solo da {hojas} probabilidades distintas) y {orden}: dentro de una misma distancia da casi la misma probabilidad a todos los casos"
              if modelo.get("algoritmo") == "arbol" and hojas else f"El modelo elegido {orden}")
    blo, bhi = m["bss_vs_linea_base_ic95"]
    exacto = "no se encontró diferencia" if blo <= 0 <= bhi else ("el modelo es más exacto" if blo > 0 else "la línea base es más exacta")
    return (f"Que el precio toque un nivel se asocia casi solo con qué tan lejos está, medido en volatilidades, y la línea base ya usa "
            f"eso: una tabla de {deciles} grupos de volatilidad × {dist} distancias = {deciles * dist} casillas. {simple} (ΔAUC {num(m['delta_auc'], 3)}, {_ic(lo, hi)}). En exactitud "
            f"de la probabilidad {exacto} ({num(m['bss_vs_linea_base'], 3)}, {_ic(blo, bhi)}"
            f"{', incluye el 0' if blo <= 0 <= bhi else ''}). Úsalo como referencia junto a la línea base.")


def recuadro_desempeno(modelo, ticker):
    m = modelo["metricas_prueba"]
    alg = ALGORITMOS.get(modelo.get("algoritmo"), modelo.get("algoritmo", "modelo"))
    with st.container(border=True):
        st.markdown(f"**Desempeño histórico del modelo técnico ({alg})**")
        st.caption(PREGUNTAS["desempeno"])
        st.caption(f"Período de prueba: {PERIODO_PRUEBA}. Cifras de las 21 empresas de consumo defensivo juntas (no solo de {ticker}); datos que el modelo "
                   "no vio al entrenarse, aunque esos mismos años se miraron antes para descartar indicadores, así que se leen como confirmación. "
                   "Se incluye para leer la probabilidad con contexto, errores incluidos.")
        st.info(_explicacion(modelo, m))
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("AUC del modelo", num(m["auc"], 3), help=_tooltip_auc(modelo))
        c1.caption(f"IC95 [{num(m['auc_ic95'][0], 3)}; {num(m['auc_ic95'][1], 3)}]")
        c2.metric("AUC de la línea base", num(m["auc_linea_base"], 3), help=TOOLTIPS["línea base"])
        c3.metric("ΔAUC (modelo − línea base)", num(m["delta_auc"], 3), help=TOOLTIPS["ΔAUC"])
        c3.caption(f"IC95 [{num(m['delta_auc_ic95'][0], 3)}; {num(m['delta_auc_ic95'][1], 3)}]")
        c4.metric("Brier (error de la probabilidad)", num(m["brier"], 3), help=TOOLTIPS["Brier"])
        c4.caption(f"Frente a una tasa única del entrenamiento, igual para todas las distancias: mejora {num(m['bss'], 3)} (IC95 [{num(m['bss_ic95'][0], 3)}; "
                   f"{num(m['bss_ic95'][1], 3)}]), sobre todo por conocer la distancia. Frente a la línea base, que también conoce la distancia: {num(m['bss_vs_linea_base'], 3)} "
                   f"(IC95 [{num(m['bss_vs_linea_base_ic95'][0], 3)}; {num(m['bss_vs_linea_base_ic95'][1], 3)}]).")
        todos = modelo["calibracion_prueba"]
        tramos = [t for t in todos if t.get("p_media") is not None]                 # p_media lo deriva la API de las hojas del árbol
        arriba = sum(1 for t in tramos if t["ic_lo"] > t["p_media"])               # el rango queda por encima de lo que dijo el modelo
        abajo = sum(1 for t in tramos if t["ic_hi"] < t["p_media"])
        coh = len(tramos) - arriba - abajo
        st.caption(f"Calibración: en {coh} de {len(tramos)} grupos no se ve diferencia entre lo que dijo el modelo y lo que pasó; "
                   f"en {arriba} pasó más de lo dicho y en {abajo} pasó menos.")
        with st.expander("Diagrama de calibración: cuando el modelo dijo x %, ¿pasó x %?"):
            g, t = st.columns([1, 1])
            fig = figura_calibracion(modelo)
            g.pyplot(fig, width="stretch")
            plt.close(fig)
            t.markdown("Cada punto es lo que dijo el modelo (horizontal) frente a lo que pasó de verdad (vertical); la barra es el rango probable "
                       "de lo que pasó. Si la barra cruza la diagonal, con estos datos no se ve diferencia.")
            t.dataframe(pd.DataFrame([{"El modelo dijo (promedio del grupo)": pct(x.get("p_media"), 1),
                                       "Pasó de verdad": pct(x["tasa_obs"]), "Rango probable": rango(x["ic_lo"], x["ic_hi"]),
                                       "Filas de la prueba": f"{x['n']:,}".replace(",", ".")} for x in todos]),
                        column_config={"Rango probable": st.column_config.TextColumn("Rango probable", help=TOOLTIPS["rango probable"])},
                        hide_index=True, width="stretch")


# ------------------------------------------------------------------ confianza en la probabilidad de las salidas (simulación)
SERIES_SIM = [("#2a78d6", "o"), ("#eb6834", "s"), ("#1baf7a", "^")]     # azul, naranja, aguamarina (primeras tres de la paleta validada) + marcador


def _vol(k):
    return f"{num(k, 1)} volatilidades" if k != 1 else "1 volatilidad"


def figura_calibracion_simulacion(sim):
    fig, ax = plt.subplots(figsize=(5.2, 4.2), dpi=110, facecolor="white")
    ax.set_facecolor("white")
    ax.plot([0, 1], [0, 1], color="#888888", ls="--", lw=1)
    ax.text(0.97, 0.935, "Acierto perfecto", color="#666666", fontsize=7.5, rotation=40, ha="right", va="center")
    for (color, marca), g in zip(SERIES_SIM, sim["por_k"]):
        x, y = [t["p_media"] for t in g["calibracion"]], [t["tasa_obs"] for t in g["calibracion"]]
        ax.plot(x, y, color=color, lw=2, marker=marca, ms=5, mec="white", mew=0.8)
        ax.annotate(_vol(g["k"]), (x[-1], y[-1]), xytext=(6, -3), textcoords="offset points", fontsize=8, color="#333333",
                    ha="left", va="top")
    ax.set_xlim(0, 1.02)
    ax.set_ylim(0, 1)
    ax.set_xlabel("Lo que dijo la simulación", fontsize=8, color="#333333")
    ax.set_ylabel("Lo que pasó de verdad", fontsize=8, color="#333333")
    f = mt.FuncFormatter(lambda v, _: f"{v * 100:.0f} %")
    ax.xaxis.set_major_formatter(f)
    ax.yaxis.set_major_formatter(f)
    ax.grid(color="#e3e3e3", lw=0.6)
    ax.tick_params(colors="#555555", labelsize=8, length=0)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color("#bbbbbb")
    fig.tight_layout()
    return fig


def confianza_simulacion(modelo):
    """Plegable (cerrado al cargar) con la evaluación de la simulación de las salidas; los datos vienen de /modelo."""
    sim = modelo.get("simulacion_prueba")
    with st.expander(PREGUNTAS["simulacion"], expanded=False):
        if not sim or not sim.get("por_k"):
            st.info("Sin datos de evaluación de la simulación.")
            return
        g = sim["por_k"]
        lista = lambda campo: ", ".join(pct(x[campo]) for x in g[:-1]) + " y " + pct(g[-1][campo])
        difs = _dif_simulacion(sim)
        sobre = all(d > 0 for d in difs)
        st.markdown(
            f"Probada en {PERIODO_PRUEBA}, con datos que no vio, para salidas a {', '.join(num(x['k'], 1).removesuffix(',0') for x in g[:-1])} y {num(g[-1]['k'], 1).removesuffix(',0')} volatilidades ({VOL_52S}): "
            f"dijo {lista('prob_media')} y pasó {lista('tasa_obs')}. "
            + (f"Sobreestima en promedio de {round(min(difs) * 100)} a {round(max(difs) * 100)} puntos." if sobre else "No muestra un sesgo claro."))
        tabla = pd.DataFrame([{"Distancia de la salida": _vol(x["k"]), "La simulación dijo": pct(x["prob_media"]),
                               "Pasó de verdad": pct(x["tasa_obs"])}
                              for x in g])
        izq, der = st.columns([1, 1])
        with izq:
            st.dataframe(tabla, hide_index=True, width="stretch", column_config={
                "La simulación dijo": st.column_config.TextColumn("La simulación dijo", help=TOOLTIPS["simulación: dijo (prueba)"]),
                "Pasó de verdad": st.column_config.TextColumn("Pasó de verdad", help=TOOLTIPS["simulación: pasó (prueba)"])})
            st.caption(f"{g[0]['n_origenes']:,}".replace(",", ".") + f" casos (fecha de partida × empresa), horizonte de {sim['horizonte_semanas']} semanas. "
                       + f"Cada punto del gráfico agrupa unos {g[0]['calibracion'][0]['n']} casos; los de fechas cercanas comparten parte del año, "
                       "así que cuentan menos que casos independientes. Mira la tendencia, no un punto suelto.")
        with der:
            fig = figura_calibracion_simulacion(sim)
            st.pyplot(fig, width="stretch")
            plt.close(fig)


# ------------------------------------------------------------------ edición de niveles (RF7)
def _leer_niveles_form():
    ss = st.session_state
    ent = [{"valor": float(ss[f"nv_valor_{i}"]), "unidad": ss[f"nv_unidad_{i}"]} for i in range(3)]
    sal = [{"valor": float(ss[f"nv_valor_{i}"]), "unidad": ss[f"nv_unidad_{i}"]} for i in range(3, 6)]
    return ent, sal


def _grupo_del_error(detalle):
    d = detalle.lower()
    if d.startswith("la entrada"):
        return "entradas"
    if d.startswith("la salida"):
        return "salidas"
    return "general"


def _cb_editar(cliente_fn):
    ss = st.session_state
    ss["err_niveles"], ss["ok_niveles"] = {}, None
    res = ss["res"]
    ent, sal = _leer_niveles_form()
    try:
        lec = cliente_fn().lecturas(res["ticker"], ent, sal)
    except ErrorValidacion as e:
        ss["err_niveles"] = {_grupo_del_error(e.detalle): e.detalle}     # no recalcula
        return
    except ErrorServicio as e:
        ss["err_niveles"] = {"general": e.mensaje}
        return
    res.update(lecturas=lec, entradas=ent, salidas=sal, origen="editados", avisos=[])
    ss["ok_niveles"] = "Niveles recalculados."


def _cb_guardar(cliente_fn):
    ss = st.session_state
    ss["err_niveles"], ss["ok_niveles"] = {}, None
    ent, sal = _leer_niveles_form()
    try:
        cliente_fn().guardar_niveles(ss["res"]["ticker"], ent, sal)
    except ErrorValidacion as e:
        ss["err_niveles"] = {_grupo_del_error(e.detalle): e.detalle}
        return
    except ErrorAcceso:
        ss["err_niveles"] = {"general": "Credenciales inválidas" if (ss.get("alias") or "").strip()
                             else "Inicia sesión con tu alias y código para guardar tus niveles."}
        return
    except ErrorServicio as e:
        ss["err_niveles"] = {"general": e.mensaje}
        return
    ss["ok_niveles"] = "Niveles guardados."


def edicion_niveles(res, cliente_fn):
    ss = st.session_state
    errores = ss.get("err_niveles") or {}
    with st.expander("Editar niveles (precio en dólares o múltiplo P/E)", expanded=True):
        st.caption(PREGUNTAS["edicion"])
        with st.form("form_niveles"):
            cols = st.columns(2)
            slots = {}
            for g, (col, titulo, rot, ini) in enumerate([(cols[0], "Entradas (por debajo del precio actual)",
                                                          NOMBRES_NIVEL[:3], 0),
                                                         (cols[1], "Salidas (por encima del precio actual)",
                                                          NOMBRES_NIVEL[3:], 3)]):
                with col:
                    st.markdown(f"**{titulo}**")
                    slots["entradas" if g == 0 else "salidas"] = st.empty()
                    for j, nombre in enumerate(rot):
                        i = ini + j
                        a, b = st.columns([2, 1])
                        a.number_input(nombre.capitalize(), min_value=0.01, step=0.5, format="%.2f", key=f"nv_valor_{i}",
                                       help=TOOLTIPS["nivel: " + nombre])
                        b.selectbox("Unidad", ["precio", "pe"], key=f"nv_unidad_{i}",
                                    help="precio: dólares por acción; pe: múltiplo P/E (TTM). " + TOOLTIPS["P/E"])
            slots["general"] = st.empty()
            b1, b2 = st.columns(2)
            b1.form_submit_button("Editar niveles", on_click=_cb_editar, args=(cliente_fn,))
            b2.form_submit_button("Guardar niveles", on_click=_cb_guardar, args=(cliente_fn,))
        for g, msg in errores.items():
            slots[g].error(msg)
        if ss.get("ok_niveles"):
            st.success(ss["ok_niveles"])


# ------------------------------------------------------------------ registro de decisiones (RF8)
LECTURAS = ["Fundamental", "Técnica", "Probabilística"]
MSG_NOTA = "Escribe el motivo de la decisión en la nota: es obligatoria para guardarla."


def _cb_decision(cliente_fn, etiquetas):
    """Guarda la decisión; sin nota (el motivo) no se guarda y el texto escrito se conserva."""
    ss = st.session_state
    ss["msg_registro"] = None
    n = etiquetas[ss["reg_nivel"]]
    lec = ss["res"]["lecturas"]
    nota = ss["reg_nota"]
    if not nota.strip():
        ss["msg_registro"] = ("error", MSG_NOTA)
        return
    try:
        cliente_fn().crear_decision(lec["ticker"], f"{_nombre(n)} ({n['tipo']})",
                                    {"lectura_principal": ss["reg_lectura"], "decision": ss["reg_decision"], "precio": n["precio"],
                                     "pct_vs_actual": n["pct_vs_actual"], "fecha_dato": lec["fecha_dato"]}, nota)
    except ErrorAcceso:
        ss["msg_registro"] = ("error", "Credenciales inválidas")
        return
    except (ErrorServicio, ErrorValidacion) as e:
        ss["msg_registro"] = ("error", getattr(e, "mensaje", None) or getattr(e, "detalle", "No se pudo guardar la decisión."))
        return
    ss["reg_decision"], ss["reg_nota"] = "", ""
    ss["msg_registro"] = ("ok", "Decisión guardada.")


def registro_decisiones(res, cliente_fn):
    lec = res["lecturas"]
    with st.container(border=True):
        st.markdown("**Registro de decisión** (lo escribe el usuario; la nota con el motivo es obligatoria)")
        st.caption(PREGUNTAS["registro"])
        if res["acceso"] != "ok":
            st.info("Inicia sesión con tu alias y código (barra lateral) y pulsa Calcular para registrar decisiones y ver "
                    "tu historial y tus niveles guardados.")
            return
        etiquetas = {f"{_nombre(n)} ({n['tipo']}) · {usd(n['precio'])} · {pct(n['pct_vs_actual'], 0)} vs. precio actual": n
                     for n in lec["niveles"]}
        with st.form("form_registro"):
            st.selectbox("Nivel", list(etiquetas), key="reg_nivel",
                         help=TOOLTIPS["nivel"] + " " + " ".join(TOOLTIPS["nivel: " + n] for n in NOMBRES_NIVEL))
            st.selectbox("Lectura que más pesó", LECTURAS, key="reg_lectura",
                         help="Fundamental: percentiles y múltiplos. Técnica: " + TOOLTIPS["lectura técnica"])
            st.text_input("Decisión", key="reg_decision", max_chars=120)
            st.text_area("Nota (el motivo de la decisión, obligatoria)", key="reg_nota", max_chars=2000)
            st.form_submit_button("Guardar decisión", on_click=_cb_decision, args=(cliente_fn, etiquetas))
        tipo, msg = st.session_state.get("msg_registro") or (None, None)
        if tipo == "ok":
            st.success(msg)
        elif tipo == "error":
            st.error(msg)
        st.markdown("**Historial de decisiones** (la más reciente primero)")
        try:
            filas = cliente_fn().decisiones()
        except ErrorAcceso:
            st.error("Credenciales inválidas")
            return
        except ErrorServicio as e:
            st.warning(e.mensaje)
            return
        if not filas:
            st.caption("Aún no hay decisiones guardadas.")
            return
        filas = sorted(filas, key=lambda f: f["fecha"], reverse=True)
        st.dataframe(pd.DataFrame([{"Fecha": f["fecha"][:10], "Ticker": f["ticker"], "Nivel": f["nivel"],
                                    "Lectura que más pesó": f["lectura"].get("lectura_principal", ""),
                                    "Decisión": f["lectura"].get("decision", ""), "Nota": f["nota"]} for f in filas]),
                     hide_index=True, width="stretch")


# ------------------------------------------------------------------ pie
def _fecha_hora(iso):
    return SIN_DATO if not iso else iso.replace("T", " ")[:16] + " UTC"


def pie(res, estado):
    lec = res["lecturas"] if res else None
    st.divider()
    st.markdown(":green[**Industria piloto: consumo defensivo (21 empresas, referentes SPY y XLP). "
                "En otras industrias la pantalla avisa que el análisis no se ha probado.**]")
    st.caption("Línea base por volatilidad: " + GLOSARIO_BOLSILLO["línea base (lectura técnica)"], help=TOOLTIPS["línea base"])
    fuente = _instantanea(estado["fuente_datos"])
    st.caption(f"Último dato: {estado['ultimo_dato'] or SIN_DATO} · último recálculo: {_fecha_hora(estado['ultimo_recalculo'])} · {fuente}."
               + (f" Datos de este ticker al {lec['fecha_dato']}." if lec else ""))
    st.markdown(f"**{DISCLAIMER}**")
    st.caption(LEYENDA_ASESORIA)
