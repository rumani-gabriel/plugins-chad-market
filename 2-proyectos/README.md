# Capa 2 — proyectos que usa un agente

**Qué va acá:** herramientas **más robustas que un plugin**: programas, servidores MCP, librerías o servicios que corren por su cuenta (en local, salvo que se diga lo contrario) y a los que un agente o un modelo se conecta. Cada una tiene una receta paso a paso en `<nombre>/recipe.json` (`prereqs`, `steps`, `verify`, `rollback`, `caution`).

**Qué no va acá:** skills o plugins que se copian a la configuración del agente (`1-skills-plugins/`) ni pruebas personales de modelos, voz o video (`3-experimentos/`).

## Recetas (en `catalog.json`)
| Nombre | Carpeta | Verificado | Qué hace |
|---|---|---|---|
| `rea` | `2-proyectos/rea` | `docs` | MCP de ingenieria inversa: conecta el agente con Ghidra/Hopper/IDA para analizar binarios y apps JS/Electron. |
| `cocoindex` | `2-proyectos/cocoindex` | `docs` | Libreria Python de indexado incremental para pipelines RAG y de conocimiento: recalcula solo lo que cambio. |
| `open-code-review` | `2-proyectos/open-code-review` | `docs` | Code review con IA (Alibaba, Apache-2.0): seleccion de archivos y reglas deterministica + agente con contexto… |
| `keenable-search` | `2-proyectos/keenable-search` | `docs` | Busqueda web y lectura de paginas para el agente por MCP remoto (Keenable), sin instalar nada y sin clave |
| `opensandbox` | `2-proyectos/opensandbox` | `docs` | OpenSandbox: entornos aislados donde el agente ejecuta comandos y codigo en vez de hacerlo en tu cuenta de… |

Las recetas con `verified: docs` se armaron desde la documentación oficial y **no se ejecutaron**. Seguí los pasos uno por uno, como explica `AGENTS.md`.

