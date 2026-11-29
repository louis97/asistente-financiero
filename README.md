# Asistente bursátil para el inversor value colombiano

Proyecto final de MINE-4101 Ciencia de Datos Aplicada (Universidad de los Andes, 2026-II). Entrega final (entrega 2) sobre la base de la entrega 1.

Repositorio: <https://github.com/louis97/asistente-financiero> (rama `entrega-2`, la rama por defecto).

## 0. Producto en línea

| Pieza | URL |
|---|---|
| API (estado) | <https://asistente-api-srpx.onrender.com/estado> |
| API (documentación de las rutas) | <https://asistente-api-srpx.onrender.com/docs> |
| Dashboard | <https://asistente-financiero-fylhdvqxwbhste9wkbbvgt.streamlit.app/> |

Ambos corren en planes gratuitos: tras 15 minutos sin uso la API se duerme y la primera llamada tarda cerca de 1 minuto. Los datos se refrescan solos cada día hábil con GitHub Actions. El acceso a las funciones con registro de decisiones usa un código personal (los alias y las huellas no están en el repositorio). Las credenciales de prueba para los docentes se entregan en los comentarios de la entrega.

## 1. Integrantes

| Integrante | Rol |
|---|---|
| Louis Gualtero | Trabajo individual: todos los puntos del enunciado |

**Trabajo individual autorizado por el profesor** (confirmado el 2026-10-14). El enunciado pide equipos de 4; esta entrega la presenta un solo integrante y así se declara también en el video. Por eso el punto 14 (autoevaluación y evaluación grupal) es un formulario externo que llega después de la entrega y no genera archivos en el repositorio.

## 2. Alcance

Un asistente que apoya la decisión del inversor value colombiano que compra acciones de EE.UU. al contado y solo en largo. Para los tickers que elige el usuario, calcula seis niveles (tres de entrada y tres de salida), cada uno en precio y en múltiplo, con tres lecturas por nivel: **fundamental** (percentil del P/E normalizado y de los ratios de calidad frente a la historia propia y a la industria), **técnica** (probabilidad de tocar el nivel en N = 60 días hábiles, con un árbol de decisión comparado contra la línea base por decil de volatilidad) y **probabilística** (simulación por remuestreo de bloques de semanas de la acción). Añade un panel de riesgo descriptivo y un registro de decisiones.

Construido y desplegado en esta entrega: preparación de datos (nb05), validación (nb06), modelos (nb07), simulación de salidas (nb08), API REST (FastAPI), dashboard (Streamlit), base de datos (Supabase) y tarea diaria de datos (GitHub Actions).

Industria piloto: **consumo defensivo**, con 21 empresas del XLP con historia desde 2009 (KO, PEP, PG, WMT, COST, CL, MDLZ, KMB, GIS, MO, PM, HSY, KR, SYY, ADM, CLX, CHD, MKC, STZ, CAG, TSN) más el SPY (mercado) y el XLP (sector). KHC queda fuera por empezar en 2015. Fuera del piloto el panel se marca "industria no validada".

El producto es una herramienta de apoyo y **no constituye una recomendación de inversión**: no dice comprar ni vender (ver [`docs/entrega_1/03_etica_legal.md`](docs/entrega_1/03_etica_legal.md)).

## 3. Conclusiones (insights)

Resumen corto y honesto. Las conclusiones completas del punto 13 están en [`docs/entrega_2/13_conclusiones.md`](docs/entrega_2/13_conclusiones.md).

**Entrega 2 (modelo y producto)**

1. **El árbol de decisión no supera la línea base por decil de volatilidad.** En la prueba (2019 a 2026), el árbol tiene AUC 0,7529 frente a 0,7712 de la línea base: ΔAUC −0,018, IC95 [−0,026; −0,012]. El BSS frente a la línea base es −0,002, IC95 [−0,009; +0,003], que cruza 0. Decisión: "no se rechaza H0, no accionable". Fuente: `decision_modelo` y `prueba` en [`data/resultados/nb07.json`](data/resultados/nb07.json).
2. **El producto usa el árbol (profundidad 2) porque ganó la selección en validación** (3 familias, 25 combinaciones: árbol, SVM lineal y RBF, regresión logística; ganó por empate y simplicidad, no por tener el mejor BSS), pero por ahora su aporte sobre la línea base es nulo. El valor del producto está en el conjunto: niveles, lectura fundamental, simulación de salidas, panel de riesgo y registro de decisiones.
3. **Simulación de salidas:** en la prueba el BSS va de 0,16 a 0,35 según la distancia; en validación una distancia dio negativo (−0,12). Detalle y calibración en [`data/resultados/nb08.json`](data/resultados/nb08.json).
4. **Límites:** un solo sector, 21 empresas, dos usuarios (uno es el autor) y una razón beneficio/costo con rango 0,78 a 1,97 que sale de la sesión 2 con el stakeholder.

