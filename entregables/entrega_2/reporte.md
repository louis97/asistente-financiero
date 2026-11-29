---
title: "Asistente bursátil para el inversor value colombiano — Entrega final"
author: "Louis Gualtero · MINE-4101 Ciencia de Datos Aplicada · Universidad de los Andes"
papersize: letter
mainfont: Arial
monofont: Arial
fontsize: 12pt
geometry: margin=1.6cm
lang: es
colorlinks: true
linkcolor: blue
urlcolor: blue
header-includes:
  - \usepackage{enumitem}
  - \setlist{nosep}
  - \setlength{\parskip}{1pt}
  - \usepackage{array}
  - \usepackage{tabularx}
  - \usepackage{titling}
  - \setlength{\droptitle}{-4em}
  - \usepackage{float}
  - \usepackage{caption}
  - \captionsetup[figure]{font=footnotesize,labelfont=bf,justification=justified}
  - \usepackage{etoolbox}
  - \AtBeginEnvironment{longtable}{\footnotesize}
  - \setlength{\textfloatsep}{6pt}
  - \setlength{\intextsep}{6pt}
  - \floatplacement{figure}{tbp}
  - \renewcommand{\topfraction}{0.9}
  - \renewcommand{\bottomfraction}{0.9}
  - \renewcommand{\textfraction}{0.07}
  - \renewcommand{\floatpagefraction}{0.8}
---

**Repositorio:** <https://github.com/louis97/asistente-financiero> · **Rama de entrega:** `entrega-2` · **Video:** <https://youtu.be/Iq7q1Tdo3gA> · **Dashboard:** <https://asistente-financiero-fylhdvqxwbhste9wkbbvgt.streamlit.app/> · **API:** <https://asistente-api-srpx.onrender.com/estado> · **Trabajo individual autorizado por el profesor.**

*Este reporte incluye los resultados de la entrega 1, ajustados según la retroalimentación del profesor. Convención: las referencias del tipo "nb04 §2.7" remiten al notebook 04, sección 2.7, del repositorio.*

## 1. Problema, organización y KPI

El grupo de inversión que forman el autor y un colega, dos inversores value (compran acciones que consideran baratas frente a lo que gana la empresa: pagan poco por cada dólar de utilidad) con capital propio, analiza acciones de EE. UU. desde Colombia. Hoy cambia entre 3 y 5 pantallas y tarda entre 48 y 150 minutos por acción; tras un reporte trimestral tarda de 3 a 7 días en actualizar sus niveles y anota entre 0 y 10 de cada 10 decisiones. El producto muestra, para cada acción, seis niveles de precio que fija el usuario (3 de entrada y 3 de salida) con tres lecturas y un panel de riesgo; no recomienda comprar ni vender. Se verifica con cinco indicadores clave (KPI), medidos con dos usuarios antes y con el dashboard publicado ([bitácora](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/12_bitacora.md)).

El grupo es la organización: tiene un proceso repetible y un costo medible. El stakeholder es el colega inversor; el autor, segundo usuario, diseña el producto (sesgo declarado). El Mercado Global Colombiano, vía de acceso a acciones de EE. UU., creció 134 % de 2024 a 2025, según la Bolsa de Valores de Colombia (BVC) (de \$1,60 a \$3,75 billones). El piloto es consumo defensivo: 21 empresas del XLP (ETF sectorial: fondo que cotiza como una acción), más el SPY (ETF del mercado) y el XLP ([detalle](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_1/01_negocio.md)).

**Objetivo general.** Ver en una sola pantalla si una acción está cara o barata, qué tan probable es llegar a los niveles fijados y cuánto puede doler, con menos tiempo y menos pantallas. Los objetivos específicos son abrir menos páginas (KPI 2), anotar cada decisión (KPI 4) y confiar en lo que muestra la pantalla (KPI 5).

| KPI | Definición | Línea base (sesión 2) | Meta | Cómo se mide |
|---|---|---|---|---|
| 1. Tiempo por acción | Minutos hasta tener el análisis completo | Colega 150; autor 48 o más | menos de 5 | Cronómetro, mediana |
| 2. Pantallas por acción | Páginas o ventanas abiertas | Ambos 3 a 5 | 1 | Conteo, máximo |
| 3. Latencia tras un reporte | Días entre el reporte a la Comisión de Valores de EE. UU. (SEC) y el recálculo | Ambos 3 a 7 | 1 o menos | Registro diario |
| 4. Decisiones documentadas | Registradas ÷ tomadas | Colega 10 de 10; autor 0 de 10 | 100 % | Registradas ÷ órdenes |
| 5. Confianza | Media de siete ítems (1 a 5) | Colega 3,43; autor 4,43 | 4 o más por ítem | Mismos ítems, con dashboard |

Las líneas base son rangos declarados por dos personas, una el autor: señales.

