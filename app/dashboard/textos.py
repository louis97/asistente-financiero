"""Textos fijos de la pantalla: glosario de bolsillo, ayudas (tooltips), leyenda legal y avisos.
Las definiciones salen de docs/entrega_1/glosario.md, en una línea y en lenguaje llano."""

DISCLAIMER = "No es asesoría de inversión."
LEYENDA_ASESORIA = ("El contenido de la presente comunicación o mensaje no constituye una recomendación profesional para "
                    "realizar inversiones en los términos del artículo 2.40.1.1.2 del Decreto número 2555 de 2010 o las "
                    "normas que lo modifiquen, sustituyan o complementen")
SUBTITULO_BANNER = "Herramienta de apoyo: muestra probabilidades con la precisión o el rango que se puede calcular, y deja la decisión al usuario."

NOMBRES_NIVEL = ["valoración histórica", "deep value", "value", "negativo", "base", "positivo"]
ALGORITMOS = {"arbol": "árbol de decisión", "svm_lineal": "SVM lineal", "svm_rbf": "SVM con núcleo RBF"}
PERIODO_PRUEBA = "2019 en adelante"

# Definiciones que se reutilizan (una sola redacción)
EN_60D = "en 60 días hábiles antes de subir una volatilidad"
DEF_TECNICA = f"que el precio cierre en o por debajo de la entrada {EN_60D}"
VOL_60D = "1 volatilidad = lo que la acción se mueve típicamente en 60 días hábiles (aprox., medido en logaritmo del precio)"
VOL_52S = "1 volatilidad = lo que la acción se mueve en un año, medido con sus últimas 52 semanas"

# Pregunta que responde cada sección (una línea bajo su título)
PREGUNTAS = {
    "tabla": "**Fundamental:** ¿es razonable este precio para esta empresa? **Técnica** (entradas): ¿compro ya o espero? "
             "**Simulación** (salidas): "
             "¿qué tan probable es vender a ese precio en el próximo año?",
    "grafico": "¿Dónde queda el precio de hoy frente a mis niveles?",
    "riesgo": "¿Cuánto me puede doler mientras espero?",
    "desempeno": "¿Cuánto confiar en la probabilidad técnica?",
    "simulacion": "¿Cuánto confiar en la probabilidad de las salidas?",
    "edicion": "¿Qué cambia si muevo mis niveles?",
    "registro": "¿Qué decidí y por qué?",
}

# Explicación común de las notas de la columna Fundamental (una sola vez; cada nivel solo agrega su dato)
NOTA_FUNDAMENTAL = ("El percentil dice dónde queda el P/E normalizado del nivel frente a la historia de la empresa (bajo = barato). "
                    "Qué se midió: con 20 empresas de consumo defensivo, en cada fecha trimestral de finales de 2012 a 2023 se compararon las 4 de menor "
                    "percentil de P/E normalizado (las más baratas frente a su propia historia) con las 4 de mayor percentil. Tres años después, la utilidad "
                    "promedio de 3 años de las baratas era en promedio cerca de 14 % menor que al inicio y la de las caras cerca de 35 % mayor: la de las "
                    "baratas quedó cerca de 36 % por debajo (rango probable, con 95 % de confianza: 19 % a 50 %). El precio de las baratas quedó entre "
                    "11 % por debajo y 17 % por encima del de las caras, es decir, no se distinguió, aunque no se descarta una diferencia pequeña. "
                    "Es una asociación histórica: no anticipa lo que pasará con esta empresa.")

GLOSARIO_BOLSILLO = {
    "P/E": "precio ÷ utilidad por acción (TTM = últimos 12 meses). Dice cuántos dólares se pagan por cada dólar de utilidad.",
    "P/B": "precio ÷ patrimonio por acción. Dice cuántos dólares se pagan por cada dólar de patrimonio contable.",
    "percentil": "«entre los valores pasados, ¿en qué puesto queda el de hoy?». p6 = más barato que el 94 % de su historia.",
    "mercado y sector": "mercado = S&P 500, medido con el SPY (fondo que lo replica); sector = XLP (fondo de consumo defensivo). "
                        "Fuera de la industria piloto solo se compara con el SPY.",
    "industria piloto": "consumo defensivo (alimentos, bebidas, aseo personal y del hogar, tabaco y comercio minorista y distribución): productos que la gente "
                        "consume en cualquier fase del ciclo económico.",
    "modelo técnico": "un árbol de decisión simple que estima la probabilidad de tocar el nivel a partir de la volatilidad "
                      "reciente y de la distancia del nivel; se eligió entre árbol, SVM y regresión logística.",
    "línea base (lectura técnica)": "frecuencia histórica de toque (2010 a 2018, las 21 empresas juntas) en días de volatilidad parecida (10 grupos) y a la "
                                    "distancia de la tabla más cercana al nivel (0,5; 1; 1,5 o 2 volatilidades). Si el modelo técnico no la supera, no aporta.",
    "lectura técnica": f"probabilidad {DEF_TECNICA} (si espero, ¿qué tan probable es conseguir mi precio antes de que se escape?). Cuenta cierres diarios; "
                       "si compras con una orden límite, el precio puede tocar tu nivel durante el día sin cerrar ahí, así que la probabilidad de que se "
                       "ejecute tu orden es al menos esa. Solo en entradas.",
    "lectura probabilística": "probabilidad de que el precio alcance la salida en el horizonte de 52 semanas, por simulación "
                              "con la historia. Solo en salidas.",
}

