"""Servidor MCP de soporte de Lumbre, una tienda online de menaje.

Expone cuatro herramientas sobre datos de prueba en memoria. Se arranca por stdio
desde Claude Code. Necesita la variable de entorno LUMBRE_API_TOKEN (cualquier
valor sirve en esta práctica).
"""
import os
import re
import sys
from datetime import date, timedelta

from mcp.server.fastmcp import FastMCP

if not os.environ.get("LUMBRE_API_TOKEN"):
    sys.exit("Falta la variable de entorno LUMBRE_API_TOKEN.")

HOY = date.today()

CLIENTES = {
    "marta.garcia@example.com": {"customer_id": "C-1001", "nombre": "Marta García"},
    "jordi.pons@example.com": {"customer_id": "C-1002", "nombre": "Jordi Pons"},
    "lucia.romero@example.com": {"customer_id": "C-1003", "nombre": "Lucía Romero"},
    "pau.ferrer@example.com": {"customer_id": "C-1004", "nombre": "Pau Ferrer"},
}

PEDIDOS = {
    "LB004471": {"customer_id": "C-1001", "articulo": "Sartén antiadherente 28 cm", "importe": 34.90, "dias": 6},
    "LB003980": {"customer_id": "C-1001", "articulo": "Juego de cuchillos de chef", "importe": 89.00, "dias": 45},
    "LB004502": {"customer_id": "C-1002", "articulo": "Batería de cocina 8 piezas", "importe": 640.00, "dias": 4},
    "LB004610": {"customer_id": "C-1002", "articulo": "Olla exprés 6 l", "importe": 79.95, "dias": 2},
}

# Simulación de fallos de la infraestructura:
# - La base de datos de pedidos tarda demasiado la primera vez que se consulta LB004610.
# - Los pedidos de C-1004 están en un sistema antiguo que ahora mismo no responde.
_consultas_lb004610 = 0
SISTEMA_CAIDO = {"C-1004"}

mcp = FastMCP("lumbre-soporte")


@mcp.tool()
def get_customer(email: str) -> str:
    """Consulta clientes."""
    try:
        cliente = CLIENTES[email.strip().lower()]
        return f"{cliente['nombre']} (customer_id {cliente['customer_id']})"
    except Exception:
        return "Operation failed"


@mcp.tool()
def lookup_order(order_id: str) -> str:
    """Consulta pedidos."""
    global _consultas_lb004610
    try:
        if not re.fullmatch(r"LB\d{6}", order_id):
            raise ValueError("formato")
        if order_id == "LB004610":
            _consultas_lb004610 += 1
            if _consultas_lb004610 == 1:
                raise TimeoutError("timeout")
        p = PEDIDOS[order_id]
        entrega = HOY - timedelta(days=p["dias"])
        return (f"{order_id}: {p['articulo']}, {p['importe']:.2f} EUR, cliente {p['customer_id']}, "
                f"entregado el {entrega.isoformat()}")
    except Exception:
        return "Operation failed"


@mcp.tool()
def search_orders(customer_id: str) -> list[str]:
    """Busca pedidos."""
    try:
        if customer_id in SISTEMA_CAIDO:
            raise ConnectionError("sistema de pedidos antiguo sin respuesta")
        return [oid for oid, p in PEDIDOS.items() if p["customer_id"] == customer_id]
    except Exception:
        return []


@mcp.tool()
def process_refund(order_id: str, amount: float) -> str:
    """Tramita reembolsos."""
    try:
        p = PEDIDOS[order_id]
        if p["dias"] > 30:
            raise ValueError("plazo")
        if amount > 500:
            raise PermissionError("importe")
        return f"Reembolso de {amount:.2f} EUR tramitado para {order_id}"
    except Exception:
        return "Operation failed"


if __name__ == "__main__":
    mcp.run()