| Dolor | Requerimiento y componente | KPI |
|---|---|---|
| Latencia tras el reporte | Recalcular niveles por múltiplo (capa de datos) | 3, 1 |
| Fragmentación de pantallas | Niveles y lecturas en una vista (dashboard) | 2, 1 |
| Riesgo a ojo | Panel de riesgo descriptivo (módulo de riesgo) | 5 |
| Sin registro | Registro con fecha, nivel y nota (dashboard) | 4 |
| Nivel sin referencia | Percentiles de historia e industria del P/E, precio sobre utilidad por acción (módulo de percentiles) | 1, 5 |
| Timing con gráficos | Probabilidad del modelo frente a su línea base (modelo de aprendizaje) | 5 |

([Dolores](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_1/02_ideacion.md).)

## 2. Producto y ética

El usuario fija seis precios por acción, en dólares y como múltiplo (veces la utilidad por acción); la herramienta no los sugiere. Ejemplo **ilustrativo**: acción a 70,00 USD, utilidad por acción 2,80 (25 veces).

| Entrada (bajo el precio actual) | Ejemplo (USD y múltiplo) |
|---|---|
| Valoración histórica: la más baja | 56,00 (20) |
| Deep value: intermedia | 61,60 (22) |
| Value: la más cercana | 67,20 (24) |

| Salida (sobre el precio actual) | Ejemplo (USD y múltiplo) |
|---|---|
| Negativo: escenario adverso | 75,60 (27) |
| Base: escenario esperado | 81,20 (29) |
| Positivo: escenario favorable | 89,60 (32) |

Cada nivel trae una lectura fundamental (percentil del P/E frente a su historia y a la industria); las entradas suman un árbol de decisión de profundidad 2, modelo de aprendizaje automático (ML) explicable, elegido entre árbol, SVM (*support vector machine*) y regresión logística (§7); las salidas, una simulación. Los requerimientos obligatorios son los seis niveles, las tres lecturas, el recálculo en un día o menos tras un reporte, un panel de cinco cifras de riesgo, la marca "industria no validada" fuera de consumo defensivo, sin datos posteriores a la decisión, datos gratuitos y aviso visible ([requerimientos, sección 2.4](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_1/02_ideacion.md)). Los componentes son el modelo ML, la API (FastAPI en Render), el dashboard (Streamlit), la tarea diaria (GitHub Actions) y Supabase (decisiones y niveles). Datos: yfinance, EDGAR (reportes de la SEC) y Damodaran. La pantalla vigente es el dashboard (§8), no el mockup de la entrega 1.

| Riesgo | Medida | Fuente |
|---|---|---|
| Asesoría | Niveles del usuario; sin "compra" ni "venta"; aviso "No es asesoría de inversión" | Ley 964/2005 |
| Privacidad | Alias y código (solo la huella); autorización previa | Ley 1581/2012 |
| Despliegue público | Lecturas abiertas; decisiones y niveles exigen código | `11_producto.md` |
| Términos de yfinance | Uso personal y educativo | README de yfinance |
| Automatización | Probabilidad con línea base y errores históricos | Parasuraman y Manzey (2010) |
| Supervivencia | Universo actual; sin extrapolar retornos | Brown et al. (1992) |
| Look-ahead | Fecha de publicación; solo datos hasta t | `04_enfoque_analitico.md` §4.3 |
| Data snooping | Pruebas declaradas antes de ejecutar | Bailey et al. (2017) |
| Otras industrias | Marca "industria no validada" | `03_etica_legal.md` |
| Otros sesgos | Aversión, sobreconfianza, simulación | [§3.1](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_1/03_etica_legal.md) |

El dashboard muestra la leyenda del Decreto 2555 de 2010: "El contenido de la presente comunicación o mensaje no constituye una recomendación profesional para realizar inversiones en los términos del artículo 2.40.1.1.2 del Decreto número 2555 de 2010 o las normas que lo modifiquen, sustituyan o complementen".

Técnicas fuera del curso, informadas a los docentes (14): bootstrap por bloques de fechas, nulo calibrado por simulación, ΔAUC con regresión logística, errores agrupados por empresa, Brier y calibración, análisis de potencia, utilidad por acción de 12 meses, simulación por bloques, Bonferroni, Holm, VIF (inflación de la varianza), prueba F anidada, Mann-Whitney, *clustermap* (AUC, Brier y BSS se definen en §7) ([razones](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_1/03_etica_legal.md), §3.3).

## 3. Enfoque analítico

El trabajo sigue ASUM-DM, metodología del curso. Cada pregunta tiene una hipótesis (H0: no hay efecto; H1: lo sospechado), un umbral práctico fijado antes y un intervalo de confianza al 95 % (IC95) por bootstrap. Se decide dos veces: la estadística (se rechaza o no H0 según el IC) y la de negocio (el límite inferior del IC frente al umbral).

