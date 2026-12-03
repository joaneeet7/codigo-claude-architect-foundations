type Item = { id: string; name: string; priceCents: number; qty: number };

export function cartTotalCents(items: Item[]): number {
  return items.reduce((sum, i) => sum + i.priceCents * i.qty, 0);
}

// discount: descuento del cupón que devuelve getCouponDiscount.
export function Cart({ items, discount = 0 }: { items: Item[]; discount?: number }) {
  const total = cartTotalCents(items) - discount;
  return (
    <section aria-label="Carrito">
      <ul>
        {items.map((i) => (
          <li key={i.id}>
            {i.name} × {i.qty}
          </li>
        ))}
      </ul>
      <p>Total: {(total / 100).toFixed(2)} €</p>
    </section>
  );
}
