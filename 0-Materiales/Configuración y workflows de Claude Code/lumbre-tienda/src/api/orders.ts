import { z } from "zod";
import { db } from "./db";
import { apiError } from "./errors";

const OrderId = z.string().regex(/^LB\d{6}$/);

export async function getOrder(orderId: string) {
  const parsed = OrderId.safeParse(orderId);
  if (!parsed.success) return apiError("INVALID_ORDER_ID", "El número de pedido no es válido.");
  const rows = await db.query("SELECT * FROM orders WHERE id = $1", [parsed.data]);
  if (rows.length === 0) return apiError("ORDER_NOT_FOUND", "No existe ese pedido.", 404);
  return { status: 200, body: rows[0] };
}
