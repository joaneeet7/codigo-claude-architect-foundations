type Props = { name: string; priceCents: number; rating: number };

export function ProductCard({ name, priceCents, rating }: Props) {
  return (
    <article>
      <h3>{name}</h3>
      <p>{(priceCents / 100).toFixed(2)} €</p>
      <p aria-label="Valoración">{"★".repeat(Math.round(rating))}</p>
    </article>
  );
}
