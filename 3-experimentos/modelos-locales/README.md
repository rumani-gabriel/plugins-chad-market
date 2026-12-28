# Modelos locales investigados

**Este archivo se genera; no se edita a mano.** La fuente es `models.json` (en esta carpeta). Para actualizarlo despues de agregar o cambiar un modelo: `python -I 3-experimentos/modelos-locales/generar-readme.py`.

Hay **28 modelos** anotados para el laboratorio (Windows, NVIDIA RTX 3060, 12 GB de VRAM). Para saber si un modelo ya se miro, buscar su nombre en esta pagina (Ctrl+F): si esta, el detalle completo (que dice la ficha, que falta verificar, que probar) esta en su entrada de `models.json`.

Resumen: **15** para probar, **10** por investigar, **3** descartados.

**Como leer la tabla.** *Peso est.* son los GB de los parametros en BF16 (parametros × 2 bytes) segun la ficha del modelo: es una **estimacion, no esta medida en la 3060**, no cuenta activaciones ni contexto, y no refleja una cuantizacion ni que un MoE tenga los expertos en la RAM. "—" quiere decir que no hay cifra. Medir siempre con `nvidia-smi`. La VRAM es una sola y se comparte entre el modelo de lenguaje, la voz y cualquier otro que se cargue a la vez.

Estados: **para probar** (`to_test`): los datos publicados dicen que entra y sirve; falta correrlo en el lab y medir; **por investigar** (`to_research`): hay una pista interesante pero faltan datos (formatos, memoria real, licencia o calidad en el idioma que se necesita); **descartados** (`not_for_lab`): investigado y descartado para el lab (el motivo esta en la entrada).

## Para probar (15)