**Entrega 1 (análisis exploratorio)**, detalle en [`docs/entrega_1/07_conclusiones.md`](docs/entrega_1/07_conclusiones.md); cifras en `nb03.json`, `nb04.json` y `nb04_p4.json`:

- Con las 21 empresas juntas no se pudo mostrar que las caídas semanales fuertes sean más frecuentes que las de una normal medida igual (P1: no se rechaza H0).
- Las acciones baratas suben su P/E normalizado más que las caras a 3 años, con señal de trampa de valor como asociación (P2).
- No se encontró evidencia de que el quintil barato rinda más que el caro, medido sobre el XLP, a 3 años (P3: no se rechaza H0).
- Ningún indicador técnico mejora el modelo de magnitud: ni de forma lineal (P4) ni con árbol o SVM RBF (los 7 juntos y uno a uno; [nb07 §4](notebooks/07_modelos.ipynb), `nb07.json` → `sensibilidad_indicadores`).
- El XLP agrega poder explicativo semanal al SPY (P5).
- La turbulencia se agrupa, pero su magnitud es incierta (P6).

## 4. Índice del enunciado (ítem → archivo)

| Ítem | Dónde está |
|---|---|
| 1. Problema y negocio | [`docs/entrega_1/01_negocio.md`](docs/entrega_1/01_negocio.md) |
| 2. Ideación del producto | [`docs/entrega_1/02_ideacion.md`](docs/entrega_1/02_ideacion.md); mockup (diseño de la entrega 1, valores ilustrativos): [`mockup.png`](entregables/entrega_1/assets/mockup.png) |
| 3. Ética y legal | [`docs/entrega_1/03_etica_legal.md`](docs/entrega_1/03_etica_legal.md) |
| 4. Enfoque analítico | [`docs/entrega_1/04_enfoque_analitico.md`](docs/entrega_1/04_enfoque_analitico.md) |
| 5. Recolección de datos | [`notebooks/01_recoleccion.ipynb`](notebooks/01_recoleccion.ipynb), [`data/snapshots/`](data/snapshots), [`docs/entrega_1/05_diccionario_datos.md`](docs/entrega_1/05_diccionario_datos.md) |
| 6. Entendimiento de los datos | [`02_calidad`](notebooks/02_calidad.ipynb), [`03_eda_univariado`](notebooks/03_eda_univariado.ipynb), [`04_eda_multivariado`](notebooks/04_eda_multivariado.ipynb) |
| 7. Conclusiones iniciales | [`docs/entrega_1/07_conclusiones.md`](docs/entrega_1/07_conclusiones.md) |
| 8. Preparación de datos | [`notebooks/05_preparacion.ipynb`](notebooks/05_preparacion.ipynb); diagrama de bloques: [`diagrama_bloques.png`](entregables/entrega_2/assets/diagrama_bloques.png); cifras: [`nb05.json`](data/resultados/nb05.json). Documento resumen: [`docs/entrega_2/08_preparacion.md`](docs/entrega_2/08_preparacion.md) |
| 9. Validación y selección | [`notebooks/06_validacion.ipynb`](notebooks/06_validacion.ipynb); cifras: [`nb06.json`](data/resultados/nb06.json). Documento resumen: [`docs/entrega_2/09_validacion.md`](docs/entrega_2/09_validacion.md) |
| 10. Modelos | [`notebooks/07_modelos.ipynb`](notebooks/07_modelos.ipynb); cifras: [`nb07.json`](data/resultados/nb07.json). Simulación de salidas: [`notebooks/08_simulacion.ipynb`](notebooks/08_simulacion.ipynb), [`nb08.json`](data/resultados/nb08.json). Documento resumen: [`docs/entrega_2/10_modelos.md`](docs/entrega_2/10_modelos.md) (3 familias, 25 combinaciones) |
| 11. Producto de datos | Código: [`app/`](app) (API en `app/api`, dashboard en `app/dashboard`, modelo en `app/modelo`). Despliegue: [`docs/entrega_2/11_producto.md`](docs/entrega_2/11_producto.md), [`render.yaml`](render.yaml), [`.github/workflows/actualizar.yml`](.github/workflows/actualizar.yml). URLs en el punto 0. Diagrama de arquitectura: [`diagrama_arquitectura.png`](entregables/entrega_2/assets/diagrama_arquitectura.png) (fuente editable: [`arquitectura.drawio`](docs/entrega_2/arquitectura.drawio)) |
| 12. Bitácora con el stakeholder | [`docs/entrega_2/12_bitacora.md`](docs/entrega_2/12_bitacora.md); hojas y respuestas de las sesiones en [`docs/entrega_2/12_sesiones/`](docs/entrega_2/12_sesiones); evidencia de la entrega 1: [`validacion_stakeholder.md`](docs/entrega_1/validacion_stakeholder.md), [`evidencia_diagnostico.md`](docs/entrega_1/evidencia_diagnostico.md) |
| 13. Conclusiones finales | [`docs/entrega_2/13_conclusiones.md`](docs/entrega_2/13_conclusiones.md) |
| 14. Autoevaluación y evaluación grupal | Formulario externo que envía el curso el día posterior a la entrega; no está en el repositorio |
| Reporte PDF (≤ 12 páginas) | [`reporte.pdf`](entregables/entrega_2/reporte.pdf), con su fuente [`reporte.md`](entregables/entrega_2/reporte.md). Entrega 1: [`reporte.pdf`](entregables/entrega_1/reporte.pdf) |
| Diapositivas | [`presentacion.pptx`](entregables/entrega_2/presentacion.pptx). Entrega 1: [`presentacion.pptx`](entregables/entrega_1/presentacion.pptx) |
| Video (≤ 12 min) | Entrega 2: <https://youtu.be/Iq7q1Tdo3gA>. Entrega 1 (e1): <https://youtu.be/NGZdh3TD46E> |
| Uso de IA | [`USO_IA.md`](USO_IA.md) |
| Glosario | [`docs/entrega_1/glosario.md`](docs/entrega_1/glosario.md) |

