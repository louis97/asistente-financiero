# Bitácora de retroalimentación del stakeholder (punto 12)

Stakeholder: el colega inversor. Segundo usuario: el autor. Numeración anónima por sesión: en las sesiones 1 y 2 el participante 1 es el colega y el participante 2 el autor; en la sesión 3 es al revés (participante 1 = autor, participante 2 = colega). Organización: el grupo de inversión que forman ambos (ver el reporte §1). Sesgo declarado: el autor es a la vez usuario y diseñador.

## Resumen de las 4 interacciones
| # | Fecha | Modalidad | Estado | Evidencia |
|---|---|---|---|---|
| 1 | 2026-10-17 (entrevista y formulario de diagnóstico) | entrevista y formulario | hecha | `docs/entrega_1/evidencia_diagnostico.md` |
| 2 | 2026-10-18 | asíncrona, pantalla de ejemplo (primera versión) | hecha | `docs/entrega_1/validacion_stakeholder.md` |
| 3 | 2026-11-26 (sesión 2) | asíncrona y virtual | hecha | `docs/entrega_2/12_sesiones/respuestas_sesion2.md` |
| 4 | 2026-11-29 (sesión 3) | uso de la herramienta publicada, con reloj; hoja respondida por escrito | hecha | `docs/entrega_2/12_sesiones/respuestas_sesion3.md` |

## Interacción 1 (entrevista y formulario de diagnóstico)
- **Fecha y modalidad:** 2026-10-17. Entrevista y formulario.
- **Temas tratados** (problemática / producto / enfoque / resultados): problemática: sí (problema actual de análisis, ver arriba). Producto: no consta. Enfoque: no consta. Resultados: no consta.
- **Participantes:** participante 1 / participante 2 (anónimos).
- **Qué se mostró o preguntó:** el problema actual de análisis de acciones: tiempo, ventanas abiertas, demora tras un reporte y registro de decisiones.
- **Acuerdos** (problema, producto, enfoque, resultados): ver `docs/entrega_1/evidencia_diagnostico.md` y `docs/entrega_1/01_negocio.md` §1.7.
- **Cambios aplicados** (archivo y sección): objetivos y KPI en `docs/entrega_1/01_negocio.md` §1.6 y §1.7.
- **Cambios aplazados o rechazados y su razón:** la línea base definitiva se midió después, en la sesión 2 (interacción 3).

## Interacción 2 (2026-10-18, asíncrona)
- **Fecha y modalidad:** 2026-10-18, por mensajería; pantalla de ejemplo (primera versión) y formulario.
- **Temas tratados** (problemática / producto / enfoque / resultados): problemática: no consta. Producto: sí (pantalla de ejemplo). Enfoque: no consta. Resultados: no consta.
- **Participantes:** participante 1 (anónimo).
- **Qué se mostró o preguntó:** la pantalla de ejemplo y el formulario de validación. El formulario no se respondió; el participante dio 14 observaciones libres.
- **Acuerdos** (problema, producto, enfoque, resultados): cinco hallazgos (conceptos sin explicar, pantalla sobrecargada, niveles pensados en %, expectativa de un veredicto, formulario atado al contexto); detalle en `docs/entrega_1/validacion_stakeholder.md`.
- **Cambios aplicados** (archivo y sección): pantalla de ejemplo corregida (definiciones, columnas separadas, columna en %); no se adopta el veredicto.
- **Cambios aplazados o rechazados y su razón:** edición de niveles en % (aplazada); prototipo navegable (llega con el dashboard).