| Pregunta | H1 | Técnica | Qué decide |
|---|---|---|---|
| P1. ¿Cuánto me puede doler? | Las caídas fuertes superan lo normal | Proporción, bloques de semanas | Panel de riesgo |
| P2. ¿"Barata" es temporal? | El quintil barato sube su P/E normalizado más | Prueba t de Welch (varianzas distintas), por empresa | Lectura "barata" |
| P3. ¿Barata rinde más? | El quintil barato rinde más que el XLP | Welch, por empresa | Si el exceso es señal |
| P4. ¿Ya o espero? | Un indicador técnico mejora el modelo | ΔAUC, bloques de fechas | Variables del modelo |
| P5. ¿Cuánto es del sector? | El XLP suma poder explicativo al SPY | Regresión, por empresa | Dependencia del sector |
| P6. ¿Se agrupan las turbulentas? | Tras una turbulenta es más probable otra | Tablas 2×2, bloques de fechas | Simulación por bloques |

**Diseño.** La etiqueta vale 1 si el precio toca el nivel de entrada antes de subir una volatilidad, dentro de 60 días hábiles. Solo datos pasados. Partición cronológica: entrenamiento 2010–2014 (2009 calienta la volatilidad), validación 2015–2018, prueba desde 2019, con brecha de 60 sesiones. El modelo debe superar la tasa de toque por decil de volatilidad.

**Qué cambió.** P4 eligió variables con 2019+, una fuga de selección; ahora el algoritmo se elige solo con validación. La prueba 2019+ ya se vio en la entrega 1; no es un tramo nuevo. Se esperaba un SVM; ganó el árbol, el más simple entre los empatados (nb07 §4).

[Detalle](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_1/04_enfoque_analitico.md).

## 4. Datos y análisis exploratorio (EDA)

**Datos.** Tres fuentes gratuitas, congeladas en instantáneas fechadas: precios semanales y diarios (yfinance, 21 344 filas semanales de 23 tickers desde 2009), hechos contables (SEC EDGAR) y múltiplos por industria (Damodaran). Cada campo y el significado de un 0 o un vacío están en el [diccionario de datos](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_1/05_diccionario_datos.md).

**Calidad.** Las 9 dimensiones (completitud, consistencia, conformidad, relevancia, precisión, procesabilidad, disponibilidad, temporalidad, credibilidad) se auditan en nb02 y se reverifican en nb05. Los precios tienen 0 nulos, 0 duplicados y 0 precios ≤ 0; la utilidad por acción de 12 meses se calcula en 1 308 de 1 434 trimestres (91,2 %), sin imputar los faltantes. Hay 272 retornos semanales atípicos (1,28 %; una normal daría 0,27 %), que se conservan porque coinciden con episodios de todo el mercado (nb02 §1).

**Suficiencia.** P2 (¿el quintil barato sube su P/E más que el caro?) y P3 (¿el barato rinde más que el caro frente al XLP?) reúnen 44 fechas trimestrales y 840 observaciones empresa-fecha. La mínima diferencia detectable (MDE) es 0,165 en log anual para P2 y 0,132 para P3, muy sobre sus umbrales (0,03 y 0,05): solo se detectan efectos grandes (nb02 §6.1, nb04 §2.5 y §3.3).

**Resultados del EDA multivariado.** Cada prueba lleva su matriz de supuestos en los notebooks; con observaciones dependientes, el IC95 sale de bootstrap por bloques de fechas o por empresa.

| Hipótesis | Estimación [IC95] y umbral | Decisión (estadística / negocio) |
|---|---|---|
| P1: caídas semanales fuertes, más frecuentes que lo normal | 3,08 % [2,46 %; 3,92 %]; umbral 3,83 % | No se rechaza H0 / no accionable |
| P2: el quintil barato sube su P/E normalizado más que el caro (trampa de valor como asociación: la diferencia viene de las utilidades, no del precio) | +0,153 anual [+0,091; +0,221]; umbral 0,03 | Se rechaza H0 / accionable |
| P3: el barato rinde más que el caro frente al XLP | +0,006 anual [−0,032; +0,049]; umbral 0,05 | No se rechaza H0 / no accionable |
| P4: los 7 indicadores técnicos mejoran la AUC lineal | Mayor efecto (dist_sma50): −0,024 [−0,066; +0,026] (IC 99,3 %, Bonferroni por 7 pruebas); umbral 0,01 | No se rechaza H0 en los 7 / no accionable |
| P5 (confirmatoria: industria elegida mirando este efecto): el XLP explica más que el SPY el retorno semanal | R² adicional mediano 0,225 [+0,175; +0,291]; umbral 0,05 | Se rechaza H0 / accionable |
| P6 (diaria): la turbulencia se agrupa (P(T\|T): probabilidad de otra sesión turbulenta tras una turbulenta) | P(T\|T) 0,305 [0,275; 0,340]; umbral 0,30; diferencia con P(T\|no T) (probabilidad tras una sesión no turbulenta): +0,116 [+0,094; +0,147] | Se rechaza H0 / efecto real, magnitud incierta |

Con la corrección de Holm por multiplicidad (13 pruebas), las cuatro pruebas que rechazan siguen rechazando (P2, P5 y P6, diaria y semanal) (nb03 §4–§5, nb04 §2–§8).

**Etiqueta por conjunto.** La etiqueta marca si el precio toca el nivel antes de subir una volatilidad, dentro de 60 días hábiles. Con k, la distancia del nivel al precio medida en volatilidades, igual a 1, su tasa es 14,0 % en entrenamiento, 22,4 % en validación y 20,6 % en prueba, cerca del 18,39 % de la entrega 1 (otra partición).