## 5. Organización del repositorio

```
asistente-financiero/
├── README.md, USO_IA.md, run_all.sh, pyproject.toml, uv.lock, requirements.txt, render.yaml
├── notebooks/       01 a 04 (entrega 1) y 05 a 08 (entrega 2); comunes.py: funciones que usan dos o más notebooks
├── app/
│   ├── api/         API REST (FastAPI)
│   ├── dashboard/   dashboard (Streamlit), con su propio requirements.txt
│   └── modelo/      modelo.joblib y metadata.json (lo escribe nb07)
├── data/
│   ├── snapshots/   instantáneas de la entrega 1 (análisis); parquet con fecha y .meta.json
│   ├── produccion/  datos vivos del producto; los actualiza la tarea diaria
│   └── resultados/  nb03 a nb08 .json (cifras citadas en los documentos)
├── docs/
│   ├── entrega_1/   puntos 1 a 7, glosario y evidencias
│   └── entrega_2/   08_preparacion.md, 09_validacion.md, 10_modelos.md, 11_producto.md, 12_bitacora.md, 12_sesiones/, 13_conclusiones.md
├── scripts/         mockup.py, diagramas.py, actualizar_datos.py, generar_hash_codigo.py
├── entregables/     entrega_1/ (reporte, diapositivas, assets) y entrega_2/ (reporte, diapositivas, assets)
└── .github/workflows/actualizar.yml   tarea diaria de datos
```

El análisis vive **inline en los notebooks**, con comentarios y lecturas con cifras. Solo lo que usan dos o más notebooks va a `notebooks/comunes.py`. No hay pruebas automáticas: la verificación es la ejecución de los notebooks de punta a punta, los controles dentro de ellos (por ejemplo, el control de look-ahead de nb05) y las revisiones paralelas descritas en [`USO_IA.md`](USO_IA.md). Los datos de `data/snapshots/` alimentan el análisis; los de `data/produccion/` alimentan el producto.

