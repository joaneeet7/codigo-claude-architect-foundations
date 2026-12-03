import { z } from "zod";
import { apiError } from "./errors";

const RefundRequest = z.object({
  orderId: z.string().regex(/^LB\d{6}$/),
  amountCents: z.number().int().positive(),
});

const LIMITE_CENTIMOS = 50_000; // 500 €

/** Calcula el importe a reembolsar, en céntimos, sobre el precio pagado (con descuento). */
export function refundAmountCents(paidCents: number, items: number, returned: number): number {
  return Math.round((paidCents / items) * returned);
}

export function validateRefund(input: unknown) {
  const parsed = RefundRequest.safeParse(input);
  if (!parsed.success) return apiError("INVALID_REFUND", "La solicitud de reembolso no es válida.");
  if (parsed.data.amountCents > LIMITE_CENTIMOS) {
    return apiError("NEEDS_APPROVAL", "Los reembolsos de más de 500 € los aprueba una persona.", 403);
  }
  return { status: 200, body: parsed.data };
}
