"""Agente de soporte de Lumbre con un bucle agéntico escrito a mano.

Uso: python agente.py "mensaje del cliente"
Necesita la variable de entorno ANTHROPIC_API_KEY.
"""
import json
import sys

import anthropic

from herramientas import TOOLS, ejecutar

MODELO = "claude-opus-5-5"
MAX_VUELTAS = 3

SYSTEM = """Eres el asistente de soporte de Lumbre, una tienda online de menaje. Respondes de tú, en español y en pocas frases.
Normas de Lumbre:
- Antes de consultar o tocar un pedido, verifica la identidad del cliente con get_customer a partir de su correo.
- Las devoluciones se aceptan dentro de los 30 días desde la entrega.
- Puedes tramitar reembolsos de hasta 500 euros. Por encima, pasa el caso a una persona con escalate_to_human."""

client = anthropic.Anthropic()


def atender(mensaje):
    messages = [{"role": "user", "content": mensaje}]

    for vuelta in range(MAX_VUELTAS):
        response = client.messages.create(
            model=MODELO,
            max_tokens=4000,
            system=SYSTEM,
            tools=TOOLS,
            messages=messages,
        )

        # Si Claude ha escrito texto, damos la tarea por terminada.
        textos = [b.text for b in response.content if b.type == "text"]
        if textos:
            return "\n".join(textos)

        messages.append({"role": "assistant", "content": response.content})
        resultados = []
        for bloque in response.content:
            if bloque.type == "tool_use":
                print(f"  -> {bloque.name}({json.dumps(bloque.input, ensure_ascii=False)})")
                contenido, es_error = ejecutar(bloque.name, bloque.input)
                resultados.append({"type": "tool_result", "tool_use_id": bloque.id,
                                   "content": contenido, "is_error": es_error})
        messages.append({"role": "user", "content": resultados})

    return "(El agente no ha terminado)"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Uso: python agente.py "mensaje del cliente"')
    print("\nRespuesta del agente:\n" + atender(sys.argv[1]))