## Interacción 3 (sesión 2)
- **Fecha y modalidad:** 2026-11-26, asíncrona y virtual: cada participante respondió por escrito la hoja de la sesión 2 (`docs/entrega_2/12_sesiones/hoja_sesion2.md`), sin audio ni llamada. Las respuestas anónimas están en `docs/entrega_2/12_sesiones/respuestas_sesion2.md`.
- **Temas tratados** (problemática / producto / enfoque / resultados): problemática: sí (A1 a A3, B1 a B5). Producto: sí (ítems 6.1 a 6.7 sobre la pantalla de ejemplo, D1). Enfoque: no consta. Resultados: sí (C1 a C3, valor de esperar en un nivel de compra).
- **Participantes:** participante 1 / participante 2 (anónimos).
- **Qué se mostró o preguntó:** 12 preguntas de selección: qué quiere lograr (A1 a A3), cómo analiza hoy (B1 a B5, con los ítems 6.1 a 6.7 sobre la pantalla de ejemplo), cuánto vale esperar en un nivel de compra (C1 a C3) y si encontró los datos de la pantalla (D1).
- **Acuerdos** (problema, producto, enfoque, resultados):
  - **Objetivo general:** A1 a, elegido por los dos (una sola pantalla con el análisis de la acción, para gastar menos tiempo y cambiar menos de pantalla).
  - **Objetivos específicos:** los que marcaron los dos: A2 b (abrir menos páginas o ventanas), A2 e (dejar anotada cada decisión) y A2 f (entender y confiar en lo que muestra la pantalla). A2 c (niveles por múltiplo que se actualizan solos, participante 1) y A2 d (probabilidad con rango y referencia simple, participante 2) tuvieron un voto cada una y se reportan como opciones, no como objetivos.
  - **Mejor forma de medir (A3):** sin acuerdo; el participante 1 eligió los días entre un reporte y los niveles actualizados (KPI 3) y el participante 2 los minutos por acción (KPI 1). Los cinco KPI se conservan.
  - **Línea base de los KPI:** tabla "Mediciones de los KPI". Donde los rangos de los dos no se solapan se reportan ambos, sin promediar.
  - **Razón beneficio/costo:** `docs/entrega_2/12_sesiones/razon_beneficio_costo.json` = mínimo 0,78, central 1,26, máximo 1,97 (la nota del JSON detalla el cálculo; `notebooks/07_modelos.ipynb`, cálculo de valor, lo marca sobre la sensibilidad de 0,5 a 3). Beneficio B = C1; costo C = C2 + C3, con el punto medio de cada categoría (el costo mínimo de cada participante tiene piso de 0,1 %) y el promedio de los dos participantes. Dos decisiones del autor, declaradas: (1) C1 se entendió como cuánto más bajo queda el nivel de compra frente al precio actual; el participante 1 tachó 0–3 % pero agregó la opción "No entiendo", así que su C1 se trató como sin respuesta y B sale solo del participante 2 (12–20 %); (2) el participante 2 respondió C2 con texto libre (espera a que el precio toque el nivel y no persigue el precio), y se tomó C2 = 0 %. Ningún valor se recortó a la rejilla 0,5–3.
- **Cambios aplicados** (archivo y sección): `docs/entrega_1/01_negocio.md` §1.6 y §1.7 (objetivos y línea base confirmados); `notebooks/07_modelos.ipynb` (la sensibilidad del cálculo de valor marca el rango 0,78 / 1,26 / 1,97 sobre la rejilla de 0,5 a 3); `docs/entrega_1/07_conclusiones.md` §7.3 (estado de la línea base).
- **Cambios aplazados o rechazados y su razón:** A1 b, c, d y A2 a, c, d no se adoptan como objetivos (menos de dos votos; las dos de un voto quedan como opciones). Sin cambio en las metas de los KPI (ver la nota bajo la tabla). Limitaciones: dos personas, una es el autor; las respuestas son declaradas, no medidas; la modalidad asíncrona impidió aclarar C1 en el momento.

