# Capa 1 — skills y plugins

**Qué va acá:** piezas **listas para que un agente (o una persona) las instale y use**: plugins con skills y comandos, skills sueltas, y los planos para armar nuevas. Es la capa que se revisa con modelos de distintas familias (metaharness): todo lo que está acá tiene que poder leerse y usarse sin contexto extra.

**Qué no va acá:** herramientas que corren como programa o servidor aparte (eso es `2-proyectos/`) ni pruebas personales de modelos, voz o video (`3-experimentos/`).

## Estructura
| Carpeta | Contenido | Cómo se usa |
|---|---|---|
| `plugins/<nombre>/` | Plugins propios: skills + comandos + wrappers | `python install.py <nombre> --project DIR` (desde la raíz del repo) |
| `skills/<nombre>/SKILL.md` | Skills sueltas, sin plugin (hoy: `agent-evals`; ver su README) | Copiar la carpeta a `.opencode/skills/` o `.agents/skills/` |
| `blueprints/` | Esqueletos para armar skill, comando, subagente, tool, MCP o proveedor | `blueprints/BUILDING.md` |

## Plugins propios (en `catalog.json`)
| Nombre | Carpeta | Verificado | Qué hace |
|---|---|---|---|
| `lean-code` | `1-skills-plugins/plugins/lean-code` | `discovery` | Escribe el minimo codigo que resuelve el problema (YAGNI > reusar > stdlib > una linea) y audita diffs. |
| `graph-explorer` | `1-skills-plugins/plugins/graph-explorer` | `discovery` | Grafo de conocimiento de un repo (que conecta con que), local, sin red ni LLM para extraer codigo. |
| `harness-creator` | `1-skills-plugins/plugins/harness-creator` | `executed` | Arma, audita y mejora el harness de un agente de codigo: AGENTS.md, estado, verificacion, traspaso de sesion. |
| `fast-grep` | `1-skills-plugins/plugins/fast-grep` | `executed` | Busqueda de texto/regex indexada sobre tgrep, hasta 50x mas rapida que grep en repos grandes |

## Skills y plugins de terceros registrados (no copiados acá)
Repositorios externos que traen skills o plugins. **No están instalados ni copiados**: la ficha completa (verificación, cautela y qué prueba la promueve) está en el archivo indicado; buscá por `name`. Si uno se prueba y sirve, se copia a `skills/` o `plugins/` respetando su licencia y se suma a `catalog.json`.

| Nombre | Dónde y estado | Repositorio | Qué es |
|---|---|---|---|
| `addyosmani-agent-skills` | backlog.json · `needs_review` | https://github.com/addyosmani/agent-skills | Coleccion de skills de ingenieria de software para agentes (spec, TDD, code review, seguridad, CI/CD) |
| `context-mode` | backlog.json · `needs_review` | https://github.com/mksglu/context-mode | Reduce lo que el agente gasta de contexto leyendo salidas de herramientas: ejecuta las herramientas en un… |
| `floorplan` | backlog.json · `needs_review` | https://github.com/haydenschmitty/floorplan | Skill de Claude Code y Codex que dibuja un mapa interactivo del codigo: scripts en Node sin dependencias… |
| `aidlc-workflows` | backlog.json · `needs_review` | https://github.com/awslabs/aidlc-workflows | Proceso de AWS para agentes de programacion: 5 fases y 33 etapas con puertas de aprobacion humana, 14… |
| `plannotator` | backlog.json · `needs_review` | https://github.com/backnotprop/plannotator | Superficie local de revision en el navegador para agentes de codigo: cuando el agente propone un plan, se… |
| `superpowers` | backlog.json · `needs_review` | https://github.com/obra/superpowers | Metodologia completa de desarrollo para agentes de codigo, hecha de 15 skills que se activan solas: primero… |
| `claude-mem` | backlog.json · `needs_review` | https://github.com/thedotmack/claude-mem | Memoria persistente entre sesiones: captura lo que hace el agente, lo comprime con IA y reinyecta un indice… |
| `leanrea` | backlog.json · `needs_review` | https://github.com/aicodeking/leanrea | Un solo archivo SKILL.md de 8 KB que hace lo que REA (2-proyectos/rea, ingenieria inversa) pero sin servidor… |
| `100x-engineer-skill` | backlog.json · `needs_review` | https://github.com/DeadInternetStudios/100x-engineer-skill | Skill + CLI (Claude Code, Cursor, Codex y Pi) que parte una tarea en bloques chicos, le hace responder a cada… |
| `skill-distill` | backlog.json · `needs_review` | https://github.com/sybil-solutions/skill-distill | Skill de Claude Code o Codex que, tras una sesion buena, escribe otra skill para que un modelo abierto mas barato repita la tarea; lo prueba en tmux y la corrige hasta que coincida. Sin pruebas con Qwen ni con pi u opencode; requiere WSL2. |
| `wshobson-agents` | referencia.json · `reference_only` | https://github.com/wshobson/agents | Coleccion de 94 plugins (202 agentes, 185 skills, 105 comandos) para varias herramientas; para OpenCode… |
| `rust-anything` | referencia.json · `reference_only` | https://github.com/erkamyaman/rust-anything | Migra una app (CLI, servidor o libreria en TypeScript, Python, C, Go, Ruby o Java) a Rust pieza por pieza:… |
| `fast-anything` | referencia.json · `reference_only` | https://github.com/EL4CTEO/fast-anything | Hermano de rust-anything (otro autor): perfila una aplicacion en Python, Node, Ruby, Java, Go, PHP, C, C++ u… |
| `quantum-safe` | referencia.json · `reference_only` | https://github.com/DrCintas/quantum-safe | Skill que inventaria criptografia clasica en un repo y la migra a ML-KEM/ML-DSA con pruebas. No aplica al lab; se guarda como modelo de diseno de una skill (references por lenguaje, scripts de solo lectura, CI). |
| `claude-bughunter` | backlog.json · `needs_isolated_vm` | https://github.com/elementalsouls/Claude-BugHunter | 85 skills de búsqueda de vulnerabilidades web (ofensivas: solo con autorización, en VM aislada) |
| `claude-code-best-practice` | referencia.json · `reference_only` | https://github.com/shanraisshan/claude-code-best-practice | Coleccion de lecturas y 84 consejos sobre Claude Code (skills, hooks, MCP, contexto). No se instala; todo es de Claude Code y son opiniones citadas. De ahi salen cuatro consejos de contexto, anotados en el lab. |
| `open-capture` | backlog.json · `needs_review` | https://github.com/Shubhamsaboo/awesome-llm-apps/tree/main/plugins/open-capture | Plugin MCP y skills que graba la pantalla y arma un video de demostracion de un cambio de interfaz con un guion JSON y ffmpeg. No es un editor general; sin probar en Windows. Util como diseno para la linea de video. |
| `obsidian-skills` | referencia.json · `reference_only` | https://github.com/obsidianmd/obsidian-skills | Siete skills oficiales de Obsidian (Markdown, Bases, JSON Canvas, CLI, sincronizacion, defuddle y knap) que ensenan el formato propio al agente. Solo aporta si se usa Obsidian; de ahi salio defuddle. |
| `ui-ux-pro-max` | referencia.json · `reference_only` | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | Skill de diseno de interfaces: tablas CSV locales con un buscador en Python (estilos, paletas, tipografias, pautas, 23 tecnologias). Sin prueba de que mejore el resultado; el plugin instala siete skills. Se reevalua al construir una interfaz. MIT, 2.15.0. |
