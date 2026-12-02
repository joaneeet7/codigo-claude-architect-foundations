import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import { Cart, cartTotalCents } from "./Cart";

const items = [
  { id: "1", name: "Sartén 28 cm", priceCents: 3490, qty: 1 },
  { id: "2", name: "Paño de cocina", priceCents: 450, qty: 2 },
];

describe("Cart", () => {
  it("debería sumar el total en céntimos", () => {
    expect(cartTotalCents(items)).toBe(4390);
  });

  it("debería mostrar el total en euros", () => {
    render(<Cart items={items} />);
    expect(screen.getByText("Total: 43.90 €")).toBeTruthy();
  });
});