## Interacción 4 (sesión 3)
- **Fecha y modalidad:** 2026-11-29. Cada participante usó la herramienta publicada con reloj (2 o 3 acciones de la lista del dashboard) y respondió por escrito la hoja de la sesión 3 (`docs/entrega_2/12_sesiones/hoja_sesion3.md`). Las respuestas anónimas están en `docs/entrega_2/12_sesiones/respuestas_sesion3.md`.
- **Temas tratados** (problemática / producto / enfoque / resultados): problemática: sí (A5, órdenes frente a decisiones anotadas). Producto: sí (uso con reloj, ítems 6.1 a 6.7, B8, B9, C3 y D). Enfoque: no consta. Resultados: sí (C1 y C2, lectura de las probabilidades de entrada y de salida).
- **Participantes:** participante 1 / participante 2 (anónimos). En esta sesión el participante 1 es el autor, que construyó la herramienta, y el participante 2 es el colega, que la usó por primera vez y pidió ayuda una vez.
- **Qué se mostró o preguntó:** el dashboard publicado, sin guion de uso salvo los dos pasos de la hoja (elegir ticker y Calcular; alias, código y Calcular otra vez). La hoja cubre uso con reloj (A), decisión anotada (A4, A5), ítems 6.1 a 6.7, B8 y B9, C1 a C5 y D.
- **Acuerdos** (problema, producto, enfoque, resultados): ninguna decisión conjunta; lo que salió son señales de uso (cifras en «Mediciones de los KPI»).
  - **Uso:** los dos lograron cada acción (el participante 2 con ayuda en KO: no encontró el panel de riesgo, debajo del gráfico). Para anotar la decisión, el participante 2 no sabía que había que pulsar Calcular otra vez tras iniciar sesión.
  - **Probabilidades (C1):** los dos eligieron «informa, pero no cambia lo que haría». El ítem 6.4 (confiar en la probabilidad de entrada para decidir el momento de compra) quedó en 1 (participante 1) y 2 (participante 2); es coherente con que el modelo no supera la línea base (`docs/entrega_2/10_modelos.md`, prueba del ganador, y `13_conclusiones.md` §5). El participante 1 dice que la herramienta le sirve más para no saltarse la revisión del P/E que para el momento de compra (D).
  - **Uso futuro:** B8 «a veces» (participante 2; B9 sin respuesta) y «cada vez que analizo una acción» con B9 5 (participante 1). C5: con reservas (participante 2) y sí (participante 1).
  - **Curva de aprendizaje (participante 2):** al principio no distinguió la línea base del rango; la línea «Cómo leer» le ayudó (D).
- **Cambios aplicados** (archivo y sección): `docs/entrega_2/12_sesiones/respuestas_sesion3.md` (respuestas) y esta bitácora (tabla de KPI, con la medición); `docs/entrega_2/13_conclusiones.md` (resultado de la sesión).
- **Cambios aplazados o rechazados y su razón:** no se implementan en la entrega, quedan como oportunidades: alertas (C3, participante 1); explicación en pantalla más visual y con menos texto, sin perder detalle (C3, participante 2); plazo de salida elegible (C2, participante 2). Razón: se pidieron el último día y cada una cambia el producto, no un texto. Limitaciones: dos personas, una es el autor y además construyó la herramienta; n = 2, señales no estadísticas; el tiempo es de una sola sesión y las acciones no se repartieron entre participantes.

## Definición de la problemática (acuerdo sobre la organización)
El profesor autorizó el trabajo individual el 2026-10-14 (README).

## Referencia previa de la línea base (entrevista de diagnóstico)
KPI 2 (páginas o ventanas por acción): rango previo 2–15 (colega: 10–15; autor: 2 o más); en la sesión 2 ambos respondieron 3–5 (B2). KPI 1: 2–3 horas por ciclo, unidad por activo pendiente (B1). KPI 4: 0 % (en la sesión 2 el participante 1 declaró lo contrario; ver la nota bajo la tabla).

## Mediciones de los KPI
| KPI | Línea base (sesión 2, 2 participantes; numeración de esa sesión: participante 1 = colega, 2 = autor) | Medición con el dashboard (sesión 3) | Meta | Lectura (asociación, no causa) |
|---|---|---|---|---|
| 1. Tiempo por activo (mediana de 2 a 3 acciones por participante) | Participante 1: 150 min por acción (2–3 h para 1 acción). Participante 2: 48 min por acción (más de 3 h, tomado como 4 h, para 4–6 acciones, tomado como 5). No se solapan: se reportan ambos. | Medianas con reloj: colega (participante 2) 4 min (8, 4, 3); autor (participante 1) 1 min (2, 1, 1) | menos de 5 min | Los dos bajo la meta. Asociación, no causa: la línea base es declarada y la sesión 3 medida; el autor conoce la herramienta (piso para un usuario nuevo). |
| 2. Páginas o ventanas por activo (máximo) | 3–5 páginas o ventanas por acción (los dos coinciden, B2) | Máximo: colega (participante 2) 2 (rango 1–2); autor (participante 1) 2 (rango 1–2) | 1 | No cumple la meta de 1, aunque baja de 3–5 a 1–2. Asociación, no causa. |
| 3. Latencia (días; `data/produccion/latencia.csv`) | 3–7 días (los dos coinciden, B3) | Sin medición (`latencia.csv` con 0 filas) | 1 día o menos | Sin lectura hasta que salga un reporte nuevo. |
| 4. Decisiones documentadas (registradas / órdenes puestas) | Participante 1: 10 de 10 (100 %), en hoja de cálculo. Participante 2: 0 de 10 (0 %), en ningún lado. No se solapan: se reportan ambos. | Colega (participante 2): 0 de 2 órdenes de la semana anotadas (A5; las puso antes de la sesión) y anotó con ayuda la decisión de A4. Autor (participante 1): 1 de 1 | 100 % | Se cumple en uno de los dos. El 0 de 2 del colega es anterior al uso de la herramienta: no mide uso posterior. |
| 5. Puntaje medio de los ítems 6.1 a 6.7 (línea base: sobre la pantalla de ejemplo; medición: tras usar el dashboard) y proporción que lo usaría | Rango conjunto por ítem (participante 1 / participante 2): 6.1 3–5, 6.2 4–5, 6.3 3–5, 6.4 3–5, 6.5 3, 6.6 3–4, 6.7 4–5. Puntaje medio: 3,43 (participante 1) y 4,43 (participante 2). | Puntaje medio: colega (participante 2) 3,57 (25/7), autor (participante 1) 4,14 (29/7). Ítems de 4 o más: colega 3 de 7, autor 6 de 7 (6.4: colega 2, autor 1). Lo usaría: 1 de 2 (autor: B8 a, B9 5; colega: B8 c, B9 sin respuesta) | 4 o más en cada ítem | No cumple la meta en ambos. El 6.4 bajo es coherente con que el modelo no supera la línea base (`docs/entrega_2/10_modelos.md`, prueba del ganador, y `13_conclusiones.md` §5). Asociación, no causa; el autor construyó la herramienta. |