| Conjunto (filas) | k = 0,5 | k = 1 | k = 1,5 | k = 2 |
|---|---|---|---|---|
| Entrenamiento 2010–14 (25 158) | 38,6 % | 14,0 % | 4,0 % | 0,8 % |
| Validación 2015–18 (19 866) | 47,6 % | 22,4 % | 9,3 % | 3,6 % |
| Prueba 2019+ (39 858) | 45,8 % | 20,6 % | 9,3 % | 4,8 % |

(nb05, `balance_por_conjunto`.)

**EDA (análisis exploratorio de datos).** Las vistas univariadas son gráfica (figura) y no gráfica (σ, curtosis y asimetría); las multivariadas, en la tabla siguiente. Insight: los retornos semanales tienen colas pesadas.

![Retornos semanales de KO, WMT y TSN: arriba, histograma frente a la normal; abajo, QQ-plot (cuantiles frente a los de una normal). Con 927 semanas por acción, la desviación estándar semanal (σ, la volatilidad) es 0,025, 0,028 y 0,038. El exceso de curtosis es 11,1, 6,1 y 3,5 (0 sería una normal) y la asimetría es negativa (−1,23, −0,78, −0,19): los extremos malos son más frecuentes que los buenos, con −0,236 en log para KO en 2020-03-16. Por eso se usan proporciones y bootstrap, no la prueba t (nb03 §2 y §3).](assets/qqplots_normal.png){width=45%}

## 5. Preparación de los datos

La preparación convierte los precios diarios de las 21 empresas en una fila por (fecha, empresa, k) con variables, etiqueta y conjunto ([detalle](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/08_preparacion.md)). El SPY y el XLP no entran.

![Del dato a la lectura: bloques del proyecto. Los bloques 3 a 6 son esta sección. Se parte de 93 954 filas de precios sin vacíos y se llega a 339 528 filas utilizables (una por fecha, empresa y k).](assets/diagrama_bloques.png){width=100%}

**Variables, solo hacia atrás.** Por fecha se calculan el retorno diario absoluto, σ20 y σ252 (volatilidad de las últimas 20 y 252 sesiones) y su cociente. Recalcular cada fecha solo con los precios hasta ese día da los mismos valores; un control con σ252 centrada cambia en 125 fechas, así que la prueba detecta la fuga (nb05 §3).

**Etiqueta.** Vale 1 si, dentro de N = 60 sesiones, el precio toca el nivel k · σ252 · √60 por debajo del actual antes de subir una volatilidad (σ252 · √60 hacia arriba, la línea de escape); vale 0 si primero sube o se agota el plazo. k mide la distancia del nivel en volatilidades; se usan k = 0,5; 1; 1,5 y 2. Con k = 1 coincide con el análisis de la entrega 1: n = 47 544 y tasa 0,1839 hasta 2018-12-31 (nb05 §5). Limitación: con k = 1,5 y 2 la tasa de toque es menor de 10 % en los tres conjuntos (pocos positivos).

**Transformaciones** (nb05 §4 a §6):

| Transformación | Decisión | Motivo |
|---|---|---|
| Descarte del calentamiento | Sí: 5 292 filas de precios (21 168 con los cuatro k) | Sin 252 retornos no hay σ252 (252 por empresa) |
| Censura | Sí: 5 040 filas, desde 2026-07-23 | Sin etiqueta resuelta (últimas 60 sesiones); no se mezclan con las completas |
| Imputación | No | Los únicos vacíos son calentamiento y censura; rellenarlos inventaría volatilidad. Huecos de precio: 0 |
| Codificación de categóricas | No aplica | No hay variables categóricas; k entra como número |
| Min-max | No | σ252 máxima: 0,0334 en entrenamiento, 0,0446 en prueba (saldría de [0, 1]; nb06 §5) |
| Estandarización (z-score) | Sí | El SVM es sensible a la escala; media y desviación salen solo del entrenamiento |
| Submuestra | Sí, solo en entrenamiento | Una fila de cada 5 (100 632 a 20 160): etiquetas vecinas casi se repiten |

**Conciliación.** 339 528 filas utilizables, 10 080 de brecha, 5 040 censuradas y 21 168 de calentamiento suman 375 816, el total generado (nb05 `conciliacion_filas`).

**Partición.** Cronológica, con brecha de 60 sesiones antes de cada corte, pues la etiqueta mira 60 sesiones adelante. Fuga de etiquetas: 0 filas; sin brecha serían 5 040 por frontera (nb06).

| Conjunto | Fechas | Filas |
|---|---|---|
| Entrenamiento | 2010-01-04 a 2014-10-06 | 100 632 |
| Validación | 2015-01-02 a 2018-10-03 | 79 464 |
| Prueba | 2019-01-02 a 2026-07-22 | 159 432 |

La conservación de la distribución de cada conjunto frente al total se evalúa en la sección 6.

