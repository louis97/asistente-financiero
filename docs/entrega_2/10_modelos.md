# Ítem 10 · Construcción y evaluación del modelo

Detalle y código: [notebook 07](../../notebooks/07_modelos.ipynb). Cifras de `data/resultados/nb07.json` (clave entre paréntesis). Regla de selección fijada antes de entrenar: [04_enfoque_analitico.md](../entrega_1/04_enfoque_analitico.md) §4.4 (regla de selección).

## Qué se entrenó

Tres familias de algoritmos, cuatro candidatos, **25 combinaciones** de hiperparámetros (`grillas`):

| Familia | Candidato | Malla | Combinaciones |
|---|---|---|---|
| Árbol de decisión | árbol | profundidad {2, 3, 4, 5} × hoja mínima {500, 2 000} | 8 |
| SVM | SVM lineal | C {0,01; 0,1; 1; 10} | 4 |
| SVM | SVM RBF | C {0,1; 1; 10} × γ {0,01; 0,1; 1} | 9 |
| Regresión logística | logística | C {0,01; 0,1; 1; 10} | 4 |

Variables (4): `abs_r`, σ20/σ252, σ252 y `k` (ver [ítem 8](08_preparacion.md)). Entrenamiento: 2010 a 2014 (2009 solo calienta σ252) con una de cada cinco filas (20 160 de 100 632; `filas`). Referencias: tasa de toque constante y tasa por decil de σ252 y k (`referencias_entrenamiento`, `linea_base`).
Un solo árbol sirve a las 21 empresas porque k ya está medida en volatilidades de cada una; supone que la relación es la misma en todas, y no siempre lo es: en la prueba, WMT es la acción donde el árbol más pierde frente a la línea base (BSS −0,0222) y solo en 8 de 21 acciones lo supera (`errores.por_ticker`). La entrega 1 usó solo k = 1; aquí k toma 0,5, 1, 1,5 y 2 porque el nivel del usuario llega como k: a 0,5 el toque es frecuente (38,6 % en el entrenamiento) y a 2 casi nulo (0,8 %), por eso ahí termina el rango (`referencias_entrenamiento`). La línea de escape a 1 volatilidad arriba es una convención heredada de la entrega 1, no optimizada.

**Honestidad sobre las 25.** El SVM lineal y el RBF son la misma familia con otro núcleo; por eso se agregó la logística para llegar a tres familias. **Se agregó después de ver los resultados de las otras 21.** Su malla y su lugar en el orden de simplicidad (el último, el que menos la favorece) se fijaron antes de correrla y consta en el notebook (celda 2) y en [04_enfoque_analitico.md](../entrega_1/04_enfoque_analitico.md) §4.4. El ganador no cambió.

## Métricas (las del enfoque analítico)

- **AUC:** qué tan bien ordena los casos que tocan el nivel por encima de los que no.
- **Brier:** error cuadrático de la probabilidad. **BSS** = 1 − Brier(modelo) ÷ Brier(tasa constante). 0 es igual a la referencia constante. Por qué se elige por BSS y se decide por ΔAUC: [enfoque analítico §4.4](../entrega_1/04_enfoque_analitico.md).
- **Calibración (ECE, en puntos porcentuales):** si "30 %" toca cerca de 30 de cada 100 veces.
- **ΔAUC frente a la línea base por decil de σ252 y k:** diferencia de AUC, positiva si el modelo ordena mejor; la decisión de negocio (umbral 0,03), una sola vez, en la prueba.

## Regla de selección

Gana el mayor BSS medio en los 4 años de validación (2015 a 2018). Se llaman **empatadas** las combinaciones a menos de **0,005** del mejor. Entre ellas gana la más simple, en este orden: árbol, SVM lineal, SVM RBF, logística (`seleccion.empate_bss` = 0,005). Si dos igualan en simplicidad, desempata el AUC; no hizo falta (`desempate_usado` = false).

## Evaluación cuantitativa en validación (2015 a 2018)