Notas de la línea base (sesión 2, con su numeración: participante 1 = colega, 2 = autor):
- KPI 2: el rango previo de la entrevista (2–15) queda reemplazado por el de la sesión 2 (3–5), que viene de la pregunta B2 y de los dos participantes.
- KPI 4: la línea base de la entrega 1 (0 %) venía de "no hay un lugar donde anotar"; la pregunta B4a muestra que el participante 1 sí anota todo (en una hoja de cálculo) y el participante 2 nada. B4a pregunta por el motivo y el KPI 4 pide fecha, nivel, lectura y nota; desde el 2026-11-28 la nota es obligatoria al guardar (ver «Auditoría estadística»), así que ambos piden lo mismo, la meta de 100 % se mantiene y se mide con el registro del dashboard.
- KPI 5: la meta (4 o más en cada ítem) no se cumple en la línea base en los ítems 6.1, 6.3, 6.4 y 6.5 del participante 1 y en 6.5 y 6.6 del participante 2; es lo esperado antes de usar el dashboard, y la sesión 3 repitió los mismos ítems; los ítems 6.2 y 6.5 de la hoja de la sesión 3 se restauraron (2026-11-28) con la redacción de la sesión 2, para que las dos mediciones sean comparables.
- KPI 1: la línea base por acción (48 y 150 min) es de la sesión 2 y reemplaza el supuesto de la entrega 1 de que un ciclo cubre una acción (2 a 3 horas); la meta (menos de 5 minutos) no cambia. Los 48 min son un piso, no un rango: «más de 3 h» no tiene tope y con 3 a 5 h supuestas y 4 a 6 acciones salen de 30 a 75 min por acción. Las cifras de la línea base son respuestas por rangos de dos personas: señales, no estadísticas.

Nota: la parte del KPI 5 "proporción que lo usaría" no tiene línea base (solo se preguntó en la sesión 3). Definición fijada antes de la sesión 3: lo usaría quien marque B8 a) o b), o B9 de 4 o 5.

Nota (KPI 3): se mide con `data/produccion/latencia.csv` (fecha de recálculo de la tarea diaria menos fecha del reporte). Hoy tiene 0 filas; no hay medición hasta que salga un reporte nuevo. L sale automática de la tarea diaria, mientras la línea base es un tiempo declarado: se lee como referencia, no como mejora medida.

Limitaciones: dos personas, una es el autor, los rangos de la línea base son declarados y la sesión 3 se midió con reloj; n = 2, señales no estadísticas.

