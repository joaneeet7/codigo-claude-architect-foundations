"""Extracción de datos de facturas de proveedores para Nexo, una gestoría.

Uso: python extraer.py
Lee las facturas de la carpeta facturas/ y muestra los datos extraídos de cada una.
Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
import json
from pathlib import Path

import anthropic

MODELO = "claude-haiku-5-5"
CARPETA = Path(__file__).parent / "facturas"

PROMPT = """Extrae de esta factura el proveedor, el número de factura, la fecha, la fecha de vencimiento,
la base imponible, el IVA, el total y la forma de pago. Responde en JSON.

<factura>
{factura}
</factura>"""

client = anthropic.Anthropic()


def extraer(texto):
    """Devuelve los datos de una factura como un diccionario."""
    response = client.messages.create(
        model=MODELO,
        max_tokens=2000,
        messages=[{"role": "user", "content": PROMPT.format(factura=texto)}],
    )
    respuesta = "".join(b.text for b in response.content if b.type == "text")
    return json.loads(respuesta)


def main():
    for archivo in sorted(CARPETA.glob("*.txt")):
        try:
            datos = extraer(archivo.read_text(encoding="utf-8"))
            print(f"\n{archivo.stem}")
            for campo, valor in datos.items():
                print(f"  {campo}: {valor}")
        except json.JSONDecodeError:
            print(f"\n{archivo.stem}\n  ERROR: la respuesta no es un JSON válido")


if __name__ == "__main__":
    main()
