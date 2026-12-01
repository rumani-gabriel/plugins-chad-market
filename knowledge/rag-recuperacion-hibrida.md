# RAG: recuperación híbrida (palabras clave + significado + fusión de rankings)

- Tipo: estrategia
- Revisada: 2026-11-16
- Estado: vigente
- Relacionadas: `rag-visual-vs-texto`, `contexto-en-agentes`; `backlog.json` o `referencia.json`: `txtai`, `rag-anything`; `catalog.json`: `fast-grep`, `cocoindex`

## En una línea
Cuando un RAG devuelve documentos «relevantes» pero la respuesta sale mal, el problema suele estar en cómo se recupera, no en el modelo. Combinar búsqueda por palabras clave (BM25) y búsqueda por significado (vectores) y fusionar sus rankings (RRF) cubre lo que cada una pierde por separado.

## Qué sabemos (verificado, con fuente)
- **BM25** encuentra coincidencias exactas de términos (identificadores, códigos, nombres de funciones, números de versión) pero no entiende sinónimos ni paráfrasis. La **búsqueda vectorial** entiende significado pero puede pasar por alto un término exacto. Esta descripción es la del post y es la explicación estándar de la técnica.
- **RRF (Reciprocal Rank Fusion)** une las dos listas por posición, no por puntaje: cada documento suma 1/(k + posición) en cada lista (en el artículo original, k = 60 por defecto) y se ordena por la suma. No hace falta normalizar los puntajes de BM25 y del coseno, que no son comparables. Esa fórmula la recuerdo de la literatura; no la volví a verificar hoy.
- **Aplicado a código:** un agente que busca código necesita las dos cosas: el identificador exacto (grep o BM25) y «dónde se maneja X» (significado). En este repo, `fast-grep` cubre lo exacto e indexado, y `txtai` (en backlog) trae índices dispersos y densos en una sola base: una combinación posible, sin probar.

## Lo que dicen pero no verificamos
- «Mejores respuestas empiezan por mejor recuperación, no por un modelo más grande»: es la tesis del post; plausible, sin medición propia aquí. El post tampoco da cifras.

## Matices útiles (de los comentarios, sin verificar)
- RRF pone el mismo peso a un documento que un buscador puntuó muy por encima del resto y a uno que apenas coincidió. Si un buscador es claramente mejor en tu corpus, ponderar las listas antes de fusionar puede rendir más. Conviene compararlo con una normalización de puntajes afinada, con tus propias consultas.
- Medir **por separado** la recuperación (recall@k: ¿llegó la evidencia correcta al conjunto?) y la fundamentación de la respuesta (¿el modelo se apoyó en ella?). Así se sabe qué lado arreglar primero.
- El **reranker** (un modelo que reordena los candidatos) es lo que suma la mayor latencia: BM25, vectores y RRF son baratos, sobre todo en paralelo.
- El **tamaño y la forma de los fragmentos** (chunking) y las **versiones en conflicto de un mismo documento** también causan respuestas malas aunque la recuperación sea buena.

## Cómo usarlo
1. **Empezar por medir:** 20 preguntas con respuesta conocida sobre documentos propios; anotar si la evidencia correcta aparece en los 5 primeros resultados con solo BM25, solo vectores e híbrido.
2. **Si solo vectores falla en identificadores exactos,** agregar BM25 y fusionar con RRF. Si solo BM25 falla en preguntas de significado, agregar vectores.
3. **Agregar un reranker solo si** el híbrido deja la evidencia buena pero mal ordenada, y medir cuánta latencia suma.
4. **Con un modelo local de contexto corto,** pasar pocos fragmentos buenos: devolver 3 bien rankeados cuesta menos contexto que 10 mediocres.

## RAG sin vectores (por razonamiento sobre un árbol de secciones)
Fuente: post de un tercero y README de `VectifyAI/PageIndex` (MIT, 40.455 estrellas, 2026-11-17). En vez de trozos y embeddings, se arma un árbol de secciones del documento (como un índice) y el modelo lo recorre, elige una sección y baja. Es el mismo tema de esta nota visto desde otro lado: la recuperación por similitud pierde la estructura.
- **Cuándo conviene:** documentos largos y jerárquicos con referencias cruzadas (informes, contratos, normas), y cuando importa ver qué secciones eligió el modelo.
- **Cuándo no:** texto plano sin secciones, corpus grandes (el árbol tiene que caber en contexto) y cuando pesan la velocidad y el costo (varias llamadas al modelo por pregunta).
- **Un límite que señalan los comentarios:** el árbol puede llevar al modelo a una sola sección y perder una excepción o definición en otra; la ruta clara no garantiza evidencia completa. Probar con preguntas que combinan varias secciones.
- **No verificado:** el 98,7 % en FinanceBench es de su propia corrida y solo en finanzas; con un modelo local no hay medición.
- **Uso razonable:** combinar ambos (palabras clave o vectores para encontrar el documento, árbol para navegar dentro del que importa). Ver `backlog.json` o `referencia.json`: `pageindex`.

## RAG multimodal con vector + grafo a la vez
`HKUDS/RAG-Anything` (MIT, 25.271 estrellas, README completo leído el 2026-12-01) indexa texto, tablas, audio y video en un almacén vectorial y de grafo simultáneamente, y ofrece cuatro modos de consulta (`hybrid`, `local`, `global`, `naive`); `hybrid` es el que usan todos sus ejemplos. Un post de un tercero le atribuyó un modo "mix" por defecto que no existe en el proyecto (verificado contra el README completo): revisar siempre la fuente primaria antes de repetir el nombre de una función o modo que da un post. Candidato para cuando haga falta indexar una reunión grabada (audio + video) junto con sus documentos, no solo texto. Ver `backlog.json`: `rag-anything`.
