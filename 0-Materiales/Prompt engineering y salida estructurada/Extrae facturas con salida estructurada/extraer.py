"""Extracción de datos de facturas de proveedores para Nexo, una gestoría.

Uso: python extraer.py
Lee todas las facturas de la carpeta facturas/ y guarda el resultado en resultados.json.
Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
import json
from pathlib import Path

import anthropic

MODELO = "claude-haiku-5-5"
CARPETA = Path(__file__).parent / "facturas"

PROMPT = """Extrae de esta factura el proveedor, el NIF, el número de factura, la fecha, la fecha de vencimiento,
la base imponible, el IVA, el total, la forma de pago y las líneas de detalle.
Responde solo con JSON.

<factura>
{factura}
</factura>"""

client = anthropic.Anthropic()


def extraer(texto):
    response = client.messages.create(
        model=MODELO,
        max_tokens=4000,
        messages=[{"role": "user", "content": PROMPT.format(factura=texto)}],
    )
    respuesta = "".join(b.text for b in response.content if b.type == "text")
    return json.loads(respuesta)


def main():
    resultados = {}
    for archivo in sorted(CARPETA.glob("*.txt")):
        try:
            resultados[archivo.stem] = extraer(archivo.read_text(encoding="utf-8"))
            print(f"OK     {archivo.stem}")
        except json.JSONDecodeError as e:
            print(f"ERROR  {archivo.stem}: la respuesta no es un JSON válido ({e})")
    Path("resultados.json").write_text(json.dumps(resultados, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\n{len(resultados)} facturas guardadas en resultados.json")


if __name__ == "__main__":
    main()
