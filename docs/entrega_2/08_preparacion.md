# Ítem 8 · Preparación de datos

Detalle y código: [notebook 05](../../notebooks/05_preparacion.ipynb). Cifras de `data/resultados/nb05.json` (fuente entre paréntesis).

## Proceso

Entrada: precios diarios de 21 empresas. Salida: una fila por (fecha, empresa, k) con las variables, la etiqueta `y` y el conjunto. Pasos, en orden:

1. Cargar precios y quedarse con las 21 empresas (SPY y XLP son referencias y no entran).
2. Calcular las variables solo con datos hacia atrás: `abs_r`, σ20, σ252 y σ20/σ252 (nb05 §2).
3. Verificar que no hay look-ahead: se recalcula con precios cortados y coincide (`lookahead_ok = true`); el control negativo con σ252 centrada cambia en 125 fechas (`lookahead_control_negativo_fechas_distintas`).
4. Descartar el calentamiento: sin 252 retornos no hay σ252 (nb05 §4).
5. Construir la etiqueta con N = 60 sesiones y 4 valores de k (0,5; 1; 1,5; 2). Con k = 1 coincide con el notebook 04: n = 47 544 (hasta 2018-12-31), tasa 0,1839 (`consistencia_nb04`).
6. Apartar las filas censuradas (últimas 60 sesiones, sin etiqueta resuelta) (nb05 §5.2).
7. Asignar el conjunto (entrenamiento, validación, prueba, brecha) y estandarizar solo con el entrenamiento (nb05 §6).

## Transformaciones

| Transformación | ¿Se usa? | Por qué | Fuente |
|---|---|---|---|
| Nuevas características | **Sí** | `abs_r`, σ20, σ252 y σ20/σ252 resumen cuánto se mueve el precio | nb05 [32], §2 y §3 |
| Codificación de categóricas | **No aplica** | no hay variables categóricas: el ticker no es variable y `k` entra como número | nb05 [32] |
| Normalización (min-max) | **No se usa** | el máximo del entrenamiento (σ252 0,0334) quedaría por debajo del de la prueba (0,0446), que saldría de [0, 1] | nb05 [32]; máximos de nb06 §5 |
| Estandarización (z-score) | **Sí** | el SVM es sensible a la escala. Media y desviación salen solo del entrenamiento. En nb05 solo se demuestra; el ajuste real está en el pipeline de nb07 | nb05 [26], [28], [32] |
| Imputación de faltantes | **No** | los únicos vacíos son calentamiento y censura; rellenarlos inventaría una volatilidad no observada. `huecos_de_precio = 0` | nb05 [32], §4 |
| Descarte del calentamiento | **Sí** | 252 filas por empresa, 5 292 en total (`n_calentamiento`) | nb05 §4 |
| Censura de la etiqueta | **Sí** | 5 040 filas apartadas, 2026-07-23 a 2026-10-15 (`n_censuradas`) | nb05 §5.2 |
| Submuestra | **Sí, solo en entrenamiento** | una fila de cada 5: 100 632 → 20 160 filas (`submuestra`) | nb05 §6.3 |

Rama fundamental (P/E con EPS TTM y su fecha `filed`): se explica en nb05 §7.

## Evidencia: antes y después

| Etapa | Filas × columnas | Fuente |
|---|---|---|
| Antes: precios de las 21 empresas | 93 954 × 4, 0 vacíos | `dimensiones.antes`; nb05 [4] |
| Panel con variables | 93 954 × 8 (vacíos solo del calentamiento: 5 292 en σ252) | nb05 [8] |
| Tabla del modelo (4 valores de k) | 354 648 × 12 | `dimensiones` |
| Datos preparados (utilizables) | 339 528 × 8, sin vacíos | `dimensiones.filas_utilizables`; nb05 [43] |

Conciliación de filas (`conciliacion_filas`): 339 528 utilizables + 10 080 de brecha + 5 040 censuradas + 21 168 de calentamiento = **375 816**. El calentamiento son 5 292 filas × 4 valores de k. La tabla de 354 648 filas es 375 816 menos esas 21 168.

Filas por conjunto y k (`balance_por_conjunto`): entrenamiento 25 158, validación 19 866, prueba 39 858.

Limitación declarada (nb05 [40]): con k = 1,5 y 2 la tasa de toque queda bajo 10 % en los tres conjuntos, así que hay pocos positivos.

## Diagrama de bloques

![Diagrama de bloques](../../entregables/entrega_2/assets/diagrama_bloques.png)

Archivo: [diagrama_bloques.png](../../entregables/entrega_2/assets/diagrama_bloques.png). Lo genera `scripts/diagramas.py`. Cubre toda la tubería del producto. Las transformaciones de esta página se leen en la tabla de arriba. El diagrama muestra la normalización min-max como «no se usa (z-score)» (bloque 6, Estandarización), la codificación de categóricas como «no aplica (sin categóricas)» y, en la nota al pie, la imputación como «No aplica la imputación (se descartan filas)». Su nota al pie dice: selección con entrenamiento 2010–2014 y validación 2015–2018; el modelo final se reentrena con 2010–2018 y se mide en 2019+. El año 2009 solo calienta σ252, así que el modelo final usa filas desde 2010 (nb06 [4], [7]).