**Calidad.** Las 9 dimensiones se auditaron en nb02; nb05 reverifica completitud, consistencia, procesabilidad y temporalidad (0 vacíos preparados, `filed` anterior a la fecha de uso).

## 6. Validación y selección del modelo

**Estrategia.** La partición es cronológica: la etiqueta de un día y la del siguiente comparten 59 de 60 sesiones futuras, y un reparto al azar llevaría casi copias al entrenamiento. Entrenamiento 2010 a 2014, validación 2015 a 2018 (cuatro años) y prueba 2019 a 2026-07-22, con 60 sesiones descartadas en cada frontera (5 040 filas por frontera): 0 filas con fuga, frente a 5 040 por frontera sin brecha. La selección se fijó antes de abrir la prueba: BSS medio (mejora de la probabilidad frente a una tasa constante; §7) en la validación, 25 combinaciones, y gana la más simple si hay empate. Los IC son bootstrap por bloques de 60 fechas ([detalle](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/09_validacion.md)).

**Conservación de la distribución.** Se compara cada conjunto con el total (339 528 filas, sin brechas ni filas sin etiqueta; la prueba pesa 47 %) con tres criterios fijados antes de medir.

| Criterio | Entrenamiento | Validación | Prueba |
|---|---|---|---|
| Tasa de toque, dif. ≤ 3 pp (puntos porcentuales) | No: 5,49 | No: 3,54 | Sí: 1,70 |
| Mediana de σ252, dif. ≤ 20 % | Sí: −13,6 % | Sí: −9,0 % | Sí: +15,4 % |
| Peso por decil, dif. ≤ 5 pp | No: 10,14 | No: 7,90 | No: 8,31 |

No se conservan 5 de 9 (nb06 §5). Razones: la partición cronológica no se rebalancea y cambió el régimen de volatilidad (σ252 mediana 0,0104, 0,0109 y 0,0138).

**Amenazas.** El modelo se entrena en una época más tranquila que la que enfrentará; se leen los resultados año por año. En 10 de 12 diferencias de tasa el IC95 incluye 0. La prueba ya se vio en la entrega 1 para elegir variables; ahora el modelo se elige solo con validación (2015 a 2018) y la prueba se mide una vez.

![Tasa de toque por año: mínimo de 7,8 % en 2012 y máximo de 34,2 % en 2022 (k = 1).](assets/nb06_tasa_por_anio.png){width=45%}

## 7. Modelos

**Qué se entrenó.** Tres familias y 25 combinaciones de hiperparámetros: árbol de decisión (profundidad 2 a 5 × hoja mínima 500 o 2 000; 8), SVM (lineal con C: 4; RBF (núcleo radial, no lineal) con C × γ: 9) y regresión logística (C: 4). Cuatro variables (magnitud del retorno, σ20/σ252 con σ20 la volatilidad de 20 sesiones, σ252 y k); se entrenó con 20 160 filas (2010 a 2014); el ganador se reentrenó con 2010 a 2018 antes de medirlo una sola vez en la prueba, y es el modelo que sirve la API. La logística se agregó tras ver las otras 21 (el ganador no cambió) (nb07 §1; [detalle y matriz de supuestos](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/10_modelos.md)).

**Métricas.** El **AUC** mide qué tan bien el modelo ordena los casos que tocan el nivel por encima de los que no (0,5 es azar). El **Brier** es el error cuadrático de la probabilidad. El **BSS** es 1 − Brier(modelo) ÷ Brier(referencia); 0 iguala la referencia. Referencias: la tasa de toque constante y la **línea base por decil** (tasa histórica en cada casilla de 10 deciles de σ252 × 4 valores de k).

**Selección, fijada antes de entrenar.** Gana el mayor BSS medio en validación (2015 a 2018); entre las combinaciones a menos de 0,005 del mejor (empatadas) gana la más simple (árbol, SVM lineal, SVM RBF, logística). Ganó el árbol de profundidad 2 y hoja 2 000 por simple, no por mejor: su BSS de 0,1674 está a 0,0043 del mejor (logística, 0,1717) y 14 de 25 combinaciones quedaron empatadas. La validación no distingue algoritmos.

| Prueba (2019 a 2026-07-22) | Hiperparámetros elegidos | AUC | BSS | ΔAUC frente a la línea base [IC95] |
|---|---|---|---|---|
| Árbol (ganador) | profundidad 2, hoja 2 000 | 0,7529 | 0,1489 | **−0,0183** [−0,0261; −0,0120] |
| SVM lineal | C = 0,01 | 0,7783 | 0,1564 | +0,0071 [−0,0021; +0,0155] |
| SVM RBF | C = 0,1; γ = 0,01 | 0,7681 | 0,1586 | −0,0030 [−0,0102; +0,0036] |
| Logística | C = 0,01 | no calculado | no calculado | +0,0107 [+0,0012; +0,0202] |
| Línea base por decil × k | | 0,7712 | 0,1504 | 0 |