| Modelo | Tipo | Peso est. (GB) | Licencia | Revisado |
|---|---|---:|---|---|
| [LFM3-Audio-2B](https://huggingface.co/LiquidAI/LFM3-Audio-2B) | audio | 4 | LFM (tope de ingresos) | 2026-10-30 |
| [LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B) | texto | 3.5 | LFM (tope de ingresos) | 2026-10-30 |
| [baidu/Unlimited-OCR](https://huggingface.co/baidu/Unlimited-OCR) | vision / multimodal | 6.7 | MIT | 2026-10-30 |
| [Qwen3-30B-A3B (GGUF oficial Q4_K_M)](https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF) | texto | 18.6 | Apache-2.0 | 2026-11-02 |
| [gpt-oss-20b (GGUF MXFP4)](https://huggingface.co/ggml-org/gpt-oss-20b-GGUF) | texto | 12.1 | Apache-2.0 | 2026-11-02 |
| [Qwen3-Coder-Next (GGUF oficial)](https://huggingface.co/Qwen/Qwen3-Coder-Next-GGUF) | texto | 159.3 | Apache-2.0 | 2026-11-11 |
| [Qwen3.6-35B-A3B](https://huggingface.co/Qwen/Qwen3.6-35B-A3B) | texto | 71.9 | Apache-2.0 | 2026-11-11 |
| [Qwen3.5-9B (base para afinar)](https://huggingface.co/Qwen/Qwen3.5-9B) | texto | 19.3 | Apache-2.0 | 2026-11-16 |
| [JevK5 (modelo de decision, 4B y 9B)](https://huggingface.co/alibiserikbay/JevK5) | texto | 3.1 | Apache-2.0 | 2026-11-19 |
| [SmolVLM2 (256M, 500M y 2.2B) - video e imagen](https://huggingface.co/HuggingFaceTB/SmolVLM2-256M-Video-Instruct) | vision / multimodal | 0.3 | Apache-2.0 | 2026-11-19 |
| [Haru-4B](https://huggingface.co/higurashi-ai/Haru-4B) | voz a voz | — | Apache-2.0 | 2026-12-03 |
| [VoxCPM2 (2B)](https://github.com/OpenBMB/VoxCPM) | texto a voz | 4.6 | Apache-2.0 | 2026-12-17 |
| [Muse Glimmer 1.5 (30B, denso)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B) | vision / multimodal | 59.6 | Apache-2.0 | 2026-12-21 |
| [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | vision / multimodal | 113.6 | Apache-2.0 | 2026-12-28 |
| [Adaptadores de arnes para Qwen4-35B-A3B (Pi, OpenCode, DeepSeek Harness)](https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted) | texto | 113.6 | Apache-2.0 | 2026-12-28 |

## Por investigar (10)

| Modelo | Tipo | Peso est. (GB) | Licencia | Revisado |
|---|---|---:|---|---|
| [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B) | vision / multimodal | 4.3 | LFM (tope de ingresos) | 2026-10-30 |
| [LFM3-VL-2B y d1-Omni-2B](https://huggingface.co/collections/LiquidAI/lfm3) | vision / multimodal | — | LFM (tope de ingresos) | 2026-10-30 |
| [Modelos MoE medianos (candidatos para el motor FreeToken)](https://github.com/FlashML-org/FreeToken/blob/main/docs/models.md) | texto | — | — | 2026-11-02 |
| [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) | vision / multimodal | 55.6 | Apache-2.0 | 2026-11-11 |
| [Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) | texto | 360 | Qwen Community | 2026-11-16 |
| [Qwen3-14B (base para afinar)](https://huggingface.co/Qwen/Qwen3-14B) | texto | 29.5 | Apache-2.0 | 2026-11-16 |
| [Pipecat Voice Reader (rc6)](https://huggingface.co/pipecat-ai/voice-reader) | audio | — | BSD-2-Clause | 2026-11-19 |
| [PersonaPlex-7B](https://github.com/NVIDIA/personaplex) | voz a voz | — | codigo MIT, pesos NVIDIA | 2026-11-27 |
| [Higgs TTS 3 (4B)](https://huggingface.co/bosonai/higgs-tts-3-4b) | texto a voz | — | no comercial | 2026-12-03 |
| [Qwen4-35B-A3B Fable-5 Coding Distilled (ajuste fino de terceros)](https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF) | texto | 71.8 | Apache-2.0 | 2026-12-22 |

## Descartados (3)

| Modelo | Tipo | Peso est. (GB) | Licencia | Revisado |
|---|---|---:|---|---|
| [NanoI1-155M (Base e Instruct)](https://huggingface.co/KiteFishAI/NanoI1-155M-Instruct) | texto | — | Apache-2.0 | 2026-11-19 |
| [Verba-TTS-Indic-Zero](https://suryatk.in/verba-tts) | texto a voz | — | sin licencia publicada | 2026-11-19 |
| [Amazon Ergo](https://huggingface.co/Amazon-FMR/Ergo) | texto | — | propia (Amazon) | 2026-12-03 |

## Modelos que viven dentro de otras entradas

Estos modelos vienen incluidos en una herramienta y **no tienen entrada propia** en `models.json`. Si alguno interesa por si mismo, agregarlo alli. Esta lista se escribe a mano en `generar-readme.py`.

| Herramienta | Donde esta | Modelos que trae |
|---|---|---|
| `voicebox` | `backlog.json` | 8 motores de texto a voz (Qwen3-TTS, Chatterbox, Kokoro, LuxTTS y otros, 23 idiomas), Whisper para dictado y un Qwen3 local de 0,6, 1,7 o 4 B |
| `kittentts` | `3-experimentos/voz/kittentts` | KittenTTS 2 (47 voces, clonado con 5 a 30 s de audio); el modelo por defecto pesa ~1 GB |
| `voicestudio` | `3-experimentos/voz/voicestudio` | un modelo de voz por defecto con pesos CC-BY-NC (no comercial) y otros motores con terminos propios; su nombre no esta anotado en la receta |
| `slopus` | `backlog.json` | modelos de imagen, video y musica (Fibo 2.0 y YuE2 con CC BY-NC 4.0, MiniMax H3, MiniMax Music3 con Apache-2.0) |
| `rag-anything` | `backlog.json` | faster-whisper para el audio y un modelo de vision para describir fotogramas |
| `hf-speech-to-speech` | `backlog.json` | cadena de voz con piezas intercambiables: deteccion de voz, voz a texto, un LLM y texto a voz |
