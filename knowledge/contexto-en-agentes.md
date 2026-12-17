# Gestión de contexto en agentes: lo investigado hasta ahora

- Tipo: estrategia
- Revisada: 2026-12-17
- Estado: vigente (se actualiza cada vez que se evalúa algo del tema)
- Relacionadas: `busqueda-web-para-agentes`, `rag-visual-vs-texto`, `memoria-de-agentes`, `evals-de-agentes-en-produccion`; entradas de `backlog.json` o `referencia.json`: `context-mode`, `rtk`, `headroom`, `superpowers`, `txtai`, `floorplan`, `memorilla`, `pi-coding-agent` (ahora `3-experimentos/arneses/pi`); `catalog.json`: `graph-explorer`, `fast-grep`, `cocoindex`, `llama-cpp`

## En una línea
El contexto es el recurso escaso de un agente, sobre todo con un modelo local de contexto corto. El gasto grande no es una sola lectura sino el agente que **relee** y repite; hay siete familias de soluciones y ninguna tiene todavía una medición propia en este laboratorio.

## Qué sabemos (verificado, con fuente)
Por familia, con el estado real de cada hallazgo:

1. **Recortar la salida de las herramientas antes de que entre al modelo.** `context-mode` (licencia Elastic 2.0) y `rtk`. Un benchmark independiente de JetBrains sobre `rtk` 0.43 encontró 7,6% *más* costo a esfuerzo de razonamiento bajo y casi ningún ahorro a esfuerzo alto: no asumir ahorro. Estado: backlog, sin medir. Variante más amplia: `headroom` (proxy que comprime todo lo que llega al modelo: salidas de herramientas, logs, JSON, código). Su propio README mide 21 a 57% de ahorro en cuatro escenarios; un análisis independiente (25 tareas, Claude por API) halló 39% menos tokens de entrada pero costo igual o mayor, porque reescribir el historial rompe el cache de prompt del proveedor. Criterio: **un ahorro de tokens se mide en tokens totales por tarea terminada y en cache, no en tokens de entrada**; con un modelo local la factura no existe, pero el cache de prefijo de llama-server sí importa (no medido).
2. **Consultar un índice en vez de releer archivos.** `fast-grep` (búsqueda indexada, en el catálogo), `cocoindex` (indexado incremental, receta) y `txtai` (base de embeddings con servidor MCP, en backlog para probar).
3. **Un mapa del código en vez de leerlo entero.** `graph-explorer` (grafo local del repo, en el catálogo) y `floorplan` (mapa con nombres en lenguaje llano, en backlog; ojo: su descripción puede quedar vieja si solo cambia el cuerpo de una función).
4. **Memoria que no ocupa el contexto.** `memorilla` (Stanford) comprime documentos en 16 embeddings que entran al modelo; es investigación, está entrenada para un Qwen3-8B concreto y no funciona detrás de `llama-server` ni de OpenCode. Referencia, no herramienta. Comparativa de opciones de memoria en `memoria-de-agentes`.
5. **Enrutar por tarea.** Pi (`3-experimentos/arneses/pi`) permite un modelo virtual que manda lo simple al Qwen local y lo difícil a un modelo remoto; duda abierta: cambiar de modelo a mitad de una tarea obliga a reprocesar el contexto.
6. **Búsqueda web que devuelve extractos.** Ver la nota `busqueda-web-para-agentes`.
7. **Indexar páginas como imagen en vez de texto** (`pixelrag`, en backlog): evita la pérdida del parser, pero una imagen también gasta contexto y hace falta un modelo con visión. Ver la nota `rag-visual-vs-texto`.
8. **Metodologías que cargan instrucciones en cada sesión** (`superpowers`, en backlog): ordenan el flujo (preguntar, planear, probar, revisar) con skills que se inyectan solas; ayudan a no empezar a programar sin un plan, pero cada sesión paga el texto de arranque y los skills largos, y el flujo por defecto lanza un subagente por tarea con revisión posterior. Criterio: **una metodología que agrega pasos de revisión hay que medirla en tokens totales por tarea terminada, no en cuántas buenas prácticas sigue.**
9. **Dos patrones para trabajo largo sin supervisión (de `sleepytoken`, en referencia; README leído el 2026-12-17, nada probado).** a) Cuando una respuesta no tiene respaldo en las notas, el agente la marca `Source: guess` y el informe final las lista primero con lo que las confirmaría: la incertidumbre queda visible en vez de enterrada. b) El traspaso entre agentes es un archivo `NOTES.md` con dónde quedó la tarea más un punto de control en git cada cierto tiempo, de modo que el agente siguiente retoma sin releer toda la conversación. Ambos sirven con un modelo local. Lo que no sirve para el lab es la herramienta: gasta cuota de suscripción que se reinicia, y un modelo local no tiene cuota; además sus bloqueos son en su mayoría instrucciones del prompt (el propio README lo dice).

## Lo que dicen pero no verificamos
- Todas las cifras de ahorro de los autores (98%, 84%, 50%, 4.212 veces menos tokens): son de quien vende o publica la herramienta, sobre sus propios casos.

## Cómo usarlo
- **Qué medir:** tokens totales por tarea *terminada* y la calidad del resultado, con y sin la herramienta, con la versión fijada y las mismas tareas. Contar también las llamadas repetidas.
- **Orden sugerido para el lab:** primero lo que no agrega piezas (acotar lecturas, `fast-grep`, `graph-explorer`), después un índice (`txtai`), y solo al final recortar salidas (`context-mode`), porque es la familia con peor evidencia independiente.
- **Contexto corto:** con un modelo local, cada herramienta nueva suma descripciones al contexto; preferir pocas herramientas simples. Si un servidor MCP trae muchas (Concat: 45), ver `mcp-servidor-y-skills` por la idea de un proxy que oculte las que no se usan (sin probar).
