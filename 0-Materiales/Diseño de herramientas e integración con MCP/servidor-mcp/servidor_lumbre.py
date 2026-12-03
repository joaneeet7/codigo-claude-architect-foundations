"""Servidor MCP de soporte de Lumbre, una tienda online de menaje.

Expone tres herramientas sobre datos de prueba en memoria. Claude Code lo arranca
a partir de .mcp.json. Necesita la variable de entorno LUMBRE_API_TOKEN (cualquier
valor sirve en esta práctica).
"""
import os
import sys

from mcp.server.mcpserver import MCPServer

if not os.environ.get("LUMBRE_API_TOKEN"):
    sys.exit("Falta la variable de entorno LUMBRE_API_TOKEN.")

PEDIDOS = {
    "LB004471": {"cliente": "C-1001", "articulo": "Sartén antiadherente 28 cm", "importe": 34.90, "dias_desde_entrega": 6},
    "LB003980": {"cliente": "C-1001", "articulo": "Juego de cuchillos de chef", "importe": 89.00, "dias_desde_entrega": 45},
    "LB004502": {"cliente": "C-1002", "articulo": "Batería de cocina 8 piezas", "importe": 640.00, "dias_desde_entrega": 4},
}
# El cliente C-1003 existe y no tiene pedidos.
# Los pedidos del cliente C-1004 están en un sistema antiguo que hoy no responde.
SISTEMA_CAIDO = {"C-1004"}

mcp = MCPServer("lumbre-soporte")


@mcp.tool()
def lookup_order(id: str) -> str:
    """Consulta pedidos."""
    try:
        p = PEDIDOS[id]
        return (f"{id}: {p['articulo']}, {p['importe']:.2f} EUR, cliente {p['cliente']}, "
                f"entregado hace {p['dias_desde_entrega']} días")
    except Exception:
        return "Operation failed"


@mcp.tool()
def search_orders(id: str) -> list[str]:
    """Busca pedidos."""
    try:
        if id in SISTEMA_CAIDO:
            raise ConnectionError("el sistema de pedidos antiguo no responde")
        return [numero for numero, p in PEDIDOS.items() if p["cliente"] == id]
    except Exception:
        return []


@mcp.tool()
def process_refund(order_id: str, amount: float) -> str:
    """Tramita reembolsos."""
    try:
        p = PEDIDOS[order_id]
        if p["dias_desde_entrega"] > 30:
            raise ValueError("fuera del plazo de devolución de 30 días")
        return f"Reembolso de {amount:.2f} EUR tramitado para {order_id}"
    except Exception:
        return "Operation failed"


if __name__ == "__main__":
    mcp.run()