## Candidatos y referencias de esta capa
| Nombre | Dónde y estado | Repositorio | Qué es |
|---|---|---|---|
| `rtk` | backlog.json · `needs_review` | https://github.com/rtk-ai/rtk | Proxy de CLI (binario unico Rust, sin dependencias) que recorta la salida de comandos (git status, etc.)… |
| `okf-agent-memory` | backlog.json · `needs_review` | https://github.com/okf-memory/okf-agent-memory | Memoria persistente de agentes como markdown versionado en el repo, buscable por MCP (BM25 embebido), con… |
| `omnigraph` | backlog.json · `needs_review` | https://github.com/ModernRelay/omnigraph | Base de datos grafo para memoria compartida entre agentes: ramas, merges de tres vias, deteccion de… |
| `vulnerator-ai` | backlog.json · `needs_audit` | https://github.com/irraz/vulnerator-ai | Orquestador de pentesting en cuatro contenedores Docker: Kali (nmap, nuclei, sqlmap, ffuf, gobuster, Prowler,… |
| `agent-beacon` | backlog.json · `needs_review` | https://github.com/Asymptote-Labs/agent-beacon | Capa de memoria entre agentes: captura el historial de sesiones de Claude Code, Cursor, Codex, OpenCode y… |
| `open-ontologies` | backlog.json · `needs_review` | https://github.com/fabio-rovai/open-ontologies | Binario unico en Rust (servidor MCP) para planificar un cambio en una ontologia (OWL/RDF), ver sus… |
| `txtai` | backlog.json · `needs_review` | https://github.com/neuml/txtai | Libreria y servidor Python con una base de embeddings que junta indices densos y dispersos, grafo y SQL en un… |
| `auto-ontology-mcp` | backlog.json · `needs_review` | https://github.com/gogoymh/auto-ontology-mcp | Servidor MCP que reimplementa la capa semantica de NVIDIA Auto Ontology sin su pila alojada: todos los pasos… |
| `pixelrag` | backlog.json · `needs_review` | https://github.com/StarTrail-org/PixelRAG | Recuperacion de paginas y documentos como imagenes en vez de texto: renderiza a mosaicos de captura, los… |
| `pageindex` | backlog.json · `needs_review` | https://github.com/VectifyAI/PageIndex | RAG sin vectores: construye un arbol de secciones del documento (como un indice) y el modelo lo recorre… |
| `headroom` | backlog.json · `needs_review` | https://github.com/headroomlabs-ai/headroom | Capa de compresion de contexto: como biblioteca, como proxy local o envolviendo un agente (headroom wrap… |
| `serena` | backlog.json · `needs_review` | https://github.com/oraios/serena | Servidor MCP de busqueda y edicion de codigo por significado, como un IDE para el agente: usa servidores de… |
| `markitdown` | backlog.json · `needs_review` | https://github.com/microsoft/markitdown | Herramienta de Microsoft que convierte PDF, Word, Excel y otros formatos de oficina a Markdown, para dar… |
| `cli-anything` | backlog.json · `needs_review` | https://github.com/HKUDS/CLI-Anything | Convierte un programa con codigo fuente disponible en una herramienta de linea de comandos que un agente… |
| `switch` | backlog.json · `needs_review` | https://github.com/sandbox-quantum/switch | Convierte cada canal de Slack, Microsoft Teams, Discord, Telegram o Mattermost en una 'sala' donde personas y… |
| `trafilatura` | backlog.json · `needs_review` | https://github.com/adbar/trafilatura | Paquete de Python y CLI para descubrir y extraer contenido web: lee sitemaps y feeds, descarga, y extrae el… |
| `rag-anything` | backlog.json · `needs_review` | https://github.com/HKUDS/RAG-Anything | Framework de RAG multimodal (construido sobre LightRAG, con informe tecnico propio en arXiv:2510.12323):… |
| `jevgrep` | backlog.json · `needs_review` | https://github.com/dzhng/jevgrep | CLI que busca codigo por lo que hace (no por el nombre) usando un modelo de decision; manda codigo fuente al proveedor, salvo con un endpoint local. Sus cifras de ahorro son del autor y no incluyen Jev. |
| `free-claude-code` | referencia.json · `not_recommended` | https://github.com/Alishahryar1/free-claude-code | Proxy local que hace correr Claude Code, Codex y otros 9 agentes contra hasta 61 proveedores de modelos… |
| `cubeloop` | referencia.json · `reference_only` | https://github.com/cubeplexai/cubeloop | Framework de agentes en Python, async, con un bucle lineal facil de seguir en vez de grafos; herramientas… |
| `nvidia-auto-ontology` | referencia.json · `reference_only` | https://github.com/NVIDIA/auto-ontology | Capa semantica sobre bases relacionales (terminos, metricas, joins) construida desde metadata e historial de… |
| `helix-foundry` | referencia.json · `reference_only` | https://github.com/HelixDB/helix-foundry | Espacio de trabajo para armar una ontologia de la empresa: conecta bases de datos, herramientas y documentos,… |
| `relate` | referencia.json · `reference_only` | https://github.com/relatedb/relate | Base de datos de grafos embebida y en memoria, escrita en Rust (proyecto de Neo4j Labs), con consultas en… |
| `agent-substrate` | referencia.json · `reference_only` | https://github.com/agent-substrate/substrate | Entorno de ejecucion para agentes sobre Kubernetes: cada agente corre en un sandbox de gVisor o de microVM… |
| `semantica` | referencia.json · `reference_only` | https://github.com/semantica-agi/semantica | Capa de infraestructura en Python para construir un grafo de contexto y de conocimiento: registra cada… |
| `opencomputer` | referencia.json · `reference_only` | https://github.com/diggerhq/opencomputer | Alternativa abierta a Devin: un agente de codigo que un equipo usa desde Slack |
| `mobile-agent-testers` | referencia.json · `reference_only` | https://github.com/pierridotite/mobile-agent-testers | Flujo de trabajo de GitHub Actions que prueba una aplicacion movil con agentes: cada 'persona' (por ejemplo… |
| `google-ax` | referencia.json · `reference_only` | https://github.com/google/ax | AX (Agent Executor): plano de control declarativo de Google para correr y escalar tareas de agentes en… |
| `smithdb` | referencia.json · `reference_only` | https://www.langchain.com/blog/introducing-smithdb | Base de datos de trazas de agentes que LangChain construyo para LangSmith: Rust, Apache DataFusion como motor… |
| `landingai-ade-classify` | referencia.json · `reference_only` | https://github.com/landing-ai/ade-python | ADE Classify es un endpoint de LandingAI que etiqueta cada pagina de un documento con una de las clases que… |
| `coolify` | referencia.json · `reference_only` | https://github.com/coollabsio/coolify | Plataforma autoalojada para desplegar apps en un servidor Linux propio, con API, CLI y servidor MCP |
| `ontology-anything` | backlog.json · `needs_review` | https://github.com/gogoymh/ontology-anything | Convierte archivos (PDF, audio, video, tablas) en entidades y relaciones con su procedencia; un hecho del modelo solo pasa si la cita esta en la fuente. Hoy solo habla con OpenRouter; cifras del autor. |
| `tailremote` | backlog.json · `needs_audit` | https://github.com/LewisOrton/tailremote | Escritorio remoto de 0,5 MB que se maneja desde el navegador, por Tailscale o red local. Incluye un servicio privilegiado en Windows y no queda claro como se autentica el visor. Auditar antes de instalar; cifras del autor. |
| `defuddle` | backlog.json · `needs_review` | https://github.com/kepano/defuddle | Extrae el contenido principal de una pagina web como Markdown limpio (CLI y libreria de Node). Alternativa a trafilatura; el README mismo dice que es trabajo en progreso. Sin cifras. |
| `hexstrike-ai` | backlog.json · `needs_isolated_vm` | https://github.com/0x4m4/hexstrike-ai | Servidor MCP que da a un agente 150+ herramientas de pentesting. Sin autenticacion por defecto, ejecuta comandos de shell y sus descripciones ocupan unos 15 000 tokens. Solo en VM aislada y con autorizacion; sin cambios hace 4 meses. |
| `llmfit` | backlog.json · `needs_review` | https://github.com/AlexsJones/llmfit | Detecta tu hardware y puntua cientos de modelos locales (calidad, velocidad estimada, memoria, contexto) eligiendo la cuantizacion que entra; puede medir tok/s reales contra llama.cpp u Ollama. La velocidad es formula y la base de modelos va compilada: puede no tener los mas nuevos. MIT, Rust, 1.1.27. |
| `praisonai` | referencia.json · `reference_only` | https://github.com/MervinPraison/PraisonAI | Framework Python de equipos de agentes (flujos, memoria, bots de chat, MCP, topes de presupuesto, aprobaciones, sandbox Docker/E2B) con soporte de Ollama y vLLM. Las descargas del post no coinciden con pypistats; el lab ya tiene arneses. Solo referencia. MIT, 4.9.11. |
| `env-rl` | referencia.json · `reference_only` | https://github.com/gke-labs/env-rl | Entornos aislados (gVisor en Kubernetes) con suspension a instantanea entre turnos para entrenar o evaluar agentes a gran escala, con endpoint MCP por entorno. Reproducir el millon cuesta unas 12 mil vCPU; no aplica al lab. Alfa, Apache-2.0, v0.3.0. |
| `grad` | backlog.json · `needs_review` | https://github.com/Gradiated/grad | Pila de post-entrenamiento para modelos chicos con datos propios (router, decision, SFT LoRA, embeddings); entrena en la nube o en la maquina (`--local`, `--qlora`) y exporta a GGUF u Ollama. Sin binario para Windows; nube = datos fuera. MIT, beta v0.9.0. |
| `ai-inference` | referencia.json · `reference_only` | https://github.com/matrixrealm/ai-inference | Receta para aprender a servir un modelo de 7 B con vLLM en Kubernetes (k3s) sobre una GPU alquilada de 24 GB, con Grafana, prueba de carga, costo por millon de tokens y KEDA. Una corrida corta por nivel; sin licencia; no corre en la 3060. Solo referencia. |
| `artex` | backlog.json · `needs_isolated_vm` | https://github.com/BaaRai/ARTEX | Plataforma de pentesting con agentes, con alcance, aprobaciones, evidencia HTTP y contenedores por tarea; acepta modelos locales. El FBI alerto de su uso en ataques reales; es una continuacion, no el repo original. Turbo viene activado. Solo en VM aislada y con autorizacion. AGPL-3.0, v0.7.2. |
| `or-tools` | referencia.json · `reference_only` | https://github.com/google/or-tools | Biblioteca de Google para rutas, turnos, horarios y seleccion con reglas; corre en CPU, sin red y con paquete de Python para Windows. El agente escribe las reglas y el solver decide. En rutas no garantiza el optimo. Candidato para elegir fragmentos en el editor de video. Apache-2.0, v9.15. |
| `blood-browser` | backlog.json · `needs_review` | https://github.com/context-dot-dev/blood-browser | Navegador sin ventana y sin Chromium para agentes: devuelve paginas como Markdown, trae MCP y agente propio para llama.cpp. En Windows el MCP exige WSL 2 o Docker. Tres dias de vida y sin auditoria: solo paginas publicas, aislado y sin credenciales. MIT, v0.1.12. |
