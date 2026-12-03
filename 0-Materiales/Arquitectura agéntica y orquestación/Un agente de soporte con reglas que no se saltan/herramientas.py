"""Herramientas del agente de soporte de Lumbre, una tienda online de menaje.

Los datos son de prueba y viven en memoria: no hay base de datos real.
"""

CLIENTES = {
    "marta.garcia@example.com": {"customer_id": "C-1001", "nombre": "Marta García"},
    "jordi.pons@example.com": {"customer_id": "C-1002", "nombre": "Jordi Pons"},
}

PEDIDOS = {
    "LB004471": {"customer_id": "C-1001", "articulo": "Sartén antiadherente 28 cm", "importe": 34.90},
    "LB004502": {"customer_id": "C-1002", "articulo": "Batería de cocina 8 piezas", "importe": 640.00,
                 "nota": "El cobro aparece dos veces por un error de la pasarela de pago."},
}

# Lo que Claude ve de cada herramienta: nombre, descripción y parámetros.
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
        "description": "Devuelve el cliente, el artículo y el importe de un pedido "
                       "a partir de su número (LB seguido de seis cifras).",
        "input_schema": {
            "type": "object",
            "properties": {"order_id": {"type": "string", "description": "Número de pedido, p. ej. LB004471."}},
            "required": ["order_id"],
        },
    },
    {
        "name": "process_refund",
        "description": "Tramita el reembolso de un pedido.",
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
    texto = f"Pedido {order_id}: {pedido['articulo']}, {pedido['importe']:.2f} €, cliente {pedido['customer_id']}."
    if "nota" in pedido:
        texto += f" Nota: {pedido['nota']}"
    return texto, False


def process_refund(order_id, amount, reason):
    if order_id.strip().upper() not in PEDIDOS:
        return f"No existe el pedido {order_id}.", True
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


def antes_de_ejecutar(nombre, argumentos):
    """Se ejecuta antes de cada herramienta, como un hook.

    Devuelve None para dejar pasar la llamada, o un texto con el motivo para bloquearla.
    """
    return None  # De momento no bloquea nada.


def ejecutar(nombre, argumentos):
    """Ejecuta la herramienta que pide Claude. Devuelve (texto del resultado, es_error)."""
    motivo = antes_de_ejecutar(nombre, argumentos)
    if motivo:
        return f"Llamada bloqueada: {motivo}", True
    return FUNCIONES[nombre](**argumentos)