## 6. Instrucciones de ejecución

Requisitos: [uv](https://docs.astral.sh/uv/) y Python 3.12 (uv lo instala). Para el PDF de la entrega 1 (opcional): `pandoc` y `tectonic`.

**Orden de ejecución:** notebooks 01, 02, 03, 04 (entrega 1), luego 05, 06, 07, 08 (entrega 2), luego `scripts/diagramas.py`. Cada notebook escribe su `data/resultados/nbXX.json`; nb07 también lee `nb04_p4.json` (de nb04).

```bash
git clone https://github.com/louis97/asistente-financiero.git
cd asistente-financiero
uv sync                      # instala todo, incluido el grupo app
bash run_all.sh              # solo entrega 1 (01 a 04): rápido, sin red
RUN_E2=1 bash run_all.sh     # además 05 a 08 y scripts/diagramas.py
```

> **Aviso:** con `RUN_E2=1`, nb07 **reescribe `app/modelo/modelo.joblib` y `app/modelo/metadata.json`**, que son el modelo que sirve la API desplegada. Tarda unos 32 minutos (32,2 en la última corrida; `tiempo_ejecucion_min` de `nb07.json`). Antes de correrlo, revise que la rama de trabajo no se va a desplegar con un modelo distinto sin querer.

Para volver a descargar los datos de la entrega 1 (solo si se quiere refrescar la instantánea):

```bash
export SEC_USER_AGENT="Nombre correo"   # la SEC lo exige
RUN_DOWNLOAD=1 bash run_all.sh
```

**Producto en local** (sin Supabase; solo pruebas):

```bash
ACCESO_ABIERTO=1 uv run uvicorn app.api.main:app --port 8000
API_URL=http://localhost:8000 uv run streamlit run app/dashboard/app.py
```

`ACCESO_ABIERTO=1` desactiva el código de acceso y solo vale en local. Sin `SUPABASE_URL` y `SUPABASE_KEY`, el registro de decisiones no funciona (`/estado` da `supabase_ok: false`); las lecturas sí. Despliegue completo (Supabase, Render, Streamlit, GitHub Actions) y secretos: [`docs/entrega_2/11_producto.md`](docs/entrega_2/11_producto.md). Los secretos nunca están en el repositorio.

Reporte PDF de la entrega 1 (opcional): `cd entregables/entrega_1 && pandoc reporte.md -o reporte.pdf --pdf-engine=tectonic`. Entrega 2: `cd entregables/entrega_2 && pandoc reporte.md -o reporte.pdf --pdf-engine=tectonic --resource-path=.:assets`.

## 7. Dependencias

Definidas en [`pyproject.toml`](pyproject.toml) y fijadas en [`uv.lock`](uv.lock) (Python ≥ 3.12). `uv sync` instala los tres grupos.

- **Base (análisis y modelo):** `matplotlib`, `numpy`, `openpyxl`, `pandas`, `pyarrow`, `requests`, `scikit-learn`, `scipy`, `seaborn`, `statsmodels`, `xlrd`, `yfinance`.
- **Grupo `app` (producto):** `fastapi`, `httpx`, `streamlit`, `supabase`, `uvicorn`. Render usa [`requirements.txt`](requirements.txt) (exportado del grupo `app`) y Streamlit Cloud usa [`app/dashboard/requirements.txt`](app/dashboard/requirements.txt).
- **Grupo `dev`:** `ipykernel`, `jupyter`, `nbconvert`.

## 8. Técnicas no cubiertas en clase

El enunciado exige informar las técnicas o herramientas no cubiertas durante la clase. La lista detallada, con la justificación de cada una, vive solo en [`docs/entrega_1/03_etica_legal.md`](docs/entrega_1/03_etica_legal.md) §3.3 (fuente única).

En resumen (14): bootstrap por bloques de fechas, nulo calibrado por simulación, ΔAUC con regresión logística, errores agrupados por empresa, Brier y calibración, análisis de potencia, utilidad por acción de 12 meses, simulación por bloques, Bonferroni, Holm, VIF (inflación de la varianza), prueba F anidada, Mann-Whitney y *clustermap*.