## Decisión de datos del producto (2026-11-27)
- **Decisión:** la tarea diaria también refresca los precios semanales sin ajuste por dividendos y los splits, para que los múltiplos y los percentiles (historia, industria y P/E normalizado) queden al día. La lista de archivos que refresca está en `docs/entrega_2/11_producto.md`, sección 6.
- **Causa:** desde el 2026-10-26 el dashboard decía "industria sin comparar" para las 21 empresas piloto: esos dos archivos se leían de la instantánea del 2026-10-12 y los pares quedaban con más de 14 días de desfase.
- **Efecto medido:** con datos frescos entran 16 pares al percentil de industria (los otros 4 tienen P/E no calculable) con 2 días de desfase.
- **Crecimiento:** los archivos de datos no se acumulan (cada día se reemplazan con la historia completa, que crece una fila por día o semana y por símbolo; los splits se unen sin duplicar). Lo que crece es el historial de git: cada commit diario guarda una copia nueva de los parquet de precios (cerca de 2 MB por día hábil). Decisión del autor: se mantiene así durante el curso y la tarea diaria se apaga cuando termine la calificación.

## Notas de proceso y desviaciones conocidas de la sesión 3 (2026-11-27)
- **Supresión de datos:** el aviso promete borrar respuestas, decisiones y niveles si el participante lo pide, pero la API no tiene ruta de borrado (solo `/decisiones` GET y POST, `/niveles` GET y PUT). El borrado es **manual en Supabase**, a cargo del autor.
- **Alias y código:** la herramienta pide un alias y un código (entregado por canal privado); el aviso hablaba solo de un apodo. El 2026-11-27 se cambió el aviso (`aviso_autorizacion.md`, líneas 6-7): ahora dice alias y código de acceso, y que la supresión de lo guardado en Supabase se hace a mano. La hoja de la sesión 3 ya lo decía. Si algún participante ya autorizó con el texto anterior, el usuario decide si se le reenvía el aviso.
- **Nota del registro:** era opcional en la primera versión; desde el 2026-11-28 es obligatoria (ver «Auditoría estadística»).
- **Mockup frente a la app:** el mockup decía "modelo SVM" y horizonte "3 años (editable)"; la app usa un árbol y 52 semanas fijas, y no muestra la fecha del último reporte. La app es la fuente de verdad.
- **Referencia simple en salidas:** la columna de simulación muestra solo la precisión del cálculo; la línea base y el rango observado desde 2019 son de las entradas. Lo que puede fallar la simulación lo dice su prueba (línea «Cómo leer» y plegable).

## Cómo leer las probabilidades en la pantalla (2026-11-28)
- **Decisión:** la tabla lleva dos líneas «Cómo leer» (técnica y simulación) armadas con los datos de la respuesta; reemplazan el pie anterior. Los rótulos pasan a «rango observado desde 2019» (antes «rango de la calibración histórica») y «precisión del cálculo» (antes «error de simulación»).
- **Definición técnica:** «que el precio baje hasta la entrada en 60 días hábiles antes de subir una volatilidad» (línea de escape a 1 volatilidad, `K_SUP`); vive en `textos.py` y la reutilizan el glosario y el tooltip de la columna.
- **Tres escalas de volatilidad, cada una definida donde se usa:** 60 días hábiles en la columna técnica, un año con las últimas 52 semanas en la prueba de la simulación y anual en el panel de riesgo.
- **Se quita** la comparación «mejor que una tasa constante» del plegable de la simulación: la tasa es la de 2011–2013, que el propio notebook 08 llama vieja.

## Regla de H0 del modelo frente a la línea base (2026-11-28)
- **Decisión:** en esa comparación H1 es de superioridad (ΔAUC > 0) y se rechaza H0 solo si el límite inferior del IC95 supera 0; quedó aclarado en `04_enfoque_analitico.md` (líneas 15 y 167) sin cambiar la regla de las demás pruebas. El notebook 07 ya la usaba antes de medir la prueba (commit 8b1bd0d, 2026-11-16).
- **Efecto:** con la regla bilateral el resultado sería "se rechaza H0: peor que la línea base"; la decisión de negocio no cambia (no accionable). P4 conserva el IC bilateral y da lo mismo con las dos reglas (los 7 IC cruzan 0).

