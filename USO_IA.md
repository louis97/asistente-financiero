# Declaración de uso de IA

Los commits no llevan atribución; el uso de IA se declara aquí.

## Herramientas

| Herramienta | Uso |
|---|---|
| Asistente de IA conversacional (Google Gemini) | Ideación inicial del producto con un prompt de "consultor en rediseño de procesos": diagnóstico del proceso actual, cuantificación, rediseño y priorización. También se usó para redactar el mensaje al participante y el formulario de 12 preguntas. La transcripción no se incluye en el repositorio (menciona a terceros); el resumen de respuestas vive en [`docs/entrega_1/evidencia_diagnostico.md`](docs/entrega_1/evidencia_diagnostico.md). |
| Claude Code (Anthropic) con el plugin `superpowers` | Orquestación del flujo brainstorming → spec → plan → implementación → revisión por tarea → revisión paralela por fase. El **orquestador principal** corrió en un modelo superior (Claude Opus 5.5); los **subagentes** (implementadores, revisores y exploradores) corrieron fijos en **Claude Opus 4.8** (en algunas ventanas la API lo atiende como 4.7, aceptado por el autor el 2026-10-16). Se usó en la implementación de los 4 notebooks, en la escritura inicial de los documentos de `docs/entrega_1/` y en la generación del mockup y los entregables. |
| Claude Code (Anthropic), entrega 2 | Mismo flujo (brainstorming → spec → plan → implementación → revisión) aplicado a los notebooks 05 a 08, la API, el dashboard, el despliegue, la bitácora y la documentación de la entrega 2. Además, rondas de **revisión de solo lectura** con varios agentes en paralelo contra el enunciado y contra el estado real del repositorio (validadores y contra-validadores); sus informes son internos y no se versionan. El modelo exacto de cada ventana de la entrega 2 no se registró. |
| Tipo Slides de claude.ai | Diseño de las diapositivas (`presentacion.pptx`) a partir del contenido del reporte: estructura, maquetación y notas del orador con el diálogo. El autor revisó y editó cada diapositiva y cada nota del orador antes de exportar el `.pptx`. |

## En qué partes se usó

| Parte | Tipo de apoyo | Control humano |
|---|---|---|
| Definición del problema y del producto (puntos 1 y 2) | Ideación y estructuración con el asistente conversacional y con Claude Code | Las decisiones las tomó el autor: usuario objetivo, alcance, seis niveles de entrada y salida, industria piloto. |
| Revisión de literatura (puntos 1 y 3) | Búsqueda y resumen de artículos académicos y normas | Cada cita se verifica con su DOI o URL oficial antes de usarse. |
| Hipótesis y enfoque analítico (punto 4) | Propuesta y discusión de P1–P6 con la plantilla de inferencia descrita en `docs/entrega_1/04_enfoque_analitico.md` | El autor fijó los umbrales antes de ejecutar, con cada decisión declarada ("se rechaza H0" / "no se rechaza H0") y revisada antes de pasar a la siguiente tarea. |
| Implementación (puntos 5 y 6) | Código **inline en los notebooks** (recolección, calidad, EDA univariado y multivariado), con comentarios y lecturas con cifras. Lo que usan dos o más notebooks vive en `notebooks/comunes.py`. No hay pruebas automáticas. | El autor fijó las reglas (sin look-ahead, fecha `filed` de los reportes, ventana expansiva, universo del piloto) y revisó los resultados con cuatro revisiones paralelas al cierre de cada fase. Los notebooks se ejecutan de punta a punta con `bash run_all.sh`. |
| Interpretación de resultados (puntos 6 y 7) | Borradores de las lecturas con cifras, síntesis y conclusiones a partir de las salidas de los notebooks y de `data/resultados/*.json` | Las cifras salen de celdas ejecutadas; cada conclusión cita el notebook y la sección. El autor decide qué se afirma y mantiene la salvedad de que los resultados son asociativos. |
| Documentación (README, markdowns del punto 1 al 7, reporte, diapositivas, guion del video) | Redacción y estructuración a partir de las salidas del análisis. Las diapositivas (`presentacion.pptx`) se diseñaron con el **tipo Slides de claude.ai** a partir del contenido del reporte, con las notas del orador incluidas en el `.pptx`. | El autor revisa y valida el contenido; los datos de la validación con el stakeholder no se inventan (el registro recoge solo lo que el participante dijo en la sesión asíncrona del 2026-10-18). El feedback del participante sobre la legibilidad de los textos generados con IA motivó revisar y acortar las partes narrativas. El autor revisó y editó el diálogo de las notas del orador de cada diapositiva. |

### Entrega 2 (puntos 8 a 14)