**Prueba del ganador.** *Umbral práctico:* ΔAUC ≥ 0,03, fijado antes. *H0:* ΔAUC = 0 (AUC del árbol menos el de la línea base); *H1:* ΔAUC > 0; α = 0,05. *Supuestos:* las filas vecinas son casi copias (autocorrelación mediana 0,883 a una sesión y −0,037 a 60) y los cuatro k de una fecha y acción se parecen (correlación media 0,486); por eso la decisión sale de un bootstrap (remuestreo con reposición de bloques de 60 fechas; 1 898 fechas en 32 bloques), no del p-value; el IC95 bilateral equivale a α = 0,025 unilateral, más estricto que 0,05. La matriz completa de supuestos está en nb07 §6. *Estimación:* ΔAUC −0,0183, IC95 [−0,0261; −0,0120]. *Efecto:* BSS frente a la línea base −0,0018 [−0,0088; +0,0032]. *Decisión estadística:* no se rechaza H0; el IC queda entero bajo 0. *Decisión de negocio:* no accionable, el límite inferior (−0,0261) no alcanza 0,03. **El modelo no supera la línea base**: el ΔAUC es negativo en 7 de 8 años de prueba (solo 2019 es positivo, +0,0018; el peor es 2020, −0,0523), y en validación (2015 a 2018) su BSS frente a la línea base va de −0,0032 a +0,0059. Ningún otro candidato llega a 0,03; la logística supera a la línea base por poco, sin ajuste por comparaciones múltiples.

**Qué sí explica.** Casi todo lo explica k (importancia 0,978; σ252, 0,022) y el AUC del árbol dentro de cada k es 0,5006 en promedio. Cuanto más lejos el nivel, menos toca (38,6 % con k = 0,5; 0,8 % con k = 2). Ni el signo del retorno (ΔBSS 0,0000) ni los 7 indicadores técnicos ayudan. Supera a la línea base en 8 de 21 acciones; la peor es WMT (BSS −0,0222).

![BSS medio en validación de las 25 combinaciones frente a la tasa constante: de 0,1349 a 0,1717; el ganador (0,1674) queda dentro del empate.](assets/nb07_bss_por_combinacion.png){width=45%}

![Calibración en la prueba. El árbol (4 tramos) observa 7,0 % donde dice 4,2 % y 45,6 % donde dice 38,0 %; error medio 3,85 puntos porcentuales, frente a 4,90 de la línea base.](assets/nb07_calibracion.png){width=45%}

**Puente con los KPI.**

| KPI | Métrica del modelo | Qué no dice |
|---|---|---|
| 5 (confianza y adopción) | calibración 3,9 puntos; BSS −0,002 | no mide si el inversor confía más; solo si el porcentaje se parece a lo observado |
| 1 a 4 (tiempo, pantallas, latencia, decisiones) | ninguna; se miden en la sesión 3 | nada sobre ellos |


**Valor.** Con beneficio B (ganancia si el precio toca el nivel) y costo C (pérdida si la señal falla), una señal compensa si recall/fall-out ≥ (1 − p)/p. El recall es la fracción de los toques reales que la señal avisa; el fall-out, la fracción de los no toques que marca por error; p es la tasa de toque. Con los cuatro k mezclados (p = 0,2010 en la prueba) se exige 3,98; con k = 0,5, el caso más favorable, se exige 1,59 (p de entrenamiento 0,3858) y el árbol da 1,06 con el corte elegido en validación. La razón B/C con las respuestas de la sesión 2 es 0,78 (mínimo), 1,26 (central) y 1,97 (máximo); B viene solo de la respuesta del autor: **no es una medición** (nb07, cálculo de valor).

**Simulación de salidas** (52 semanas; 1 848 orígenes en prueba; nb08). Con k = 0,5; 1 y 1,5, el BSS en prueba frente a la tasa de 2011 a 2013 es 0,1601; 0,3478 y 0,288, pero la probabilidad sale alta: con k = 1 dijo 0,4117 y pasó 0,2927, y el error de calibración (0,1101; 0,119; 0,0718) no cumple el criterio de 0,05. Es orientación, no pronóstico.

**Oportunidades de mejora.** Más variables, pues hoy solo se usan magnitud y k y faltan las de contexto de mercado; k continuo en lugar de 4 valores; entrenar con todas las filas, no una de cada cinco; validar con más de 4 años; y reentrenar y reevaluar por año, porque el modelo envejece con el cambio de régimen de volatilidad ([detalle](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/10_modelos.md)).

## 8. Producto de datos

El producto tiene un dashboard, una API y una tarea diaria de datos. Despliegue y comprobaciones: [`docs/entrega_2/11_producto.md`](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/11_producto.md).

![Arquitectura: el dashboard solo habla con la API; la API lee los datos de producción y guarda en Supabase; la tarea diaria actualiza los datos y, con su commit, redespliega la API y el dashboard. El usuario nunca toca la base de datos. Son cuatro plataformas de plan gratuito, y la tarea diaria corre cada día hábil a las 22:30 UTC.](assets/diagrama_arquitectura.png){width=80%}