TOOLTIPS = {
    "AUC": "Qué tan bien el modelo ordena los casos que sí tocaron el nivel por delante de los que no: 0,5 es azar y 1 es separación perfecta. "
           "Aquí junta niveles a cuatro distancias: casi todo el 0,75 sale de saber que lo lejano se toca menos; dentro de una misma distancia el "
           "árbol da 0,50 y la línea base 0,57.",
    "ΔAUC": "AUC del modelo menos AUC de la línea base: si es positivo, el modelo ordena mejor que la línea base.",
    "Brier": "Error cuadrático medio de las probabilidades frente a lo que pasó: va de 0 a 1 y menos es mejor.",
    "calibración": "Compara lo que el modelo dijo con lo que pasó: si dice 20 % y calibra bien, toca el nivel unas 2 de cada 10 veces.",
    "rango probable": "Intervalo de confianza del 95 % (bootstrap por bloques de fechas): con ese nivel de confianza, la frecuencia con que pasó lo que el "
                      "modelo anticipaba en ese grupo de la prueba (2019 en adelante, 21 empresas) está en este rango. Son días de 21 empresas y se "
                      "solapan; por eso el rango es más ancho de lo que sugiere el número de filas.",
    "línea base": GLOSARIO_BOLSILLO["línea base (lectura técnica)"],
    "percentil": GLOSARIO_BOLSILLO["percentil"],
    "σ (volatilidad)": "Cuánto se mueve el precio en un año: la desviación típica de los retornos diarios del último año, expresada en términos anuales.",
    "P/E": GLOSARIO_BOLSILLO["P/E"],
    "P/B": GLOSARIO_BOLSILLO["P/B"],
    "P/E normalizado": "Precio ÷ utilidad promedio de los últimos 3 años: evita que un solo año excepcional haga ver barata a una acción.",
    "R²": "Fracción de la variación semanal del precio que se asocia con el mercado (S&P 500, SPY) y el sector (XLP, consumo defensivo); va de 0 a 1. "
          "El XLP incluye a la propia acción, así que parte del aporte del sector es mecánico. Fuera de la industria piloto solo cuenta el SPY.",
    "ΔR²": "Cuánto sube el R² al añadir el sector (XLP) a un modelo que ya tiene el mercado (SPY): la parte adicional del movimiento semanal que se "
           "asocia con el sector después de tener en cuenta el mercado.",
    "simulación": "Reconstruye muchos años posibles repitiendo segmentos seguidos del pasado de la acción y cuenta en cuántos el precio llega a la salida. No es un pronóstico.",
    "R² y ΔR²": "R²: fracción de la variación semanal asociada con el mercado (SPY) y el sector (XLP). ΔR²: lo que añade el sector al mercado.",
    "modelo técnico": GLOSARIO_BOLSILLO["modelo técnico"],
    "lectura técnica": GLOSARIO_BOLSILLO["lectura técnica"],
    "lectura probabilística": GLOSARIO_BOLSILLO["lectura probabilística"],
    "rango observado desde 2019": "Intervalo de confianza del 95 % de la frecuencia con que se tocó un nivel entre 2019 y 2026, en las 21 empresas y en todos los "
                                  "casos en que el modelo dio esta misma probabilidad (a veces con niveles a distancias distintas). Es la frecuencia de ese "
                                  "grupo, no la de esta acción ni la de este nivel exacto; no es el rango de movimiento del precio.",
    "precisión del cálculo": "Rango del 95 % del azar de la simulación: cuánto cambiaría la cifra al repetirla con otros años armados al azar. No dice lo "
                             "que puede fallar frente a la realidad: eso lo dice la prueba del plegable.",
    "simulación: dijo (prueba)": "Probabilidad promedio que dio la simulación, desde cada fecha de partida de la prueba, de llegar a la salida en 52 semanas.",
    "simulación: pasó (prueba)": "Fracción de esos casos en que el cierre de alguna de las 52 semanas siguientes llegó de verdad a la salida.",
    "percentil: historia e industria": "«Historia»: el puesto del P/E del nivel entre los P/E semanales pasados de la empresa; el propio nivel cuenta como uno "
                                       "más. «Industria»: el puesto entre el P/E más reciente de las otras empresas de la industria piloto con utilidad positiva "
                                       "y dato reciente (menos de 14 días de atraso); las que no tienen P/E calculable no entran. Es una posición, no un "
                                       "pronóstico, y un P/E bajo no siempre es barato: depende del crecimiento de cada empresa.",
    "horizonte 52 semanas": "La simulación mira un año (52 semanas) hacia adelante; este plazo es fijo y no se edita.",
    "% vs. precio actual": "Distancia del nivel frente al último precio: negativa si el nivel queda por debajo.",
    "semana mala": "Percentil 5 del retorno semanal de toda la historia: 1 de cada 20 semanas cayó al menos esto.",
    "caída máxima": "La mayor caída semanal desde un máximo hasta el punto más bajo que sigue, contando los dividendos como reinvertidos.",
    "caídas semanales fuertes": "Fracción de semanas con una caída mayor que 2 veces la volatilidad de las 52 semanas anteriores. «Esperada»: la que daría "
                                "una curva normal con semanas independientes. Una diferencia pequeña entre las dos no basta para decir que las caídas fuertes "
                                "sean más frecuentes de lo normal; con las 21 empresas juntas no se pudo distinguir de la normal.",
    "nivel": "Precio que fijaste: tres de entrada (por debajo del precio actual) y tres de salida (por encima).",
    "nivel: valoración histórica": "Valoración histórica (entrada): el precio al que, según tú, hay que empezar a comprar con decisión porque la empresa estaría muy barata; la entrada más lejana (la más baja).",
    "nivel: deep value": "Deep value (entrada): un precio por debajo de value, en el que la empresa te resulta más atractiva; la entrada intermedia.",
    "nivel: value": "Value (entrada): el precio al que, según tú, la empresa empieza a sonar atractiva para comprar; la entrada más cercana al precio actual.",
    "nivel: negativo": "Negativo (salida): el precio objetivo en un escenario negativo; la salida más cercana por encima del precio actual.",
    "nivel: base": "Base (salida): el precio objetivo en el escenario que consideras más probable.",
    "nivel: positivo": "Positivo (salida): el precio objetivo en un escenario positivo; la salida más lejana por encima del precio actual.",
    "fuera del rango entrenado": f"{VOL_60D}. El modelo se entrenó con niveles de entre 0,5 y 2. Fuera de ese rango lo evalúa en el borde más cercano, "
                                 "por eso su probabilidad se marca «como máximo» (nivel más lejos) o «al menos» (más cerca).",
}

