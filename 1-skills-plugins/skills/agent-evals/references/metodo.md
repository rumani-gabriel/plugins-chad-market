# Método: razones, y qué es del artículo y qué agregó esta skill

Fuente: «How Anthropic's engineers turn ideas into AI agents», Abby Sticha, 2026-12-07 (`claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents`). Es experiencia del equipo de ingenieros desplegados de Anthropic en empresas grandes; no trae cifras ni mediciones. Todo lo de abajo está escrito con palabras propias.

## Qué viene del artículo y qué agregó esta skill
| Regla | Origen |
|---|---|
| Entradas congeladas, sin limpiar ni elegir a mano | artículo |
| Mantener las proporciones de producción | artículo |
| Guardar el motivo, no solo la etiqueta | artículo |
| Versionar y bloquear el conjunto | artículo |
| Conjunto de reserva | artículo (no da proporción) |
| Fijar los criterios antes de medir y no moverlos | artículo |
| Calificadores por código o por rúbrica, ponderados por el costo del error | artículo |
| Agrupar fallas por causa y arreglar la más común | artículo |
| Presupuesto y regla de parada; subconjunto para chequeos rápidos | artículo (sin números) |
| Un tercio de reserva; parar tras tres rondas sin mejora | **esta skill** (valores orientativos) |
| Contar los tokens de los intentos fallidos; registrar versiones de modelo, arnés y skill; varias corridas por caso con modelos chicos | **esta skill**, por el uso en un laboratorio con modelos locales |

## Por qué cada regla
- **Entradas reales y sin limpiar:** un agente mejora aprendiendo de lo que de verdad va a hacer; si se prueba con datos más prolijos que los reales, el resultado en producción decepciona.
- **Motivo, no solo etiqueta:** un «falló» sin razón dice que algo está mal pero no ayuda a arreglarlo.
- **Versionar y bloquear:** si el conjunto cambia entre dos corridas, no se puede saber si la nota cambió por el agente o por el conjunto.
- **Conjunto de reserva:** al cambiar el prompt o la skill una y otra vez, el agente se ajusta al conjunto de ajuste y no a la tarea; la reserva lo delata.
- **Criterios antes de medir:** una vara que se mueve después de ver los resultados vuelve inútil la comparación.
- **Agrupar antes de arreglar:** arreglar el último caso ajusta el agente a un caso; arreglar la causa más frecuente mejora el flujo completo.
- **Presupuesto:** cada ronda corre todos los casos y los calificadores, y el costo de las corridas largas se acumula rápido.

## Si la tarea ya está en producción real (no aplica a una prueba de laboratorio)
- **Modo sombra:** el agente corre sobre casos reales al lado del proceso actual, sin actuar sobre sus salidas, y se califica al agente y al proceso humano con la misma rúbrica. Los errores encontrados pasan al conjunto de evals.
- **Salida a producción:** acordar antes un plan de reversión con un disparador concreto, un dueño nombrado y quién decide el «sí o no».
- **Mantenimiento:** los cambios de prompt, herramienta o modelo pasan por el mismo proceso de lanzamiento que el resto del sistema (revisados, probados contra las evals y desplegados por etapas). Con la suite armada, subir de modelo es un cambio rutinario. Las instrucciones del agente y el procedimiento humano se actualizan juntos.

## Antes de construir un agente (pregunta previa)
El artículo propone descartar primero alternativas más simples y juzgar el proceso paso a paso: donde alcanzan reglas fijas, se escribe código. Una lista corta para decidir si algo tiene forma de agente:
- ¿Abarca varios pasos y sistemas, con razonamiento entre ellos?
- ¿Cada caso necesita interpretar contexto o política, o sigue reglas fijas?
- ¿Hay un procedimiento escrito o alguien lo puede escribir en pocos días?
- ¿El resultado es verificable (informe, extracción, decisión con motivo)?
- ¿Se pueden nombrar en una frase el disparador, las entradas y qué es «terminado»?
- ¿Hay un resultado medible, volumen suficiente, tolerancia al error del agente y controles por capas?

Si la mayoría es que sí, vale la pena un agente; si no, probablemente conviene código común o una sola llamada a un modelo.
