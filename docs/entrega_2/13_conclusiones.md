# Ítem 13 · Conclusiones (resumen ejecutivo)

Cifras de `data/resultados/` y de la [bitácora](12_bitacora.md). La herramienta es de apoyo: no dice comprar ni vender.

**En una línea:** el producto está construido y en línea; en la sesión 3 (2026-11-29, dos participantes) el tiempo por acción quedó bajo la meta, la confianza en la probabilidad de entrada no. El modelo de probabilidad no mejora una regla simple por nivel de volatilidad.

## 1. ¿Se cumplieron los objetivos?

- **Construido y desplegado, sí.** [API](https://asistente-api-srpx.onrender.com/estado) (`supabase_ok: true`) y [dashboard](https://asistente-financiero-fylhdvqxwbhste9wkbbvgt.streamlit.app/) respondieron el 2026-11-27 (el dashboard responde tras una redirección de cookie de Streamlit; abrir en el navegador para verlo). Detalle: [11_producto.md](11_producto.md).
- **Medido con la herramienta, en parte:** en la sesión 3 (2026-11-29, dos participantes, uno es el autor) el tiempo por acción cumplió la meta; las ventanas y la confianza no (§3 y bitácora, interacción 4).
- El KPI 3 tampoco tiene medición: `data/produccion/latencia.csv` tiene 0 filas de datos.

## 2. Mayores dificultades

1. **Sesión 2 asíncrona.** El participante 1 no entendió la pregunta C1 y no la respondió (bitácora, interacción 3).
2. **Arranque en frío.** La API gratuita duerme y la primera llamada tarda cerca de 1 minuto ([11_producto.md](11_producto.md)).
3. **Datos viejos en el dashboard.** Decía "industria sin comparar" en las 21 empresas. Se corrigió el 2026-11-27: ahora entran 16 pares.
4. **Mercado distinto entre épocas.** La σ252 mediana pasa de 0,0104 a 0,0138 y 5 de 9 criterios de distribución no se cumplen ([09_validacion.md](09_validacion.md)).

## 3. Impacto estimado en los KPI

**Medición con dos usuarios (sesión 3), frente a la línea base declarada de la sesión 2** (uno de los dos es el autor, que construyó la herramienta; asociación, no causa):

- Minutos por acción (mediana): colega 4 y autor 1, frente a 150 y 48 (colega y autor); meta menos de 5.
- Páginas o ventanas por acción (máximo): 2 en el colega y 2 en el autor, frente a 3 a 5; meta 1.
- Confianza media (1 a 5): colega 3,57 y autor 4,14, frente a 3,43 y 4,43 (colega y autor); meta 4 o más.
- Los demás KPI y su detalle: bitácora, "Mediciones de los KPI" (el KPI 3 sigue sin medición).

**Razón beneficio/costo:** 0,78 (mínimo), 1,26 (central) y 1,97 (máximo). Es una estimación a partir de las respuestas de la sesión 2. El beneficio viene de un solo participante. **No es una medición** (`nb07.json`, `valor.rango_sesion_2`).

## 4. Condiciones de los datos para mejores resultados

- **Más industrias:** hoy hay una (consumo defensivo, 21 empresas).
- **Más historia:** los datos gratuitos empiezan en 2009.
- **Menos sesgo de supervivencia:** las 21 empresas son las vigentes en 2026.
- **Más años de validación:** son 4, y 14 de 25 combinaciones quedaron empatadas ([10_modelos.md](10_modelos.md)).
- **Más usuarios:** hoy son dos.

Fuentes: [07_conclusiones.md](../entrega_1/07_conclusiones.md).

## 5. ¿El mejor modelo es suficiente?

**No, como señal de probabilidad.** El árbol ordena peor que una regla simple por volatilidad. En la prueba (2019 a 2026) su AUC (0,5 es azar y 1 es perfecto) es 0,7529 frente a 0,7712 de la regla: ΔAUC (la resta entre ambos) −0,0183, IC95 (rango probable con 95 % de confianza) [−0,0261; −0,0120]. Decisión: "no accionable". Casi todo lo explica la distancia `k` al nivel: dentro de cada `k` el AUC es 0,50. El detalle está en [10_modelos.md](10_modelos.md) y `nb07.json`.

*Nota del 2026-11-28 (cierra la promesa de la entrega 1):* los 7 indicadores técnicos tampoco aportan con modelos no lineales. Sumarlos baja el BSS medio de validación del árbol de 0,1674 a 0,1575 y el del SVM RBF de 0,1668 a 0,1640, y el límite inferior del IC95 de la diferencia queda bajo 0 en ambos (la regla pedía al menos 0,005) ([10_modelos.md](10_modelos.md), `nb07.json`, `sensibilidad_indicadores`).

**Lo que el producto aporta igual:** seis niveles con lectura fundamental, simulación de salidas, panel de riesgo y registro de decisiones en una pantalla. La sesión 3 midió la parte de uso: rápido, pero la probabilidad de entrada "informa, no cambia lo que haría" (C1, en los dos) y para el autor la herramienta sirve más para no saltarse la revisión del P/E que para el momento de compra. Con n = 2 no se concluye más.
