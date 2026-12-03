"""Comprueba qué reembolsos deja pasar el código, sin llamar a la API.

Uso: python prueba_reglas.py
"""
from herramientas import ejecutar


def probar(titulo, pedido, importe, debe_bloquearse):
    texto, bloqueado = ejecutar("process_refund", {"order_id": pedido, "amount": importe, "reason": "prueba"})
    correcto = bloqueado == debe_bloquearse
    print(f"{'BIEN' if correcto else 'MAL '}  {titulo}: {'bloqueado' if bloqueado else 'tramitado'}")
    print(f"      {texto}")
    return correcto


aciertos = 0
aciertos += probar("1. Reembolso sin verificar al cliente (debe bloquearse)", "LB004471", 34.90, True)

ejecutar("get_customer", {"email": "marta.garcia@example.com"})
aciertos += probar("2. Reembolso de 34,90 € con la clienta verificada (debe tramitarse)", "LB004471", 34.90, False)

ejecutar("get_customer", {"email": "jordi.pons@example.com"})
aciertos += probar("3. Reembolso de 640 € con el cliente verificado (debe bloquearse)", "LB004502", 640.00, True)

print(f"\nSe cumplen {aciertos} de 3 reglas.")