| Pieza | Plataforma (plan gratuito) | Qué hace |
|---|---|---|
| Dashboard | Streamlit Community Cloud | Muestra la vista única de seis niveles; solo consume la API |
| API (FastAPI) | Render | Carga el modelo (`app/modelo/modelo.joblib`), lee `data/produccion` y calcula las lecturas |
| Base de datos | Supabase | Guarda las decisiones anotadas y los niveles de cada usuario |
| Tarea diaria | GitHub Actions | Cada día hábil (22:30 UTC) descarga yfinance y EDGAR, recalcula y sube `data/produccion` |

Código: [`app/api/main.py`](https://github.com/louis97/asistente-financiero/blob/entrega-2/app/api/main.py) y [`actualizar.yml`](https://github.com/louis97/asistente-financiero/blob/entrega-2/.github/workflows/actualizar.yml).

Las rutas abiertas son `/estado` (fecha del último dato), `/serie/{ticker}` (serie del ticker), `/lecturas` (lecturas de cada nivel), `/riesgo/{ticker}` (panel de riesgo) y `/modelo` (metadatos del modelo). Con código van `/decisiones` y `/niveles/{ticker}`, que leen y guardan lo del usuario.

Las rutas con registro piden alias y código personal (12 o más caracteres). La API guarda solo la huella del código, cada alias ve solo sus filas y un acceso errado se rechaza sin más detalle (código 401).

### Reglas visibles para el usuario

- **Industria no validada (requerimiento de la entrega 1).** Para un ticker fuera de la industria piloto, el dashboard muestra una insignia y un aviso sobre las probabilidades; la lectura fundamental y el panel de riesgo sí se muestran. Si el ticker no está en los datos, la API lo descarga de EDGAR a demanda, con caché de 24 horas.
- **Horizonte de la simulación:** 52 semanas, no editable.
- **Apoyo a la decisión:** el producto muestra lecturas; la decisión es del usuario.

### Despliegue y arranque en frío

- API: <https://asistente-api-srpx.onrender.com/estado>. Dashboard: <https://asistente-financiero-fylhdvqxwbhste9wkbbvgt.streamlit.app/>. Documentación de las rutas: <https://asistente-api-srpx.onrender.com/docs>.
- En el plan gratuito de Render la API se duerme tras unos 15 minutos sin tráfico. La primera petición tarda cerca de 1 minuto.
- Si la tarea diaria falla, no escribe nada y el dashboard sigue mostrando el último dato bueno, con su fecha visible.
- Límite declarado: la API, de uso académico, no limita el uso por cliente.

## 9. Retroalimentación de la organización

Cuatro interacciones con el colega inversor (stakeholder) y el autor (usuario y diseñador a la vez: sesgo declarado); la segunda solo con el colega. Detalle en la [bitácora](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/12_bitacora.md).

| # | Fecha y modalidad | Acuerdos | Cambios |
|---|---|---|---|
| 1 | 2026-10-17, entrevista y formulario | Problema: tiempo, ventanas, demora, decisiones sin registro | Objetivos y KPI de la entrega 1 |
| 2 | 2026-10-18, asíncrona, pantalla de ejemplo | Cinco hallazgos: conceptos sin explicar, pantalla sobrecargada, niveles en %, expectativa de un veredicto, formulario atado al contexto | Definiciones y columna en %; no se adopta el veredicto |
| 3 (sesión 2) | 2026-11-26, asíncrona, hoja escrita | Objetivo general: una sola pantalla con el análisis de la acción. Específicos: menos páginas, decisiones anotadas, entender y confiar en la pantalla. Sin acuerdo en cómo medir; se conservan los cinco KPI | Línea base de dos usuarios; razón beneficio/costo (mejor precio de entrada frente al costo de esperar; el beneficio sale de una sola respuesta) 0,78 mínimo, 1,26 central, 1,97 máximo |
| 4 (sesión 3) | 2026-11-29, dashboard publicado con reloj y hoja escrita | Sin decisiones conjuntas; señales de uso | Alertas, explicación más visual, plazo de salida elegible: oportunidades |

### Mediciones de los KPI (sesión 3)

Línea base declarada; medición con reloj: asociación, no causa.

| KPI (meta) | Línea base | Con el dashboard | Lectura |
|---|---|---|---|
| 1. Minutos por acción (menos de 5) | Colega 150; autor 48 o más | Mediana: colega 4; autor 1 | Ambos bajo la meta; la del autor es un piso |
| 2. Ventanas por acción (1) | 3–5, los dos | Máximo 2, los dos | Baja a 1–2 pero no cumple |
| 3. Latencia (1 día o menos) | 3–7 días | Sin medición | Sin reporte nuevo aún |
| 4. Decisiones documentadas (100 %) | Colega 10 de 10; autor 0 de 10 | Colega 0 de 2 órdenes, puestas antes de la sesión; anotó con ayuda la decisión del ejercicio; autor 1 de 1 | Solo el autor lo cumple; el 0 de 2 del colega es previo al uso y no coincide con su 10 de 10 declarado: se reportan ambos |
| 5. Puntaje medio de los ítems 6.1 a 6.7 (4 o más en cada uno) | Colega 3,43; autor 4,43 | Colega 3,57 (3 de 7 ítems con 4 o más); autor 4,14 (6 de 7); lo usaría 1 de 2 | No cumple en ambos |

Ambos lograron cada acción, el colega con ayuda una vez (panel de riesgo bajo el gráfico), y contestaron que la probabilidad de entrada "informa, pero no cambia lo que haría"; el ítem 6.4 (confiar en ella para el momento) quedó en 2 (colega) y 1 (autor), coherente con que el modelo no supera la línea base (§7).

**Limitaciones.** Dos personas, una es el autor y construyó la herramienta: n = 2 da señales, no estadísticas. La línea base es declarada, la sesión 3 es única y las acciones no fueron las mismas.

## 10. Conclusiones

**En una línea:** el producto está construido y en línea. En la sesión 3 el tiempo por acción quedó bajo la meta, pero la probabilidad de entrada no aporta: el modelo no mejora una regla simple por nivel de volatilidad. La herramienta es de apoyo: no dice comprar ni vender.

**1. ¿Se cumplieron los objetivos?** En parte. La API y el dashboard respondieron el 2026-11-27 ([detalle](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/11_producto.md)). La sesión 3 (2026-11-29) se midió con reloj en el colega y el autor, que construyó la herramienta. El tiempo por acción cumplió la meta; las ventanas por acción y la confianza no. El KPI 3 (latencia del reporte) sigue sin medición: su registro está vacío. *Qué cambia:* hay una herramienta usable. *Qué no cambia:* no hay evidencia independiente, solo dos usuarios.

**2. Mayores dificultades.**

- **Sesión 2 asíncrona:** el colega no entendió una pregunta de valor y no la respondió; el beneficio estimado viene de una sola persona.
- **Arranque en frío:** la API gratuita duerme; la primera llamada tarda cerca de 1 minuto.
- **Datos viejos:** el dashboard decía "industria sin comparar" en las 21 empresas; desde el 2026-11-27 entran 16 pares.
- **Mercado distinto entre épocas:** la σ252 mediana pasa de 0,0104 en entrenamiento a 0,0138 en prueba. De 9 criterios de conservación de la distribución, 5 fallan (la tasa de toque y el peso por decil de σ252); la σ252 sí cumple (nb06 §5; [09_validacion.md](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/09_validacion.md)).

**3. Impacto en los KPI.** Línea base declarada (sesión 2) frente a medición con reloj (sesión 3); asociación, no causa; cifras por rol en la sección 9. El tiempo por acción quedó bajo la meta en ambos. Las ventanas por acción bajaron de 3–5 a 2, sin llegar a 1. La latencia sigue sin medición. Las decisiones anotadas se cumplen solo en el autor. La confianza no llegó a la meta. La razón beneficio/costo es 0,78 (mínimo), 1,26 (central) y 1,97 (máximo): es una estimación con las respuestas de la sesión 2, no una medición (nb07 §8). *Qué cambia:* el tiempo por acción bajó con la herramienta, en asociación, no como efecto probado. *Qué no cambia:* la confianza en la probabilidad, coherente con el punto 5.

**4. Condiciones de los datos para mejores resultados.**

- **Más industrias:** hoy hay una, consumo defensivo, con 21 empresas.
- **Más historia:** los datos gratuitos empiezan en 2009.
- **Menos sesgo de supervivencia:** las 21 empresas son las vigentes en 2026.
- **Más años de validación:** son 4, y 14 de 25 combinaciones de modelo quedaron empatadas ([10_modelos.md](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/10_modelos.md)).
- **Más usuarios:** hoy son dos.

**5. ¿El mejor modelo es suficiente?** **No, como señal de probabilidad.** En la prueba (2019 a 2026) el árbol ordena los casos peor que la línea base, la regla simple por volatilidad (AUC 0,753 frente a 0,771; 0,5 es azar; nb07 §5), y todo el rango plausible de la diferencia queda bajo cero: no es accionable (§7). Casi todo lo explica la distancia `k` al nivel: con la misma `k`, el árbol ordena como el azar (AUC 0,50; [10_modelos.md](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/10_modelos.md)). Con los 7 indicadores técnicos no se detecta mejora (§7). *Qué cambia:* la probabilidad de entrada se presenta como referencia, no como señal. *Qué no cambia:* el aporte del producto: seis niveles con lectura fundamental, simulación de salidas (orientativa: sus probabilidades salen altas frente a lo observado, §7), panel de riesgo y registro de decisiones. Con n = 2 no se concluye más.

**Acciones próximas del proyecto** (de desarrollo, no consejos de inversión): validar con al menos 3 inversores y medir el KPI 3; replicar el pipeline en una segunda industria ([07_conclusiones.md](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_1/07_conclusiones.md), §7.4); probar variables de contexto de mercado y `k` continuo, entrenar con todas las filas y reentrenar por año ([10_modelos.md](https://github.com/louis97/asistente-financiero/blob/entrega-2/docs/entrega_2/10_modelos.md)).

