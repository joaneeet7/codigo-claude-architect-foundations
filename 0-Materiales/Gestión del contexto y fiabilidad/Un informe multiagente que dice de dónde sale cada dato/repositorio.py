"""Repositorio documental de Brújula, una consultora (simulado para la práctica).

No modifiques este archivo: simula la infraestructura, con sus fallos.
- buscar_documentos(subtema) devuelve los documentos de un subtema. Una lista vacía
  significa que la búsqueda ha funcionado y no hay nada publicado.
- cargar_documento(nombre) devuelve el texto de un documento. Puede lanzar
  RepositorioNoResponde: a veces es un fallo pasajero y a veces no.
"""
import random
import time
from pathlib import Path

CARPETA = Path(__file__).parent / "fuentes"

INDICE = {
    "costes de reparto": ["informe_meridia_ultima_milla", "estudio_upl_piloto_reparto"],
    "planificación de rutas": ["encuesta_aetl_2025", "informe_meridia_ultima_milla"],
    "robots en almacenes": ["observatorio_almacenes_2023", "observatorio_almacenes_2025"],
    "previsión de la demanda": ["instituto_retail_prevision", "encuesta_aetl_2025"],
    "reparto con drones en zonas rurales": [],
}

# Simulación de fallos:
# - observatorio_almacenes_2025: el servidor está saturado y falla en el primer intento.
# - instituto_retail_prevision: está en un servidor que hoy no responde.
_FALLOS_PASAJEROS = {"observatorio_almacenes_2025": 1}
_NO_DISPONIBLES = {"instituto_retail_prevision"}
_intentos = {}


class RepositorioNoResponde(Exception):
    """El repositorio no ha respondido a tiempo."""


def buscar_documentos(subtema):
    return list(INDICE.get(subtema, []))


def cargar_documento(nombre):
    time.sleep(random.uniform(0.1, 0.3))
    _intentos[nombre] = _intentos.get(nombre, 0) + 1
    if nombre in _NO_DISPONIBLES:
        raise RepositorioNoResponde(f"Timeout de 10 s al pedir «{nombre}»")
    if _intentos[nombre] <= _FALLOS_PASAJEROS.get(nombre, 0):
        raise RepositorioNoResponde(f"Timeout de 10 s al pedir «{nombre}»")
    return (CARPETA / f"{nombre}.txt").read_text(encoding="utf-8")