| Algoritmo (combinación elegida: la más simple entre las empatadas) | BSS medio de esa combinación | AUC de esa combinación | Mejor BSS del algoritmo | Combinaciones empatadas | Fuente |
|---|---|---|---|---|---|
| Árbol (prof. 2, hoja 2 000) | 0,1674 | 0,7715 | 0,1699 | 5 de 8 | `seleccion.ganador_por_algoritmo`; empatadas: `seleccion.empatadas.global` |
| SVM lineal (C = 0,01) | 0,1670 | 0,7860 | 0,1670 | 4 de 4 | ídem |
| SVM RBF (C = 0,1; γ = 0,01) | 0,1668 | 0,7770 | 0,1668 | 1 de 9 | ídem |
| Logística (C = 0,01) | 0,1694 | 0,7939 | 0,1717 | 4 de 4 | ídem |
| Línea base decil × k | 0,1665 | 0,7833 | | | `linea_base.validacion` |

- El mejor BSS global es 0,1717 (logística, C = 10). El árbol ganador está a 0,0043: dentro del empate (menos de 0,005). Gana por ser el más simple, no por ser el mejor. Hay 14 de 25 combinaciones empatadas frente a ese mejor global (`seleccion.empatadas.global`; es el conteo de la tabla).
- Las mallas son en parte redundantes: C no cambia el BSS del SVM lineal a 4 decimales (0,1670 en las 4), y el árbol da 5 valores distintos de BSS (a 4 decimales) en 8 combinaciones.
- En validación los cuatro ganadores por algoritmo quedan a 0,0026 de BSS entre sí, y el árbol supera a la línea base por menos de 0,001 (0,1674 frente a 0,1665): la validación no distingue algoritmos.

## Evaluación cuantitativa en prueba (2019 a 2026-07-22)

El ganador se reentrena con 2010 a 2018 y se mide una sola vez. Los tres primeros algoritmos tienen la prueba completa; de la logística solo se reporta el ΔAUC (informativo; `decision_modelo.otros_algoritmos_informativo`).

| Modelo | AUC | BSS | ΔAUC frente a la línea base [IC95] | Fuente |
|---|---|---|---|---|
| Árbol (ganador) | 0,7529 | 0,1489 | **−0,0183** [−0,0261; −0,0120] | `prueba`, `decision_modelo` |
| SVM lineal | 0,7783 | 0,1564 | +0,0071 [−0,0021; +0,0155] | ídem |
| SVM RBF | 0,7681 | 0,1586 | −0,0030 [−0,0102; +0,0036] | ídem |
| Logística | no calculado | no calculado | +0,0107 [+0,0012; +0,0202] | `otros_algoritmos_informativo` |
| Línea base decil × k | 0,7712 | 0,1504 | 0 | `prueba.linea_base` |
| Tasa constante | 0,5000 | 0 | | `prueba.tasa_constante` |

- **El árbol no supera la línea base por decil.** ΔAUC −0,0183: el IC queda entero por debajo de 0, es decir, peor; no se rechaza H0 y la decisión de negocio es "no accionable" (detalle en "Prueba del ganador"; `decision_modelo`). BSS frente a la línea base: −0,0018 [−0,0088; +0,0032]. Sí supera a la tasa constante (ΔAUC +0,2529; `contra_tasa_constante`), que es poco exigente.
- Ningún otro candidato llega al umbral de 0,03. El IC de la logística excluye 0 por poco, queda lejos de 0,03, y no se ajustó por comparaciones múltiples.
- **Casi todo lo explica saber `k`.** El AUC dentro de cada k del árbol es 0,5026 (k = 0,5) y 0,50 en los otros tres; media 0,5006. El SVM lineal tiene 0,5944, el RBF 0,5113 y la línea base 0,5684 (`auc_dentro_de_k`). El AUC de 0,75 del árbol viene de ordenar los k (cuanto más lejos el nivel, menos toca).
- Calibración (ECE medio): árbol 3,85 pp, SVM lineal 3,90, SVM RBF 3,31, línea base 4,90 (`calibracion`).

