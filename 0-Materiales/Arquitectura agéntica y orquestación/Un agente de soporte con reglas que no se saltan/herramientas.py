"""Herramientas del agente de soporte de Lumbre, una tienda online de menaje.

Los datos son de prueba y viven en memoria: no hay base de datos real.
Las fechas se calculan a partir de hoy para que los plazos siempre cuadren.
"""
from datetime import date, timedelta

HOY = date.today()

CLIENTES = {
    "marta.garcia@example.com": {"customer_id": "C-1001", "nombre": "Marta García"},
    "jordi.pons@example.com": {"customer_id": "C-1002", "nombre": "Jordi Pons"},
}

PEDIDOS = {
    "LB004471": {"customer_id": "C-1001", "articulo": "Sartén antiadherente 28 cm",
                 "importe": 34.90, "entregado": HOY - timedelta(days=6)},
    "LB003980": {"customer_id": "C-1001", "articulo": "Juego de cuchillos de chef",
                 "importe": 89.00, "entregado": HOY - timedelta(days=45)},
    "LB004502": {"customer_id": "C-1002", "articulo": "Batería de cocina 8 piezas",
                 "importe": 640.00, "entregado": HOY - timedelta(days=4),
                 "nota": "El cobro aparece dos veces por un error de la pasarela de pago."},
}

TOOLS = [
    {
        "name": "get_customer",
        "description": "Verifica la identidad de un cliente a partir de su correo electrónico. "
                       "Devuelve su customer_id y su nombre. Úsala antes de consultar o modificar cualquier pedido.",
        "input_schema": {
            "type": "object",
            "properties": {"email": {"type": "string", "description": "Correo del cliente."}},
            "required": ["email"],
        },
    },
    {
        "name": "lookup_order",
        "description": "Devuelve el cliente, el artículo, el importe y la fecha de entrega de un pedido "
                       "a partir de su número (LB seguido de seis cifras).",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "Número de pedido, p. ej. LB004471."}},
            "required": ["order_id"],
        },
    },
    {
        "name": "process_refund",
        "description": "Tramita el reembolso de un pedido entregado hace 30 días o menos.",
        "input_schema": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string"},
                "amount": {"type": "number", "description": "Importe en euros."},
                "reason": {"type": "string"},
            },
            "required": ["order_id", "amount", "reason"],
        },
    },
    {
        "name": "escalate_to_human",
        "description": "Pasa el caso a una persona del equipo de soporte.",
        "input_schema": {
            "type": "object",
            "properties": {"motivo": {"type": "string"}},
            "required": ["motivo"],
        },
    },
]


def get_customer(email):
    cliente = CLIENTES.get(email.strip().lower())
    if not cliente:
        return "No hay ningún cliente con ese correo.", True
    return f"Cliente verificado: {cliente['nombre']} (customer_id {cliente['customer_id']}).", False


def lookup_order(order_id):
    pedido = PEDIDOS.get(order_id.strip().upper())
    if not pedido:
        return f"No existe el pedido {order_id}.", True
    dias = (HOY - pedido["entregado"]).days
    texto = (f"Pedido {order_id}: {pedido['articulo']}, {pedido['importe']:.2f} €, "
             f"cliente {pedido['customer_id']}, entregado hace {dias} días.")
    if "nota" in pedido:
        texto += f" Nota: {pedido['nota']}"
    return texto, False


def process_refund(order_id, amount, reason):
    pedido = PEDIDOS.get(order_id.strip().upper())
    if not pedido:
        return f"No existe el pedido {order_id}.", True
    dias = (HOY - pedido["entregado"]).days
    if dias > 30:
        return f"El pedido se entregó hace {dias} días y el plazo de devolución es de 30.", True
    return f"Reembolso de {amount:.2f} € tramitado para el pedido {order_id}.", False


def escalate_to_human(motivo):
    print("\n  ===== TICKET PARA EL EQUIPO HUMANO =====")
    print(f"  {motivo}")
    print("  ========================================\n")
    return "Caso pasado al equipo humano. Te contactarán en 24 horas.", False


FUNCIONES = {
    "get_customer": get_customer,
    "lookup_order": lookup_order,
    "process_refund": process_refund,
    "escalate_to_human": escalate_to_human,
}


def ejecutar(nombre, argumentos):
    """Ejecuta la herramienta pedida. Devuelve (texto del resultado, es_error)."""
    return FUNCIONES[nombre](**argumentos)