## Auditoría estadística (2026-11-28)
- **Decisión:** una auditoría de seis frentes (KPI, hipótesis, lectura fundamental, técnica, simulación y riesgo) revisó cada frase y cifra de la pantalla, los notebooks y los documentos; cada hallazgo pasó por un validador. Se corrigió lo confirmado o matizado. Descartado: «busca reducir» de los KPI, que ya era una meta y no un logro.
- **Causa:** frases que decían más que su celda (P3 como «no gana al XLP»; la utilidad de las baratas como «crece 36 % menos» cuando bajó cerca de 14 %; «rachas» sin prueba; el ΔR² como «lo que el mercado solo no explica»; «1.848 fechas» que eran casos), y comparaciones que no eran equivalentes (rangos de la calibración frente a lo que el modelo dijo, «quintil» de la API frente al de nb04).
- **Efecto:**
  - **Pantalla y API:** nota del registro **obligatoria** (la API responde 422 sin ella; así el KPI 4 mide lo mismo que pregunta B4a); aviso de **salida fuera de lo probado** (k fuera de 0,5 a 1,5), como el de las entradas; calibración con el valor que da cada hoja del árbol (`p_media`, derivado en la API y contrastado con `nb07.json`); textos de P2, P3, riesgo, caída máxima (dividendos reinvertidos, recuperación contada desde el fondo) y ΔR² corregidos. Las cifras de la escalera del árbol y del AUC por distancia las arma `/modelo` desde `nb07.json`.
  - **Notebooks:** nb08 con la diferencia dijo − pasó por empresa (la simulación sobreestimó en 17, 17 y 15 de 21 empresas según la distancia, no en WMT, donde dijo 71, 40 y 19 % y pasó 85, 52 y 31 %); lecturas de nb03 §4.6 y nb04 §3.6 alineadas con su salida.
  - **2000 réplicas** en la API (antes 500), igual que la evaluación de nb08: cuesta cerca de 0,5 ms más por petición y el rango de la «precisión del cálculo» se estrecha; las cifras de simulación del dashboard cambiaron un poco.
  - **Documentos:** README y `07_conclusiones.md` (C1 a C3 y tabla 7.2): P3 es «no se encontró evidencia de que el quintil barato rinda más que el caro, medido sobre el XLP»; P2 dice «cada grupo frente a su punto de partida»; P1 dice «no se pudo mostrar». KPI 2 se define y se mide en páginas o ventanas. Glosario: percentil con el valor de `t` incluido, quintil por fecha y caída máxima con dividendos reinvertidos.
- **Pendiente declarado:** la prueba no lineal de los indicadores técnicos que la entrega 1 anunció para la entrega 2 no se hizo; se hizo después (ver «Prueba no lineal de los 7 indicadores»).

## Entrega 1 congelada: inconsistencias conocidas (2026-11-28)
- **Decisión:** `entregables/entrega_1/` (reporte, PDF y presentación) y `scripts/mockup.py` se entregaron el 18 de octubre y no se editan. La versión corregida de sus conclusiones vive en `docs/entrega_1/07_conclusiones.md`.
- **Lo que queda distinto en lo congelado:** `reporte.md:63` y `:116` y la diapositiva 7 dicen que el quintil barato «no gana al XLP» o «le gana al sector» (P3 prueba barato − caro, medido sobre el XLP, y su decisión es «no se rechaza H0»); `reporte.md:116` dice que las caídas fuertes «no son más frecuentes» (P1: no se rechaza H0, no se pudo mostrar). El `mockup.py` conserva los rótulos anteriores del panel de riesgo y de la lectura técnica.
- **Causa:** son frases de resumen más fuertes que su prueba; la cifra y la decisión de cada prueba son las mismas en ambos lugares.

## Prueba no lineal de los 7 indicadores (2026-11-28)
- **Decisión:** probar en nb07 §4, solo en validación y sin cambiar el modelo, si los 7 indicadores de P4 aportan con un árbol y un SVM RBF (base frente a base + 7, y quitar uno), como prometió la entrega 1. Las funciones de los indicadores pasaron a `comunes.py` y nb04 las importa. Además, `04_enfoque_analitico.md` §4.4 explica por qué se elige por BSS y se decide por ΔAUC.
- **Causa:** la promesa de la entrega 1 (`07_conclusiones.md`) no se había cumplido y P4 solo medía aporte lineal.
- **Efecto:** ningún indicador aporta. ΔBSS −0,0099 en el árbol (IC95 −0,0211 a +0,0004) y −0,0027 en el SVM RBF (−0,0090 a +0,0064); al quitar cada uno, ningún límite inferior supera 0 (`sensibilidad_indicadores` en `nb07.json`). Se confirma el descarte; el modelo guardado no cambió.
