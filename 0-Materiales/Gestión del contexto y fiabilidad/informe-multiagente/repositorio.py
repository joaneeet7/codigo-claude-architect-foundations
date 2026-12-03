"""Repositorio documental de Brújula, una consultora (simulado para la práctica).

No modifiques este archivo: simula la infraestructura, con sus fallos.
- buscar_documentos(subtema) devuelve los documentos de un subtema. Una lista vacía
  significa que la búsqueda ha funcionado y no hay nada publicado.
- cargar_documento(nombre) devuelve el texto de un documento. Lanza
  RepositorioNoResponde si el servidor que lo guarda no contesta.
"""
from pathlib import Path

CARPETA = Path(__file__).parent / "fuentes"

INDICE = {
    "costes de reparto": ["informe_meridia_ultima_milla", "estudio_upl_piloto_reparto"],
    "robots en almacenes": ["observatorio_almacenes_2023", "observatorio_almacenes_2025"],
    "previsión de la demanda": ["encuesta_aetl_2025", "instituto_retail_prevision"],
    "reparto con drones en zonas rurales": [],
}

# Simulación de un fallo: este documento está en un servidor que hoy no responde.
NO_DISPONIBLES = {"instituto_retail_prevision"}


class RepositorioNoResponde(Exception):
    """El repositorio no ha respondido a tiempo."""


def buscar_documentos(subtema):
    return list(INDICE.get(subtema, []))


def cargar_documento(nombre):
    if nombre in NO_DISPONIBLES:
        raise RepositorioNoResponde(f"Timeout de 10 s al pedir «{nombre}»")
    return (CARPETA / f"{nombre}.txt").read_text(encoding="utf-8")