| Parte | Tipo de apoyo | Control humano |
|---|---|---|
| Preparación de datos (nb05, punto 8) | Código del notebook, diagrama de bloques (`scripts/diagramas.py`) y lecturas con cifras. | El autor fijó las reglas: sin look-ahead (con control negativo), submuestra, etiqueta consistente con nb04. Las cifras salen de celdas ejecutadas y de `data/resultados/nb05.json`. |
| Validación (nb06, punto 9) | Código y lectura de la partición cronológica (entrenamiento, validación y prueba, con brecha de 60 sesiones) y de la conservación de las distribuciones. | El autor decidió el diseño cronológico y los criterios de conservación **antes** de ver los resultados; no se cambiaron después. |
| Modelos (nb07, punto 10) | Código de las rejillas (árbol, SVM lineal, SVM RBF y regresión logística: 3 familias, 25 combinaciones), de la línea base por decil, de la calibración y del análisis de valor. | El autor fijó la métrica (BSS), la regla de selección y la regla de decisión antes de ejecutar. La **regresión logística se agregó a nb07 el 2026-11-27, después de ver los resultados de las otras 21 combinaciones**, para cubrir tres familias de algoritmos; su malla y su lugar en el orden de simplicidad (al final) se escribieron antes de correrla, y el ganador no cambió. El resultado, que el árbol no supera la línea base, se reporta tal cual (`nb07.json`, `decision_modelo`). |
| Simulación de salidas (nb08) | Código de la simulación por remuestreo de bloques y de su evaluación. | Los controles (look-ahead, determinismo, tiempo de llamada) quedan en `nb08.json`. |
| Producto (punto 11): API, dashboard, despliegue | Código de `app/` (FastAPI, Streamlit), textos del dashboard, `render.yaml`, tarea diaria de GitHub Actions y la guía de despliegue (`docs/entrega_2/11_producto.md`). | El autor creó las cuentas (Supabase, Render, Streamlit, GitHub), cargó los secretos en los paneles y comprobó el producto en línea. Ningún secreto está en el repositorio. |
| Bitácora (punto 12) | Estructura de las hojas de sesión y del documento. | Las respuestas del stakeholder son las que dio; la IA no inventa acuerdos ni cifras de las sesiones. El autor es a la vez usuario y diseñador, y así se declara. |
| Documentación de la entrega 2 (README, este archivo, `run_all.sh`, `docs/entrega_2/08_preparacion.md`, `09_validacion.md`, `10_modelos.md` y `13_conclusiones.md`) | Redacción a partir del estado real del repositorio y de los JSON de resultados. En `10_modelos.md` y `13_conclusiones.md` la IA redactó el texto; las cifras se comprobaron con un script contra `nb07.json`, `nb08.json` y la bitácora. | El autor revisa cada cifra contra su fuente. Reporte, diapositivas y video de la entrega 2: la IA redactó el reporte por secciones a partir de los JSON y notebooks, y los borradores de las diapositivas (ver la fila del tipo Slides) y del guion; el autor revisó cada cifra contra su fuente, editó las diapositivas y grabó el video. |

## Prompts más relevantes

1. Asistente conversacional: "quiero que me guíes para diseñar un producto así: asistente de inversiones en el mercado bursátil…" (definición inicial del producto).
2. Claude Code: "quiero usar superpowers para trabajar en estos requisitos..." (inicio del flujo).
3. "añade las lecciones del taller 1 aplicadas en la forma, no en el contenido" (aterrizaje del enunciado).
4. **Reencuadre del alcance**: "este proyecto es para un compañero sin formación en finanzas; nada de modelos econométricos ni de ingeniería financiera; una hipótesis por pregunta de negocio" (reescritura total del enfoque analítico).
5. "las decisiones se escriben como 'se rechaza H0' o 'no se rechaza H0'; cada prueba lleva su matriz de supuestos y, con observaciones dependientes, la decisión sale del IC por bootstrap".
6. "toda cifra del texto debe salir de una celda ejecutada y cada conclusión enlaza su notebook y su sección; toda recomendación pasa la pregunta '¿el inversor tiene este dato hoy?'".

Prompts de la entrega 2: no se transcriben. Las instrucciones fueron de tres tipos: revisar el repositorio contra el enunciado y listar lo que falta sin modificar nada; exigir que las cifras salgan de los JSON de resultados y no de memoria; y exigir que, si el modelo no supera la línea base, los documentos lo digan así.

## Flujo de trabajo

Brainstorming iterativo (una pregunta a la vez) → spec → plan por fase → implementación por tareas con revisión por tarea (hasta 5 rondas de corrección con re-revisión) → cierre de fase con **revisión paralela de 4 revisores** (entrega 1: Claude Opus 4.8 / 4.7; entrega 2: modelos Claude Opus y Sonnet, sin registro por ventana). Antes de declarar cualquier cosa terminada, se ejecutan los notebooks y se muestra la evidencia. El modelo del orquestador principal es superior al de los subagentes (regla de operación del proyecto).

## Verificación

- Las cifras del reporte, de las diapositivas y del README coinciden con `docs/entrega_1/07_conclusiones.md` y con los JSON de `data/resultados/`.
- Entrega 1: los notebooks se ejecutan sin errores en el orden 01 → 02 → 03 → 04 (`bash run_all.sh`).
- Entrega 2: el orden 05 → 06 → 07 → 08 y `scripts/diagramas.py` se ejecuta con `RUN_E2=1 bash run_all.sh` (nb07 tarda unos 32 minutos y reescribe `app/modelo/modelo.joblib`). Los 8 notebooks están guardados con todas sus celdas ejecutadas y sin salidas de error; la corrida completa de `run_all.sh` con `RUN_E2=1` en un clon limpio está pendiente de comprobar.
- El producto en línea se comprobó con las pruebas de la sección 7 de [`docs/entrega_2/11_producto.md`](docs/entrega_2/11_producto.md).
- Las técnicas no cubiertas en clase se declaran en [`docs/entrega_1/03_etica_legal.md`](docs/entrega_1/03_etica_legal.md) §3.3 (fuente única).
