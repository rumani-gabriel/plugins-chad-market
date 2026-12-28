# Capa 3 — experimentos personales del laboratorio

**Qué va acá:** lo que es **prueba personal** en la máquina del lab (Windows, NVIDIA RTX 3060 de 12 GB de VRAM, 64 GB de RAM, Ryzen 9) y no es todavía una herramienta para otros: modelos locales, servirlos y afinarlos, voz (texto a voz y voz a texto), edición de video, arneses de agente para comparar, entrenamiento y apps de escritorio.

**Qué no va acá:** nada que esté listo para que otro lo instale (`1-skills-plugins/`) ni herramientas estables a las que se conecta un agente (`2-proyectos/`). Si un experimento madura, se convierte en receta de `2-proyectos/` o en plugin de `1-skills-plugins/`.

## Estructura
| Carpeta | Contenido |
|---|---|
| `modelos-locales/README.md` | Lista legible de los modelos investigados (tipo, estado, peso estimado, licencia). Se genera desde `models.json` con `generar-readme.py` |
| `modelos-locales/models.json` | Modelos candidatos para la GPU del lab: licencia, memoria estimada, qué probar |
| `modelos-locales/llama-cpp/` | Receta del servidor local (el modelo que usan OpenCode y Pi) |
| `modelos-locales/unsloth/` | Receta para afinar modelos de 8 a 14 B |
| `arneses/pi/` | Pi, arnés alternativo a OpenCode, para comparar con el mismo modelo |
| `voz/kittentts/`, `voz/voicestudio/` | Hablar y escuchar en local |
| `video/concat/` | Editor de video que el agente maneja por MCP |
| `video/vendor/` | Copia exacta del código de Concat (AGPL). **No se edita ni se carga como skill**; ver `video/vendor/VENDORED-concat.md` |

## Recetas (en `catalog.json`)
| Nombre | Carpeta | Verificado | Qué hace |
|---|---|---|---|
| `kittentts` | `3-experimentos/voz/kittentts` | `docs` | Texto a voz local en Python (KittenTTS 2: 47 voces, clonado con 5-30 s de audio) |
| `voicestudio` | `3-experimentos/voz/voicestudio` | `docs` | Voz local para el agente (hablar y escuchar): sintesis y clonado de voz, transcripcion y doblaje, con… |
| `llama-cpp` | `3-experimentos/modelos-locales/llama-cpp` | `docs` | El cerebro local del agente: servidor con API compatible con OpenAI (llama.cpp) que corre un modelo MoE… |
| `pi` | `3-experimentos/arneses/pi` | `docs` | Pi: arnes de agente de programacion en la terminal, alternativa a OpenCode, ya conectado al servidor local de… |
| `concat` | `3-experimentos/video/concat` | `docs` | Concat: editor de video local (alternativa a CapCut) con servidor MCP integrado de 45 herramientas, para que… |
| `unsloth` | `3-experimentos/modelos-locales/unsloth` | `docs` | Unsloth: afinar (LoRA/QLoRA) modelos locales densos de 8 a 14 B en la RTX 3060 de 12 GB, compararlos con el… |

