import { describe, it, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import { ProductCard } from "./ProductCard";

describe("ProductCard", () => {
  it("debería mostrar el precio en euros", () => {
    render(<ProductCard name="Olla exprés 6 l" priceCents={7995} rating={4.4} />);
    expect(screen.getByText("79.95 €")).toBeTruthy();
  });
});