# Líneas «Cómo leer» bajo la tabla (se arman con los datos de la respuesta)
COMO_LEER_TECNICA = ("**Cómo leer la columna técnica:** para «{nombre}» el modelo da {p} de que el precio cierre en o por debajo de {precio} "
                     f"{EN_60D}{{vol}}. La línea base, la frecuencia de 2010 a 2018 con niveles a la distancia de la tabla más cercana a este nivel y "
                     "volatilidad parecida, da {base}.{escalera} El rango {rango} es el intervalo de confianza del 95 % de la frecuencia con que se tocó "
                     "el nivel entre 2019 y 2026 en las 21 empresas, cuando el modelo dio esta misma probabilidad; el grupo mezcla distancias parecidas.")
ESCALERA_ARBOL = (" El modelo da el mismo valor a todos los niveles entre 1,25 y 2 volatilidades y cambia de golpe en 0,75 y 1,25; la frecuencia real baja "
                  "de forma gradual (en la prueba, 21 % a 1 volatilidad, 9 % a 1,5 y 5 % a 2). Cerca de un corte, toma la cifra como un orden de magnitud.")
COMO_LEER_SIMULACION = ("**Cómo leer la columna de simulación:** si el futuro repitiera segmentos del pasado de {ticker}, en {p} de los años armados "
                        "al azar el cierre de alguna semana del próximo año llega a {precio}. La precisión del cálculo ({rango}) dice cuánto cambiaría "
                        "al repetirla, no lo que puede fallar{prueba}.")