## Candidatos y referencias de esta capa
| Nombre | Dónde y estado | Repositorio | Qué es |
|---|---|---|---|
| `harness2` | backlog.json · `needs_isolated_vm` | https://github.com/google-research/harness2 | Framework de investigacion de Google: el propio agente reescribe su 'harness' (prompt, guardrails, memoria,… |
| `openduet` | backlog.json · `needs_review` | https://github.com/CopilotKit/OpenDuet | Plantilla de agente proactivo autoalojado (web, movil, Slack y Teams): resumen diario, trabaja en su propia… |
| `freetoken` | backlog.json · `needs_review` | https://github.com/FlashML-org/FreeToken | Motor de inferencia para modelos MoE (mezcla de expertos) grandes en hardware de consumo: los pesos que no… |
| `llm-wiki` | backlog.json · `needs_review` | https://github.com/nashsu/llm_wiki | Aplicacion de escritorio (Windows, macOS y Linux) que lee tus documentos (PDF, Office, EPUB, imagenes,… |
| `qvac` | backlog.json · `needs_review` | https://github.com/tetherto/qvac | SDK de Tether para IA local que junta en una sola interfaz tareas como chat con modelos GGUF, embeddings y… |
| `voicebox` | backlog.json · `needs_review` | https://github.com/jamiepine/voicebox | Estudio de voz local en una app de escritorio (Tauri): clonado de voz con 8 motores TTS (Qwen3-TTS,… |
| `ai-engineering-coach` | backlog.json · `needs_review` | https://github.com/microsoft/ai-engineering-coach | Extension de VS Code (tambien corre como panel en la app de GitHub Copilot) que lee tus registros locales de… |
| `slopus` | backlog.json · `needs_review` | https://github.com/bitti-ai/slopus | Espacio de trabajo de escritorio (Windows x64 y Linux) para crear imagenes, videos y musica con IA local y… |
| `owasp-agentic-ai-goat` | backlog.json · `needs_review` | https://github.com/OWASP/OWASP-Agentic-AI-Goat | Laboratorio deliberadamente vulnerable de OWASP (proyecto incubador) para practicar ataque y defensa de… |
| `damn-vulnerable-mcp-server` | backlog.json · `needs_review` | https://github.com/harishsg993010/damn-vulnerable-MCP-server | Implementacion deliberadamente vulnerable del Model Context Protocol (MCP), con 15 desafios de dificultad… |
| `magnitude` | backlog.json · `needs_review` | https://github.com/magnitudedev/magnitude | Motor de inferencia local que reparte un modelo entre GPU, RAM y SSD para que corra en una PC comun, sin… |
| `orkas` | backlog.json · `needs_review` | https://github.com/Orkas-AI/Orkas | App de escritorio (open source, MIT) multi-agente: un 'Commander' recibe un objetivo, lo parte en tareas y… |
| `train-llm-from-scratch` | referencia.json · `reference_only` | https://github.com/FareedKhan-dev/train-llm-from-scratch | Construye un transformer GPT-style desde cero (sin librerias de alto nivel) y lo entrena en Colab/Kaggle… |
| `call-md` | referencia.json · `not_recommended` | https://github.com/video-db/call.md | Asistente de reuniones de IA (aplicacion de escritorio): transcripcion en vivo, sugerencias, metricas de… |
| `skill-recorder` | referencia.json · `not_recommended` | https://github.com/microsoft/skill-recorder | Aplicacion de escritorio que graba tu sesion de trabajo en pantalla y, con el SDK de GitHub Copilot, la… |
| `memorilla` | referencia.json · `reference_only` | https://github.com/snap-stanford/memorilla | Investigacion de Stanford: un codificador congelado (Qwen3-Embedding-4B) guarda cada documento una vez y 16… |
| `openbot` | referencia.json · `not_recommended` | https://github.com/CopilotKit/openbot | Aplicacion de escritorio y plantilla web de un 'companero de trabajo' con IA: varios bots con su propio… |
| `minimind` | referencia.json · `reference_only` | https://github.com/jingyaogong/minimind | Proyecto didactico: entrena desde cero un modelo de lenguaje diminuto (~64 millones de parametros) con todo… |
| `optimizerduck` | referencia.json · `not_recommended` | https://github.com/itsfatduck/optimizerDuck | Optimizador de Windows de codigo abierto: 42 ajustes en 7 categorias (rendimiento, privacidad, GPU, energia,… |
| `ai-engineering-hub` | referencia.json · `reference_only` | https://github.com/patchy631/ai-engineering-hub | Coleccion de 93 proyectos de ejemplo con codigo (22 principiantes, 48 intermedios, 23 avanzados): RAG,… |
| `latidos` | referencia.json · `not_recommended` | https://github.com/yupipi93/latidos | Panel local animado del gasto de Claude Code y Cursor: lee los transcripts en ~/.claude/projects, guarda el… |
| `llm-d` | referencia.json · `reference_only` | https://github.com/llm-d/llm-d | Pila de servicio de modelos de lenguaje distribuida sobre Kubernetes, por encima de vLLM y SGLang (no los… |
| `freellmapi` | referencia.json · `reference_only` | https://github.com/tashfeenahmed/freellmapi | No se usa como router (no instalarlo ni correrlo): el valor real para el lab es su catalogo publico en… |
| `hf-speech-to-speech` | backlog.json · `needs_review` | https://github.com/huggingface/speech-to-speech | Cadena de voz local intercambiable (VAD, voz a texto, LLM, texto a voz) con servidor compatible con OpenAI Realtime |
| `flide` | backlog.json · `needs_review` | https://github.com/OmniJev/Flide | Servidor para modelos de decisión: lee el texto una vez y responde varias preguntas con probabilidades |
| `app-store-compliance` | referencia.json · `reference_only` | https://github.com/mjmirza/app-store-compliance | Guardia y mapa de rechazos de App Store y Google Play. Se guarda para cuando el lab haga apps Android; lo rescatable esta en `knowledge/android-publicar-en-google-play.md`. Licencia propia, no abierta. |
| `openworker` | backlog.json · `needs_review` | https://github.com/andrewyng/openworker | Aplicacion de escritorio y SDK de arnes de agente, local-first, con aprobaciones, registro de acciones y sandbox opcional; se conecta a llama-server. En Windows el sandbox es mas debil que el contenedor Linux del titular. Sin probar. |
| `openlab-ai` | referencia.json · `not_recommended` | https://github.com/RajuKumar077/OpenLab-AI | App local para comparar modelos sobre Ollama. Descartada: el autor dice que no la ejecuto, mide la velocidad con el tiempo total (incluye la carga) y no tiene licencia. |
| `remotion` | backlog.json · `needs_review` | https://github.com/remotion-dev/remotion | Video como codigo React, con skills oficiales para agentes. Licencia propia: gratis para individuos y hasta 3 empleados; no es codigo abierto. Sin probar. |
| `sleepytoken` | referencia.json · `reference_only` | https://github.com/erkamyaman/sleepytoken | Gasta de noche la cuota de suscripcion que sobra, con agentes ya instalados. No aplica a un modelo local; la mayoria de sus limites son instrucciones, no bloqueos. Se rescatan dos ideas. |
| `freefall` | backlog.json · `needs_isolated_vm` | https://github.com/walidboulanouar/freefall | Agente de voz y pantalla que maneja el escritorio con cualquier modelo (incluidos locales). Para macOS; Windows es vista previa sin firmar. Captura toda la pantalla: solo en maquina descartable. Repo de 2 dias; cifras del autor. |
| `noca` | backlog.json · `needs_review` | https://github.com/NVIDIA/NOCA | Agente de uso de computadora de NVIDIA-Labs (escritorio, navegador, terminal) con sandbox OpenShell y VM aparte; kit de investigacion, no producto. Pide Docker, WSL2/Multipass y un modelo con vision; sin ruta documentada para modelo local. v0.0.1. |
| `basalt` | referencia.json · `reference_only` | https://github.com/jesdga95/basalt | Motor de inferencia local solo para GPU NVIDIA Blackwell (RTX 50, DGX Spark); formato propio '.basalt', no GGUF. No corre en la RTX 3060. MIT, C++, v0.9.0. |
| `everything-video-studio` | backlog.json · `needs_review` | https://github.com/HeyPuter/everything/tree/main/src/video-studio | Editor de video en el navegador con cortes por escena, quita de silencios, mejores momentos y un asistente que edita con herramientas. Mejor referencia para el editor inteligente; la IA usa la nube de Puter, habria que adaptarla a un modelo local. AGPL-3.0. |
