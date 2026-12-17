"""Genera README.md (la tabla legible de modelos) a partir de models.json.

Uso, desde la raiz del repositorio:
    python -I 3-experimentos/modelos-locales/generar-readme.py

Solo lee models.json y escribe README.md en esta carpeta. No usa red.
Hay que correrlo cada vez que se agrega o cambia un modelo en models.json.
"""
import json
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
ORDEN_ESTADO = ["to_test", "to_research", "not_for_lab"]
ETIQUETA_ESTADO = {
    "to_test": "para probar",
    "to_research": "por investigar",
    "not_for_lab": "descartados",
}

# Motores que viven DENTRO de otra herramienta y no tienen entrada propia en models.json.
# Es texto a mano: se actualiza cuando cambia la herramienta que los contiene.
MOTORES_EN_OTRAS_ENTRADAS = [
    ("voicebox", "`backlog.json`", "8 motores de texto a voz (Qwen3-TTS, Chatterbox, Kokoro, LuxTTS y otros, 23 idiomas), Whisper para dictado y un Qwen3 local de 0,6, 1,7 o 4 B"),
    ("kittentts", "`3-experimentos/voz/kittentts`", "KittenTTS 2 (47 voces, clonado con 5 a 30 s de audio); el modelo por defecto pesa ~1 GB"),
    ("voicestudio", "`3-experimentos/voz/voicestudio`", "un modelo de voz por defecto con pesos CC-BY-NC (no comercial) y otros motores con terminos propios; su nombre no esta anotado en la receta"),
    ("slopus", "`backlog.json`", "modelos de imagen, video y musica (Fibo 2.0 y YuE2 con CC BY-NC 4.0, MiniMax H3, MiniMax Music3 con Apache-2.0)"),
    ("rag-anything", "`backlog.json`", "faster-whisper para el audio y un modelo de vision para describir fotogramas"),
    ("hf-speech-to-speech", "`backlog.json`", "cadena de voz con piezas intercambiables: deteccion de voz, voz a texto, un LLM y texto a voz"),
]


def tipo(modalidad):
    m = modalidad.lower()
    if "voz a voz" in m:
        return "voz a voz"
    if "texto a voz" in m:
        return "texto a voz"
    if m.startswith("audio"):
        return "audio"
    if m.startswith("texto (") or m == "texto" or m.startswith("texto de entrada"):
        return "texto"
    if "imagen" in m or "video" in m:
        return "vision / multimodal"
    if m.startswith("texto"):
        return "texto"
    return modalidad.split(";")[0][:30]


def licencia_corta(e):
    lic = (e.get("verified", {}).get("license") or "").strip()
    l = lic.lower()
    if not lic:
        return "—"
    if l.startswith("no encontrada"):
        return "sin licencia publicada"
    if "no comercial" in l or "non-commercial" in l:
        return "no comercial"
    if l.startswith("codigo mit") and "pesos" in l:
        return "codigo MIT, pesos NVIDIA"
    if l.startswith("lfm"):
        return "LFM (tope de ingresos)"
    if l.startswith("qwen community"):
        return "Qwen Community"
    if l.startswith("amazon"):
        return "propia (Amazon)"
    for spdx in ("Apache-2.0", "MIT", "BSD-2-Clause"):
        if lic.startswith(spdx):
            return spdx
    return lic.split("(")[0].split(";")[0].strip()[:34]


def peso(e):
    v = e.get("estimate_weights_gb")
    return "—" if v is None else f"{v:g}"


def enlace(e):
    repo = (e.get("repo") or "").split(" ")[0]
    nombre = e["name"].replace("|", "/")
    return f"[{nombre}]({repo})" if repo.startswith("http") else nombre


def main():
    d = json.loads((AQUI / "models.json").read_text(encoding="utf-8"))
    entradas = d["entries"]
    por_estado = {s: [e for e in entradas if e["status"] == s] for s in ORDEN_ESTADO}
    desconocidos = [e["name"] for e in entradas if e["status"] not in ORDEN_ESTADO]
    if desconocidos:
        raise SystemExit(f"estado no reconocido en: {desconocidos}")

    out = []
    out.append("# Modelos locales investigados\n")
    out.append("**Este archivo se genera; no se edita a mano.** La fuente es `models.json` (en esta carpeta). "
               "Para actualizarlo despues de agregar o cambiar un modelo: `python -I 3-experimentos/modelos-locales/generar-readme.py`.\n")
    out.append(f"Hay **{len(entradas)} modelos** anotados para el laboratorio ({d['lab']['os']}, {d['lab']['gpu']}). "
               "Para saber si un modelo ya se miro, buscar su nombre en esta pagina (Ctrl+F): si esta, el detalle completo "
               "(que dice la ficha, que falta verificar, que probar) esta en su entrada de `models.json`.\n")
    out.append("Resumen: " + ", ".join(f"**{len(por_estado[s])}** {ETIQUETA_ESTADO[s]}" for s in ORDEN_ESTADO) + ".\n")
    out.append("**Como leer la tabla.** *Peso est.* son los GB de los parametros en BF16 (parametros × 2 bytes) segun la ficha del modelo: "
               "es una **estimacion, no esta medida en la 3060**, no cuenta activaciones ni contexto, y no refleja una cuantizacion ni que un MoE "
               "tenga los expertos en la RAM. \"—\" quiere decir que no hay cifra. Medir siempre con `nvidia-smi`. "
               "La VRAM es una sola y se comparte entre el modelo de lenguaje, la voz y cualquier otro que se cargue a la vez.\n")
    out.append("Estados: " + "; ".join(f"**{ETIQUETA_ESTADO[k]}** (`{k}`): {v}" for k, v in d["status_values"].items()) + ".\n")

    for s in ORDEN_ESTADO:
        out.append(f"## {ETIQUETA_ESTADO[s].capitalize()} ({len(por_estado[s])})\n")
        out.append("| Modelo | Tipo | Peso est. (GB) | Licencia | Revisado |")
        out.append("|---|---|---:|---|---|")
        for e in por_estado[s]:
            out.append(f"| {enlace(e)} | {tipo(e['modality'])} | {peso(e)} | {licencia_corta(e)} | {e.get('verified', {}).get('checked_at', '—')} |")
        out.append("")

    out.append("## Modelos que viven dentro de otras entradas\n")
    out.append("Estos modelos vienen incluidos en una herramienta y **no tienen entrada propia** en `models.json`. "
               "Si alguno interesa por si mismo, agregarlo alli. Esta lista se escribe a mano en `generar-readme.py`.\n")
    out.append("| Herramienta | Donde esta | Modelos que trae |")
    out.append("|---|---|---|")
    for nombre, donde, que in MOTORES_EN_OTRAS_ENTRADAS:
        out.append(f"| `{nombre}` | {donde} | {que} |")
    out.append("")

    texto = "\n".join(out)
    (AQUI / "README.md").write_text(texto, encoding="utf-8", newline="\n")
    print(f"README.md escrito: {len(entradas)} modelos, {len(texto.splitlines())} lineas")


if __name__ == "__main__":
    main()