### Prueba del ganador (plantilla del profesor)

- **Paso 0, umbral práctico:** ΔAUC ≥ 0,03, fijado antes de la entrega 2 (`decision_modelo.umbral`).
- **H0:** ΔAUC = 0 (AUC del árbol menos AUC de la línea base). **H1:** ΔAUC > 0, de superioridad. **α = 0,05.** Se rechaza H0 solo si el límite inferior del IC95 supera 0 (regla en [04_enfoque_analitico.md](../entrega_1/04_enfoque_analitico.md), plantilla de inferencia en la línea 15 y §4.4).
- **Estimación:** ΔAUC −0,0183, IC95 por bootstrap de bloques de 60 fechas [−0,0261; −0,0120], igual de negativo con bloques de 20 y 120 (`decision_modelo.sensibilidad_bloque`). La decisión sale del bootstrap, no del p-value clásico, porque las filas dependen unas de otras.
- **Supuestos** (matriz completa en el [notebook 07, §6](../../notebooks/07_modelos.ipynb)): filas vecinas casi copias (autocorrelación mediana 0,883 a 1 sesión y −0,037 a 60), por eso el bloque de 60 fechas; los 4 `k` de una fecha y acción se parecen (correlación media 0,486), por eso cada bloque los lleva juntos; 1 898 fechas de prueba forman 32 bloques (`supuestos`).
- **Por año:** el ΔAUC es negativo en 7 de 8 años (solo 2019, +0,0018, es positivo); su IC95 excluye 0 en 2022, 2023, 2025 y 2026, y el peor año es 2020 (−0,0523) (`decision_modelo.por_anio`).
- **Decisiones:** H1 es que el árbol ordena mejor y el IC queda entero por debajo de 0 (peor), así que no se rechaza H0; de negocio, no accionable (límite inferior −0,0261 frente a 0,03).

## Evaluación cualitativa

- El árbol se explica solo con `k` (importancia 0,978) y σ252 (0,022). `abs_r` y σ20/σ252 valen 0 (`cualitativo.importancia_arbol`).
- El retorno con signo no ayuda: ΔBSS 0,0000 en el árbol y −0,000002 en el SVM lineal (`sensibilidad_signo`). No se registra como mejora.
- Los 7 indicadores técnicos de la entrega 1 no aportan con modelos no lineales (validación, IC por bloques): sumarlos baja el BSS medio del árbol de 0,1674 a 0,1575 (ΔBSS −0,0099, IC95 −0,0211 a +0,0004) y el del SVM RBF de 0,1668 a 0,1640 (−0,0027, −0,0090 a +0,0064); ninguno de los 7 tiene límite inferior sobre 0 al quitarlo (`sensibilidad_indicadores`). Se confirma el descarte.
- Por año, el BSS del árbol frente a la línea base es negativo en 2020 (−0,0209), 2021 (−0,0159) y 2023 (−0,0052) (`errores.por_anio`). Por acción, pierde más en WMT (−0,0222), PEP (−0,0186) y SYY (−0,0108) y mejora en 8 de 21 (`errores.por_ticker`).
- El SVM lineal pesa casi solo `k` (coeficiente −1,118; los demás, del orden de 10⁻⁵; `cualitativo.coef_lineal`). No se calcula el ICE del RBF porque no es el ganador global (notebook 07, §9).

## Oportunidades de mejora

1. Más variables: el modelo solo usa magnitud y `k`; los 7 indicadores técnicos no aportan (ver arriba); faltan variables de contexto de mercado.
2. `k` continuo en lugar de 4 valores.
3. Entrenar con todas las filas (hoy una de cada cinco) y una sensibilidad sin solapamiento.
4. Selección con más de 4 años de validación: 14 de 25 combinaciones quedan empatadas.
5. Reentrenar y reevaluar por año: el modelo envejece con el cambio de régimen de volatilidad.

Fuente: notebook 07, §9 (e) y (f).
