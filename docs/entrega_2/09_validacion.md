# Ítem 9 · Estrategia de validación y selección de modelo

Detalle y código: [notebook 06](../../notebooks/06_validacion.ipynb). Cifras de `data/resultados/nb06.json` (fuente entre paréntesis).

## Estrategia

- **Partición cronológica, nunca aleatoria.** La etiqueta de t y la de t+1 comparten 59 de 60 sesiones futuras. Un reparto al azar pondría casi copias de cada fila de validación en el entrenamiento y llevaría el futuro al entrenamiento (nb06 [7]).
- **Selección** (fijada antes de abrir la prueba, nb06 [7]): métrica BSS (Brier skill score) promediada en los 4 años de validación; 25 combinaciones de hiperparámetros (3 familias: árbol, SVM y regresión logística; la logística se agregó el 2026-11-27, ver 04 §4.4) fijadas de antemano; si dos quedan a menos de 0,005 de BSS, gana la más simple (árbol, luego SVM lineal, luego SVM RBF, luego regresión logística); el ganador se reentrena con 2009–2018 (filas útiles desde 2010) y se mide una sola vez en la prueba. El resultado está en el [notebook 07](../../notebooks/07_modelos.ipynb).
- **Brecha:** se descartan las 60 sesiones antes de cada frontera, porque la etiqueta mira 60 sesiones adelante.

## Partición

| Conjunto | Fechas | Sesiones | Filas | Fuente |
|---|---|---|---|---|
| Entrenamiento | 2010-01-04 a 2014-10-06 | 1 198 | 100 632 | `particion` |
| Brecha | 2014-10-07 a 2014-12-31 | 60 | 5 040 descartadas | `brecha` |
| Validación | 2015-01-02 a 2018-10-03 | 946 | 79 464 | `particion` |
| Brecha | 2018-10-04 a 2018-12-31 | 60 | 5 040 descartadas | `brecha` |
| Prueba | 2019-01-02 a 2026-07-22 | 1 898 | 159 432 | `particion` |

Fuga de etiquetas: 0 filas (`fuga_etiquetas`). Sin brecha serían 5 040 por frontera (`control_sin_brecha`). Censuradas (últimas 60 sesiones, hasta 2026-10-15) quedan fuera (`fin_prueba`).

## Reporte de conservación de distribuciones

Cada conjunto se compara con el **total** = unión de entrenamiento, validación y prueba, sin brecha ni censuradas (nb06 [12]). Son 339 528 filas. No es el conjunto original completo, y la prueba pesa cerca de 47 % de ese total (nb06 [12]). Las 354 648 filas incluyen censuradas sin etiqueta, así que no sirven de referencia.

Tres criterios, fijados antes de medir (`criterios_conservacion`; nb06 [12]). Convención del proyecto, no prueba estadística:

| Criterio | Entrenamiento | Validación | Prueba |
|---|---|---|---|
| Tasa de toque: diferencia ≤ 3 pp en cada k (4 valores) | **NO**: 5,49 pp | **NO**: 3,54 pp | CUMPLE: 1,70 pp |
| Mediana de σ252: diferencia relativa ≤ 20 % | CUMPLE: −13,6 % | CUMPLE: −9,0 % | CUMPLE: +15,4 % |
| Peso por decil de σ252: diferencia ≤ 5 pp | **NO**: 10,14 pp | **NO**: 7,90 pp | **NO**: 8,31 pp |

Cifras: diferencia máxima de cada celda (`conservacion`; nb06 [15]). La mediana relativa de validación es −9,05 % en `nb06.json` (−0,090457); nb06 [15] imprime −0,0905. Resultado: **5 de 9 no se conservan** (nb06 [15]).

**Por qué.** Dos causas, ambas de nb06 [27]:

1. La partición es cronológica a propósito. Rebalancear para igualar distribuciones rompería el orden del tiempo.
2. Hay un cambio de régimen de volatilidad. La σ252 mediana es 0,0104 en entrenamiento, 0,0109 en validación y 0,0138 en prueba (`mediana_sigma`). La tasa de toque con k = 1 es 0,140, 0,224 y 0,206 (`balance_por_conjunto`). Los deciles se calculan en el total, así que un bloque de años no puede repartirse como el total.

**Qué implica.** Los conjuntos no son réplicas del total. El modelo se entrena en una época más tranquila que la que enfrentará. Por eso los resultados del notebook 07 se leen año por año y no solo como promedio. No se cambiaron criterios ni partición después de medir.

Dos avisos de lectura (nb06 [15], [27]): el criterio de tasa es absoluto, y con k = 2 deja pasar un entrenamiento con 0,8 % frente a 3,3 % del total. Además, 10 de las 12 diferencias de tasa tienen un IC95 por bloques que incluye 0 (`ic_incluyen_cero`), así que parte de la diferencia puede ser ruido de muestreo.
