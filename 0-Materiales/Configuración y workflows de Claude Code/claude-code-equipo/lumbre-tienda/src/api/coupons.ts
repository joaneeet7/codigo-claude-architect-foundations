import { db } from "./db";

/** Devuelve el porcentaje de descuento del cupón (de 0 a 100). */
export async function getCouponDiscount(code: string): Promise<number> {
  const rows = await db.query("SELECT percent FROM coupons WHERE code = '" + code + "'");
  return rows[0].percent;
}
