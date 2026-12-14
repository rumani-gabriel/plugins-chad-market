# Evals y puesta en producción de agentes: el método de los ingenieros desplegados de Anthropic
- Tipo: criterio
- Revisada: 2026-12-14
- Estado: vigente
- Relacionadas: `contexto-en-agentes`, `modelos-de-decision`, `simulacro-sin-nube`; `backlog.json`: `skill-distill`; skill `agent-evals` (`catalog.json`); `INICIO.md`, pasos 2, 3 y 7

## En una línea
Anthropic publicó el 2026-12-07 el proceso que su equipo de ingenieros desplegados usa para llevar un agente de la idea a producción en empresas grandes: 5 fases y 13 pasos. Para el lab sirve sobre todo la parte de **evals**: cómo armar un conjunto de pruebas que haga comparables dos configuraciones, y la regla de fijar el criterio de éxito **antes** de medir.

## Qué sabemos (verificado, con fuente)
Fuente: artículo «How Anthropic's engineers turn ideas into AI agents» (Abby Sticha, serie «Notes from the Field», 2026-12-07, 28 minutos de lectura), en `claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents`. Leído completo el 2026-12-14. El post de LinkedIn que lo trajo lo resume con fidelidad.

**Las cinco fases:** priorizar el caso de uso; descubrir y diseñar; construir, evaluar y probar en producción; salir a producción; sostener.

**Antes de construir (paso 1):** descartar alternativas más simples (un producto que ya exista, un modelo de ML, un solver, código común, una sola llamada a la API) y juzgar el proceso **paso a paso**: donde alcanzan reglas deterministas, se escribe código. Un error común es construir un agente para algo que resulta ser totalmente determinista cuando alguien escribe las reglas. Además de «¿es forma de agente?» hay que preguntar «¿está listo para construirse?»: acceso a sistemas, conocimiento del proceso, datos, personas con tiempo y revisión de seguridad iniciada desde el día uno.

**Criterios de aceptación (paso 5):** acordarlos por escrito con quienes van a aprobar, antes de construir: metas de precisión, lista corta de errores críticos que el agente nunca debe cometer, puntos de revisión humana en acciones irreversibles, permisos y métricas de negocio. Se ajustan con experimentos reales y **se fijan antes de probar en producción**: una vara que se mueve es causa frecuente de retraso.

**Reglas para armar las evals (paso 7):**
- Entradas congeladas tal como las ve el agente: sin limpiar ni elegir a mano; si los datos reales son sucios, las evals también.
- Mantener las proporciones de producción (casos comunes, bordes y difíciles conocidos).
- Guardar el razonamiento, no solo la etiqueta de acierto o error.
- Versionar y bloquear el conjunto; si un caso resulta mal etiquetado, tenerlo en cuenta antes de comparar dos corridas.
- **Conjunto de reserva:** casos que no se usan para ajustar, porque los cambios repetidos de prompts y skills pueden ajustar el agente al conjunto de evals y no a la tarea.
- Acordar el manejo de datos sensibles antes de mover nada.
- Los datos sintéticos solo para los primeros prototipos; mejor datos reales enmascarados que conserven la estructura y el desorden.
- Calificadores: código cuando una respuesta se puede comparar; una rúbrica con un modelo para los juicios, con personas revisando una muestra; ponderar por lo que cuesta cada error (en trabajo regulado, un error omitido pesa mucho más que una falsa alarma).

**Ajuste iterativo (paso 8):** correr todos los casos (idealmente varias veces cada uno), leer las trazas completas, agrupar las fallas por causa y arreglar primero el modo de falla **más común**, no el caso más reciente; cambiar prompt, herramientas o skills y volver a correr todo para confirmar que nada empeoró. A veces hay que corregir la verdad de referencia y no el agente. Conviene fijar un presupuesto y una regla de parada antes de empezar, y usar un subconjunto de casos para chequeos rápidos y reservar las corridas completas para cambios que valgan la pena.

**Modo sombra (paso 10):** el agente corre sobre casos reales junto al proceso actual, sin actuar sobre sus salidas; se califica al agente y al proceso humano con la misma rúbrica; los errores van al conjunto de evals.

**Después de salir (pasos 12 y 13):** plan de reversión con un disparador concreto, un dueño nombrado, y los cambios de prompt, herramienta o modelo pasan por el mismo proceso de lanzamiento que cualquier sistema (revisados, probados contra las evals, desplegados por etapas). Con las evals armadas, **subir de modelo es un cambio rutinario y no un proyecto**. Las instrucciones del agente y el procedimiento humano se actualizan juntos.

## Lo que dicen pero no verificamos
- El artículo es experiencia del propio equipo de Anthropic («en nuestra experiencia»): **no trae cifras, mediciones ni casos con resultados**. Es un método, no una evidencia de que funcione mejor que otro.
- Está escrito para empresas grandes en industrias reguladas, con equipos de riesgo y cumplimiento, expertos de dominio y patrocinadores. Buena parte (firmas, patrocinador ejecutivo, gestión del cambio) no aplica a un laboratorio de una persona.
- Es una fuente con interés: nombra productos propios (Claude Managed Agents, Claude Code y la skill `claude-api`) como parte del proceso.
- La frase final del post («la prueba práctica de una pila de agentes es poder cambiar modelo, herramientas o instrucciones y producir evidencia creíble de que todo el flujo sigue funcionando») es opinión del autor del post, no del artículo. Un comentario del post pide separar esa evidencia de la que prueba que cada acción estaba autorizada: es opinión de un comentarista.

## Cómo usarlo
El método ya está convertido en una skill lista para copiar: `1-skills-plugins/skills/agent-evals/` (`catalog.json`, `verified: docs`: armada desde el artículo y sin probar con un modelo). Los pasos de abajo son la versión corta.

1. **Paso 2 de `INICIO.md` (tokens por tarea terminada):** definir «terminada» como define una eval este método: un conjunto fijo de tareas con entradas congeladas, un calificador por tarea (código si se puede comprobar, rúbrica si no) y el motivo anotado. Sin eso, «tarea terminada» es una impresión y las demás pruebas no son comparables.
2. **Pasos 3 y 7 (Pi contra OpenCode, y cada herramienta que recorta contexto):** usar el **mismo conjunto versionado y bloqueado** en todas las comparaciones, varias corridas por caso, y no cambiarlo entre corridas sin anotarlo.
3. **Conjunto de reserva** para todo lo que se ajusta iterando (skills, prompts). `skill-distill` itera contra una sola sesión de referencia y no vi en su `SKILL.md` un conjunto de reserva: sería lo primero a agregar si se prueba.
4. **Presupuesto y regla de parada** antes de empezar cualquier ciclo de ajuste, con un subconjunto para los chequeos rápidos.
5. **Cambio de modelo local** (un Qwen nuevo, otra cuantización): correr el conjunto completo y comparar contra el anterior, en vez de «probarlo a ojo».
