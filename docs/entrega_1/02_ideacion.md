# Punto 2. Ideación

*Asistente bursátil para el inversor value colombiano. Entrega 1, MINE-4101 Ciencia de Datos Aplicada (Universidad de los Andes). Autor: Louis Gualtero.*

Este documento diseña el producto de datos que responde al problema del punto 1 ([01_negocio.md](01_negocio.md)). La evidencia del proceso actual proviene de la entrevista y el formulario de auditoría con el inversor y de la experiencia del propio autor, resumidas sin nombres de terceros en [evidencia_diagnostico.md](evidencia_diagnostico.md). Son dos observaciones (un participante y el autor), por lo que lo que sigue describe un caso de diseño y no una muestra representativa. Los valores del mockup son ilustrativos. En la entrega 1 el producto solo se diseñó (no se construyó el modelo final, la API ni el dashboard). *Nota del 2026-11-27: producto desplegado; modelo final: árbol de decisión (elegido en la entrega 2); ver [11_producto.md](../entrega_2/11_producto.md). Se conserva el texto original de la entrega 1 donde describe el diseño.*

## 2.1 Alcance piloto

El producto se diseña para servir a cualquier industria y en esta entrega se **desarrolla y prueba el pipeline de EDA en una sola, consumo defensivo**, con 21 empresas del [ETF sectorial XLP](glosario.md) (criterios: estar en el XLP y tener precios desde 2009) más dos referencias: el [SPY](glosario.md) (el mercado) y el XLP (el sector). La razón de elegir este sector se explica en [01_negocio.md §1.5](01_negocio.md). Para un ticker de una **industria no validada**, el panel se marca de forma visible como "industria no validada": muestra la lectura fundamental y el panel de riesgo descriptivo, y las probabilidades (técnica y de salidas) llevan la advertencia de que el modelo no fue validado en esa industria. Este marcado es un requerimiento obligatorio ([Must](#24-requerimientos), RF11). La extensión a una segunda industria queda como acción próxima en el [punto 7](07_conclusiones.md); el modelo técnico y la simulación se entrenan y validan en cada industria en la entrega 2.

## 2.2 Usuarios

Los usuarios son los dos integrantes del grupo de inversión descrito en [01_negocio.md §1.1](01_negocio.md): el colega inversor (el stakeholder, participante 1) y el autor (participante 2). Ambos son inversores intermedios colombianos que compran acciones de EE.UU. [al contado](glosario.md), solo en [posición larga](glosario.md) y con [enfoque value](glosario.md), es decir, compran acciones que consideran baratas frente a lo que gana la empresa (pagan poco por cada dólar de utilidad). A lo largo de este documento se le llama Andrés, un nombre ficticio que resume lo observado en la entrevista y en el formulario. Andrés conoce los [múltiplos](glosario.md) ([P/E](glosario.md), [P/B](glosario.md), [ROE](glosario.md), [margen operativo](glosario.md), [deuda/patrimonio](glosario.md)) y el análisis técnico básico ([fuerza relativa a 14 días (RSI)](glosario.md), [medias móviles](glosario.md), [canales de rango máximo-mínimo](glosario.md), volumen). Escoge empresas "a bajo precio" con un [screener](glosario.md), según patrimonio, utilidad y deuda, y exige que el modelo de negocio le guste. Compara los [ratios](glosario.md) de la empresa con su industria y con su propia historia, y busca el punto de entrada con gráficos mensuales de 15 años o semanales de 5 años.

Su rutina es de fin de semana. Hace el análisis, deja un límite de compra o de venta en el bróker y confía en él durante la semana. Su meta es comprar buenas empresas a un precio razonable y salir cuando el precio refleje su escenario. Su frustración es que el trabajo se rehace con cada reporte trimestral: procesar los reportes nuevos le toma de 2 a 3 horas, a veces deja pasar días y la tarea se complica cuando muchos reportes salen seguidos. No tiene un lugar donde anotar lo que concluye, hace la comparación entre fundamentales y gráfico "mentalmente" y resuelve el riesgo con una alarma en el bróker. Dijo que le gustaría tener un lugar donde ver ambos análisis, un ranking por industria de los ratios principales y una lectura técnica de las posiciones bien ubicadas.

El segundo usuario es el propio autor, que además diseña el producto (sesgo declarado en [01_negocio.md §1.1](01_negocio.md)), con un proceso más corto (dos cambios de pantalla como mínimo ideal) y el mismo vacío de registro. Pidió ratios clave, nivel de riesgo y una propuesta de valor resumida en una frase. Ambos coincidieron en que el análisis debe ejecutarse a demanda o con la frecuencia que dicte el usuario, no en continuo, y en que habría que evitar mantener un límite de compra si un reporte cambia el precio de forma negativa.

## 2.3 Proceso actual y dolores

La tabla reconstruye el proceso a partir de las respuestas del participante y del autor. Donde el tiempo no fue declarado se indica, y no se estima.

| Paso | Actor | Herramienta | Tiempo (fuente) | Salida |
|---|---|---|---|---|
| 1. Screening de empresas baratas por patrimonio, utilidad y deuda | Inversor | Screener web (Finviz) | No declarado | Lista corta de candidatas |
| 2. Comparar los ratios (ROE, margen, utilidad por acción, P/E, P/B, deuda, entre otros) con la industria y con la historia de la empresa | Inversor | Herramienta de fundamentales | No declarado | Juicio mental sobre si la empresa está barata |
| 3. Análisis técnico para escoger el punto de entrada (fuerza relativa, volumen, medias móviles, soportes y resistencias, canal de rango; mensual a 15 años o semanal a 5 años) | Inversor | Plataforma de gráficos (TradingView) | No declarado | Nivel de entrada mental |
| 4. Cruce entre fundamentales y gráfico | Inversor | Varias pantallas, de cabeza | 2 a 15 cambios de pantalla por activo (entrevista: 10 a 15; autor: 2 como mínimo) | Ninguna anotación; no hay registro |
| 5. Actualizar el análisis tras un reporte trimestral | Inversor | Las mismas herramientas | 2 a 3 horas, a veces con días de retraso (formulario) | Niveles posiblemente desactualizados |
| 6. Fijar el límite de compra o venta y vigilarlo | Inversor | Alarma o límite en el bróker | No declarado | Orden o alarma, sin cuantificar el riesgo |

La conclusión del diagnóstico es que el inversor actúa como enrutador manual de datos entre herramientas que no se comunican. Los pasos 4 y 5 concentran el costo en tiempo, y los pasos 2 y 6 concentran el riesgo de decidir con información vieja o con una medida de riesgo a ojo.

Los dolores, ordenados por el costo que declaró el usuario y por su efecto sobre la decisión, se conectan con el requerimiento de la sección 2.4 que los atiende, con el componente de la sección 2.5 que lo implementa y con el KPI del [punto 1](01_negocio.md) que permite verificarlos.

| Prioridad | Dolor (evidencia) | Requerimiento (§2.4) | Componente (§2.5) | KPI |
|---|---|---|---|---|
| 1 | Latencia tras cada reporte: 2 a 3 horas, a veces días, y los niveles por múltiplo quedan desactualizados | RF5: recalcular los niveles por múltiplo al publicarse un reporte (precio = múltiplo × utilidad por acción de los últimos 12 meses) | Capa de datos y API | KPI 3 y KPI 1 |
| 2 | Fragmentación: 2 a 15 cambios de pantalla y comparación "mental" | RF1 a RF4: los 6 niveles y las 3 lecturas en una vista única | Dashboard, que consume la API | KPI 2 y KPI 1 |
| 3 | Riesgo medido a ojo o con una alarma | RF6: panel de riesgo descriptivo ([volatilidad](glosario.md), [percentil 5](glosario.md), [caída máxima](glosario.md), caídas fuertes y dependencia del sector con [R²](glosario.md) y [ΔR²](glosario.md)) | Módulo analítico del panel de riesgo | KPI 5 |
| 4 | No hay dónde anotar lo que se concluye | RF8: registro de decisiones con fecha, nivel, lectura y nota | API y dashboard | KPI 4 |
| 5 | No se sabe si el nivel es razonable frente a la historia y la industria | RF2: lectura fundamental comparativa ([percentiles](glosario.md) frente a la historia y la industria, con el [P/E normalizado](glosario.md)) | Módulo analítico de percentiles | KPI 1 y KPI 5 |
| 6 | Timing de entrada solo con gráficos y patrones básicos | RF3 y RN1: probabilidad del modelo técnico frente a la [línea base por decil de σ](glosario.md) | Modelo de aprendizaje de máquina (ML) | KPI 5 |

## 2.4 Requerimientos

Los requerimientos se priorizan con MoSCoW (Must, Should, Could, Won't para esta entrega) y cada uno tiene un criterio de verificación.

| ID | Requerimiento funcional | MoSCoW | Verificación |
|---|---|---|---|
| RF1 | Mostrar 3 niveles de entrada (valoración histórica, deep value, value; de la más lejana a la más cercana al precio actual) y 3 de salida (negativo, base, positivo), definidos en precio y en múltiplo en paralelo | Must | Para un ticker, aparecen los 6 niveles con ambas definiciones |
| RF2 | Lectura fundamental comparativa por nivel: múltiplo implícito, percentil frente a la historia propia (P/E sobre la [utilidad por acción de los últimos 12 meses (EPS TTM)](glosario.md)) y percentil frente a su industria, más el percentil del P/E normalizado (precio ÷ promedio de 3 años de utilidad por acción) como lectura principal del "barata frente a su historia"; cuando aplique, lectura de [trampa de valor](glosario.md) según la descomposición de la pregunta P2 (precio frente a utilidades promedio); ROE, margen y deuda como contexto de calidad | Must | Cada fila muestra ambos percentiles con datos ≤ t, incluyendo el P/E normalizado |
| RF3 | Lectura técnica diaria por nivel de entrada: probabilidad del modelo técnico explicable (árbol de decisión, elegido en la entrega 2; en la entrega 1 era «árbol de decisión o SVM, según la selección») frente a la línea base por decil de volatilidad y su incertidumbre | Must | La probabilidad se muestra junto a la línea base y al desempeño histórico del modelo |
| RF4 | Lectura probabilística semanal por nivel de salida: probabilidad y tiempo estimado de alcance mediante simulación por **remuestreo de bloques de semanas históricas** de la acción (el XLP solo alinea las fechas del remuestreo y no cambia la probabilidad de alcance) | Must | Cada nivel muestra la probabilidad con su rango de incertidumbre y la fecha de los datos usados |
| RF5 | Recalcular los niveles por múltiplo al aparecer un reporte nuevo (trimestral o anual); esta entrega ya ingiere ambos y construye la utilidad por acción de los últimos 12 meses | Must | La fecha de recálculo menos la fecha del reporte publicado es ≤ 1 día (KPI 3; medición operativa en la entrega 2) |
| RF6 | Panel de riesgo descriptivo con cinco cifras: volatilidad anualizada, percentil 5 del retorno semanal, caída máxima (drawdown), frecuencia de caídas fuertes (semanas con pérdida mayor que dos veces la volatilidad reciente) y dependencia del sector (R² del modelo mercado + sector y ΔR² del sector, calculados como en nb04 §6.3) | Must | Las cinco cifras aparecen para cada ticker del universo piloto |
| RF7 | Permitir que el usuario ajuste sus niveles y umbrales | Should | El usuario edita un nivel y la pantalla se recalcula |
| RF8 | Registro de decisiones con fecha, nivel y nota | Should | Hay una entrada por decisión (KPI 4) |
| RF9 | Extensión futura: escenarios del sector en la simulación (hoy el XLP solo alinea las fechas y no cambia la probabilidad; por ejemplo, filtrar bloques de semanas con el ETF a la baja, que sí la cambiaría) | Could | El usuario cambia el supuesto del ETF y ve el efecto |
| RF10 | Alertas automáticas, conexión al bróker, gestión de portafolio, screening de todo el mercado, calcular el valor intrínseco o sugerir niveles | Won't | Fuera del alcance (entrega 2 en adelante) |
| RF11 | Para un ticker de una industria no validada, marcar visiblemente "industria no validada" y advertir que las probabilidades no están validadas en esa industria | Must | Un ticker fuera del universo piloto muestra la marca y las probabilidades con advertencia; la lectura fundamental y el panel de riesgo descriptivo sí se muestran |

**Los seis niveles, en llano.** Cada nivel es un precio que **fija el usuario** con su propia valoración (la herramienta no estima el valor intrínseco ni propone niveles; ver RF10, RN1 y el hallazgo H3 de §2.9, en el que el participante los pensaba como % de ganancia). Cada precio se expresa también como múltiplo, es decir, cuántas veces la utilidad por acción (precio = múltiplo × utilidad por acción). Las tres entradas quedan por debajo del precio actual y las tres salidas, por encima.

El ejemplo es **ilustrativo** y es el mismo del mockup: una acción a 70,00 USD con utilidad por acción de 2,80 USD (múltiplo actual: 25 veces).

| Entrada (compra) | Qué significa | Ejemplo ilustrativo |
|---|---|---|
| Valoración histórica | El precio al que el usuario considera que hay que empezar a comprar con decisión porque la empresa está muy barata; la entrada más lejana (la más baja) | 56,00 USD (20 veces la utilidad por acción) |
| Deep value | Un precio por debajo de value, en el que la empresa le resulta más atractiva; la entrada intermedia | 61,60 USD (22 veces) |
| Value | El precio al que la empresa empieza a sonar atractiva para comprar; la entrada más cercana al precio actual | 67,20 USD (24 veces) |

| Salida (venta) | Qué significa | Ejemplo ilustrativo |
|---|---|---|
| Negativo | El precio de venta del usuario si el escenario es adverso | 75,60 USD (27 veces) |
| Base | El precio de venta del usuario en su escenario esperado | 81,20 USD (29 veces) |
| Positivo | El precio de venta del usuario si el escenario es favorable | 89,60 USD (32 veces) |

| ID | Requerimiento no funcional | MoSCoW | Verificación |
|---|---|---|---|
| RN1 | Explicabilidad: el modelo técnico es explicable (árbol de decisión, elegido en la entrega 2; en la entrega 1 era «árbol de decisión o SVM, según la selección»), de modo que se pueda leer qué pesa en cada probabilidad; la probabilidad del modelo técnico se presenta como tal, nunca como "compra" o "vende" | Must | Cada probabilidad viene con su rango de incertidumbre, línea base y errores históricos |
| RN2 | Sin look-ahead: toda lectura en t usa solo datos ≤ t y la fecha publicada del reporte | Must | Reglas del [punto 4](04_enfoque_analitico.md), sección 4.3 |
| RN3 | Latencia de actualización ≤ 1 día tras un reporte | Must | KPI 3 |
| RN4 | Datos gratuitos (yfinance, autoridad de EE.UU. y Damodaran) y reproducibles mediante instantáneas con fecha | Must | Todo corre sin claves de pago |
| RN5 | Disclaimer visible: "No es asesoría de inversión" | Must | Presente en cada pantalla |
| RN6 | Ejecución a demanda o con la frecuencia que fije el usuario, no en tiempo real | Should | Coincide con lo pedido en la entrevista |
| RN7 | Respuesta de la API para un ticker en un tiempo interactivo | Could | Se medirá en la fase de construcción |
| RN8 | Ayuda contextual (tooltips) para cada término técnico de la pantalla (AUC, Brier, calibración, línea base, percentil, σ, P/E, P/B, ΔR², simulación) | Must | Cada término tiene un tooltip de una línea, coherente con el glosario |

## 2.5 Componentes analíticos y tecnológicos

El producto se compone de cuatro módulos analíticos y tres tecnológicos. Cada módulo se justifica por la lectura o el requerimiento que atiende.

| Tipo | Componente | Función | Justificación | Requerimientos |
|---|---|---|---|---|
| Analítico (ML) | Modelo técnico explicable (árbol de decisión, elegido en la entrega 2; en la entrega 1 era «árbol de decisión o SVM, según la selección»), con la magnitud de retornos (`\|r_t\|`, [volatilidades de 20 y 252 sesiones](glosario.md)) y los [indicadores técnicos](glosario.md) que la pregunta P4 justifique; solo usa información de precios | Estima la probabilidad diaria de que el precio toque el nivel de entrada en N [días hábiles](glosario.md) antes de escaparse hacia arriba | Un modelo explicable permite leer la contribución de cada variable, y la selección de la entrega 2 mide si la no linealidad aporta (P4 solo detecta el aporte lineal) | RF3, RN1 |
| Analítico | Percentiles sobre historia propia e industria, incluido el **P/E normalizado** (precio ÷ promedio de 3 años de utilidad por acción) y la descomposición del cambio del P/E normalizado en precio y utilidades promedio | Ubica cada nivel frente a la historia y la industria y marca "trampa de valor" cuando el "barata" se explica por la caída de la utilidad promedio y no por el precio | Responde "¿es razonable este nivel?" y "¿el 'barata' es temporal?" (P2 y P3 del [punto 4](04_enfoque_analitico.md)) | RF2 |
| Analítico | Simulación por **remuestreo de bloques de semanas** de la acción; el XLP solo alinea las fechas | Probabilidad y tiempo estimados de alcanzar cada nivel de salida | Conserva el agrupamiento de la turbulencia sin suponer una forma paramétrica de los retornos; el XLP no cambia la probabilidad (ver el notebook 08, §1, de la entrega 2) | RF4, RF9 |
| Analítico | Panel de riesgo descriptivo (5 cifras directas) | Cuantifica el riesgo que hoy se mide a ojo con medidas interpretables | Volatilidad anualizada, percentil 5, caída máxima, frecuencia de caídas fuertes y dependencia del sector (R² del modelo mercado + sector y ΔR² del sector; cálculo en nb04 §6.3) | RF6 |
| Tecnológico | Capa de datos: yfinance, autoridad de EE.UU. (SEC EDGAR) y Damodaran, en pandas en memoria | Lee las fuentes y reconstruye el panel con la fecha publicada de cada reporte | No es un proyecto de ingeniería de datos; solo se guarda una instantánea con fecha para reproducir el análisis (diseño de la entrega 1; nota del 2026-11-27: producto desplegado, con tarea diaria que actualiza `data/produccion` y decisiones y niveles guardados en Supabase) | RN2, RN4 |
| Tecnológico | API REST (FastAPI) | Endpoints de niveles, análisis fundamental, probabilidad y riesgo | Separa el cálculo de la presentación y permite probar cada módulo | RF1 a RF6, RF8, RF11 |
| Tecnológico | Dashboard (Streamlit) | Muestra la vista única y consume la API | Es rápido de construir y suficiente para la validación con el usuario | RF1 a RF8, RF11 |

### Un nivel expresado en "volatilidades" (ejemplo numérico)

Para que el modelo técnico compare un nivel entre acciones distintas, lo traduce a cuántas volatilidades diarias (qué tanto se mueve la acción en un día típico) por debajo del precio actual queda, en N días hábiles: `k = ln(P_t / nivel) / (σ_diaria · √N)`. **Ejemplo (ilustrativo):** con el precio en 100, el nivel de entrada en 92 (una caída deseada de 8 %), una volatilidad diaria de 1,5 % y N = 60 días hábiles, k ≈ 0,72; un k mayor es un nivel más lejano para esa acción.

El flujo de datos se resume así:

```mermaid
flowchart LR
    A1[yfinance: precios y volumen] --> D[Capa de datos en pandas]
    A2[Autoridad EE.UU.: reportes XBRL con fecha de publicación] --> D
    A3[Damodaran: múltiplos por industria] --> D
    D --> M1[Indicadores técnicos y etiqueta de entrada diaria]
    D --> M2[Ratios TTM, percentiles y P/E normalizado]
    D --> M3[Remuestreo por bloques de la acción, fechas alineadas al XLP]
    D --> M4[Panel de riesgo descriptivo: 5 cifras]
    M1 --> S[Modelo técnico explicable]
    S --> API[API REST FastAPI]
    M2 --> API
    M3 --> API
    M4 --> API
    API --> UI[Dashboard Streamlit]
    UI --> U[Inversor value]
    U -->|ajusta niveles y umbrales| UI
    U -->|registra decisión| L[(Log de decisiones)]
```

El recálculo por reporte nuevo entra por la rama de la autoridad de EE.UU.: cambios en la utilidad por acción de los últimos 12 meses se propagan a los niveles por múltiplo, a los percentiles y a la simulación sin intervención del usuario.

## 2.6 Cadencia de cada lectura

- **Técnica (modelo técnico):** se actualiza **cada día**, porque la volatilidad y los indicadores técnicos cambian a diario.
- **Fundamental:** se actualiza **con cada reporte nuevo** (trimestral o anual) de la autoridad de EE.UU., porque los ratios cambian solo cuando se publica una nueva cifra.
- **Probabilística (simulación) y panel de riesgo:** se actualizan **cada semana**, porque el horizonte del inversor y la frecuencia natural de los retornos para esta rama son semanales.

## 2.7 Mockup

**Leyenda breve (cómo leer la imagen).**

- Azul: las tres entradas (compra), por debajo del precio actual. Naranja: las tres salidas (venta), por encima. Los seis precios los fija el usuario (§2.4).
- Cada fila trae el precio, el múltiplo y la lectura que le corresponde: en las entradas, la probabilidad del modelo técnico junto a su línea base; en las salidas, la probabilidad por simulación con su rango.
- Todos los valores son ilustrativos (la acción de ejemplo está a 70,00 USD); la tabla de §2.4 repite los seis precios.

El panel de riesgo descriptivo trae las cinco cifras (incluidos [R²](glosario.md) y [ΔR²](glosario.md) del ticker de ejemplo con las cifras reales de nb04 §6.3) y el gráfico de precio con los seis niveles marca el precio actual con una **frase descriptiva** ("entre Valoración histórica $67.20 y Salida negativo $75.60"), sin veredicto. La etiqueta de entrada usa N = 60 días hábiles. Los valores de niveles y probabilidades son ilustrativos y están marcados como tales en la imagen; las cifras del panel de riesgo del ticker de ejemplo salen de las [instantáneas](glosario.md) de `data/snapshots/`. Se genera con `scripts/mockup.py`.

![Mockup del dashboard (v2, valores ilustrativos). La franja "Cómo leer esta pantalla" define los 8 términos clave (incluye SVM) en una línea; la tabla separa P/E y P/B, agrega la columna "% vs. precio actual" y rotula la columna técnica "modelo SVM, se entrena en la entrega 2"; las notas 1 a 3 bajo la tabla llevan la lectura "¿suele ser temporal?" de la fundamental para las tres entradas; el panel de riesgo descriptivo tiene 5 filas espaciadas con una línea de ayuda cada una; la marca del precio actual sobre el gráfico lleva una frase descriptiva ("entre Valoración histórica $67.20 y Salida negativo $75.60"), sin veredicto. La versión que vio el stakeholder (v1) se conserva en `assets/mockup_v1.png`.](../../entregables/entrega_1/assets/mockup.png)

El mockup usa el orden de la entrega 1; desde la entrega 2 los nombres de las entradas siguen la definición del inversor (ver la tabla [«Los seis niveles, en llano»](#24-requerimientos)).

*Diseño de la entrega 1; valores ilustrativos; los nombres de nivel siguen §2.4; el modelo final es un árbol.*

La tabla relaciona cada elemento del mockup con los requerimientos de la sección 2.4, de modo que ningún requerimiento Must queda sin un elemento que lo represente y ningún elemento queda sin requerimiento. Los botones son de maqueta: no hacen nada en el wireframe.

| Elemento del mockup | Requerimiento |
|---|---|
| Encabezado con ticker, precio y fecha publicada del último reporte | RF5, RN2, RN3 |
| Filas de los 6 niveles con precio y múltiplo implícito, y marcador de divergencia precio frente a múltiplo | RF1 |
| Columnas de percentil histórico y de la industria (incluido el P/E normalizado) | RF2 |
| Columna del modelo técnico con intervalo y línea base por decil de volatilidad al lado | RF3, RN1 |
| Recuadro "Desempeño histórico" (AUC, Brier y calibración) | RF3, RN1 |
| Columna de probabilidad por simulación (bloques de semanas de la acción) | RF4 |
| Panel de riesgo descriptivo (5 cifras) | RF6 |
| Gráfico de precio con los 6 niveles | RF1 |
| Botón "Editar nivel" | RF7 |
| Botón "Registrar decisión" | RF8 |
| Marca "industria no validada" (para tickers fuera del piloto) | RF11 |
| Disclaimer "No es asesoría de inversión" | RN5 |
| Sin elemento en el wireframe: se implementa en el dashboard (ayuda contextual con tooltips para cada término técnico) | RN8 |
| Sin elemento en el wireframe: RF9 (Could, escenarios del sector), RN4 (datos gratuitos) y RN6 (ejecución a demanda), que son propiedades del sistema y no de la pantalla | RF9, RN4, RN6 |

## 2.8 Principios de diseño

Primero, el usuario ajusta sus niveles y umbrales. La literatura sobre aversión al algoritmo muestra que las personas pierden confianza en un modelo después de verlo equivocarse, pero la recuperan cuando pueden modificar su resultado, aunque sea un poco (Dietvorst et al., 2015 y 2018). Por eso los seis niveles son del usuario y el modelo solo les asigna probabilidades (RF7). Segundo, la probabilidad del modelo técnico se presenta con su incertidumbre, su línea base y su desempeño histórico, incluidos los errores, y nunca como "compra" o "vende". El uso de ayudas automatizadas lleva a complacencia y a sesgo de automatización cuando el usuario delega el juicio (Parasuraman & Manzey, 2010), y una probabilidad con su contexto invita a contrastar y no a obedecer (RN1). La comprobación de que esta presentación aumenta la confianza no se obtuvo en la validación asíncrona del 2026-10-18 porque el formulario no se respondió ([validacion_stakeholder.md](validacion_stakeholder.md)); queda para la validación con prototipo navegable ([punto 7](07_conclusiones.md) §7.4).

## 2.9 Validación con el stakeholder

El 2026-10-18 se envió al inversor, de forma asíncrona por mensajería, el mockup v1 ([`assets/mockup_v1.png`](../../entregables/entrega_1/assets/mockup_v1.png)) y el formulario de [guion_validacion.md](guion_validacion.md). El participante no respondió el formulario y entregó **feedback libre** con 14 observaciones, que se agrupan en cinco hallazgos (H1 a H5) en [validacion_stakeholder.md](validacion_stakeholder.md). Tres de ellos se aplicaron en el **mockup v2** ([`assets/mockup.png`](../../entregables/entrega_1/assets/mockup.png)): una franja "Cómo leer esta pantalla" con 8 definiciones de una línea, incluida SVM (H1), P/E y P/B en columnas separadas con las notas de la fundamental movidas aparte y un panel de riesgo con más espacio (H2), y una columna "% vs. precio actual" en cada nivel (H3). El veredicto que pedía el inversor (H4) no se incorpora porque choca con RN1 y con la regla de no recomendar; el mockup navegable y la línea base de los KPI 1, 2 y 5 (H5) quedan como acciones próximas en el [punto 7](07_conclusiones.md) §7.4.

## Referencias

- Dietvorst, B. J., Simmons, J. P., y Massey, C. (2015). Algorithm aversion: people erroneously avoid algorithms after seeing them err. *Journal of Experimental Psychology: General*, 144(1), 114-126. https://doi.org/10.1037/xge0000033
- Dietvorst, B. J., Simmons, J. P., y Massey, C. (2018). Overcoming algorithm aversion: people will use imperfect algorithms if they can (even slightly) modify them. *Management Science*, 64(3), 1155-1170. https://doi.org/10.1287/mnsc.2016.2643
- Parasuraman, R., y Manzey, D. (2010). Complacency and bias in human use of automation: an attentional integration. *Human Factors*, 52(3), 381-410. https://doi.org/10.1177/0018720810376055
