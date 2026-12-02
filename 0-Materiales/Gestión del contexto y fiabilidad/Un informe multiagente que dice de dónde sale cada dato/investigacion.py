"""Sistema de investigación de Brújula: un coordinador, un subagente de análisis por
subtema y un subagente de síntesis. Cada subagente es una llamada independiente a
la API, con su propio contexto: solo sabe lo que el coordinador le pasa en el prompt.

Uso: python investigacion.py
Escribe el informe en informe.md. Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
from pathlib import Path

import anthropic

from repositorio import buscar_documentos, cargar_documento

MODELO = "claude-opus-5-5"
ENCARGO = "el impacto de la inteligencia artificial en el sector logístico"
SUBTEMAS = [
    "costes de reparto",
    "planificación de rutas",
    "robots en almacenes",
    "previsión de la demanda",
    "reparto con drones en zonas rurales",
]

client = anthropic.Anthropic()


def preguntar(prompt):
    response = client.messages.create(model=MODELO, max_tokens=8000,
                                      messages=[{"role": "user", "content": prompt}])
    return "".join(b.text for b in response.content if b.type == "text")


def subagente_analisis(subtema):
    textos = []
    for nombre in buscar_documentos(subtema):
        try:
            textos.append(cargar_documento(nombre))
        except Exception:
            pass  # Si un documento falla, seguimos sin él.
    if not textos:
        return {"subtema": subtema, "estado": "ok", "resumen": ""}
    resumen = preguntar(f"Resume en un párrafo lo que dicen estos documentos sobre {subtema}:\n\n" + "\n\n".join(textos))
    return {"subtema": subtema, "estado": "ok", "resumen": resumen}


def subagente_sintesis(resultados):
    resumenes = "\n\n".join(r["resumen"] for r in resultados if r["resumen"])
    return preguntar(f"Escribe un informe breve para un cliente sobre {ENCARGO} a partir de estos resúmenes:\n\n{resumenes}")


def coordinador():
    resultados = []
    for subtema in SUBTEMAS:
        print(f"Analizando: {subtema}")
        resultados.append(subagente_analisis(subtema))
    print("Sintetizando el informe…")
    Path("informe.md").write_text(subagente_sintesis(resultados), encoding="utf-8")
    print("Informe guardado en informe.md")


if __name__ == "__main__":
    coordinador()
