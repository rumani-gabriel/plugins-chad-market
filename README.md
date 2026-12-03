# plugins-chad-market

Repositorio de un laboratorio de agentes locales (OpenCode o Pi sobre modelos Qwen) en una máquina Windows con NVIDIA RTX 3060 de 12 GB, 64 GB de RAM y Ryzen 9. Lo leen sobre todo **agentes**: la estructura dice qué hay, dónde buscarlo y para qué sirve.

Si sos un agente y llegás por primera vez: **[`INICIO.md`](INICIO.md)**.

## Las tres capas
| Capa | Qué va | Ejemplos |
|---|---|---|
| [`1-skills-plugins/`](1-skills-plugins/README.md) | Listo para que un agente lo instale y use: plugins, skills sueltas, planos para armar nuevas, y la lista de colecciones de skills de terceros | `lean-code`, `fast-grep`, `graph-explorer`, `harness-creator` |
| [`2-proyectos/`](2-proyectos/README.md) | Herramientas más robustas que un plugin: programas, servidores MCP o librerías a los que un agente se conecta, cada una con receta | `rea`, `cocoindex`, `open-code-review`, `opensandbox`, `keenable-search` |
| [`3-experimentos/`](3-experimentos/README.md) | Pruebas personales del lab: modelos locales, servirlos y afinarlos, voz, video, arneses para comparar | `models.json`, `llama-cpp`, `unsloth`, `pi`, `voicestudio`, `kittentts`, `concat` |

Cada capa tiene un README con qué entra, qué no, y la lista de lo que hay (propio y de terceros).

## Lo que cruza las tres capas (en la raíz)
| Archivo o carpeta | Para qué |
|---|---|
| [`catalog.json`](catalog.json) | Índice de lo que **ya se puede tomar**: cada entrada con `kind`, `capa`, `path` y `verified` (`executed`, `discovery` o `docs`) |
| [`backlog.json`](backlog.json) | Pendientes: herramientas a probar, con `capa` y qué prueba las promueve |
| [`referencia.json`](referencia.json) | Referencias y descartes, con el motivo; no se prueban |
| [`knowledge/`](knowledge/README.md) | Notas de criterio y estrategia (contexto, RAG, sandbox, servir modelos); índice en `knowledge/INDEX.json` |
| [`resultados/`](resultados/README.md) | Lo medido de verdad en la máquina del lab |
| [`AGENTS.md`](AGENTS.md) | Cómo tomar un plugin o una receta, y las reglas |
| `install.py` | Instala plugins de la capa 1 en un proyecto de OpenCode |

## Instalar un plugin
Requiere Python 3 (solo stdlib).

```bash
python install.py all --project /ruta/a/tu/proyecto     # o --global
opencode debug skill                                    # verificar
```

## Probado con
OpenCode 1.18.33 en Windows: instalación limpia e idempotente de los 4 plugins, y descubrimiento por `opencode debug skill` / `opencode debug config`. `fast-grep` y `harness-creator` se ejecutaron de punta a punta. Las recetas de las capas 2 y 3 están armadas desde la documentación de cada proyecto y no se ejecutaron.
