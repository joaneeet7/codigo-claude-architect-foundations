type Item = { id: string; name: string; priceCents: number; qty: number };

export function cartTotalCents(items: Item[]): number {
  return items.reduce((sum, i) => sum + i.priceCents * i.qty, 0);
}

export function Cart({ items }: { items: Item[] }) {
  const total = cartTotalCents(items);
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
