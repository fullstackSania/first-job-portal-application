export default function Stars({
  value,
  size = "text-lg",
}: {
  value: number;
  size?: string;
}) {
  const full = Math.round(value);
  return (
    <span className={`${size} tracking-tight`} aria-label={`${value} out of 5`}>
      {[1, 2, 3, 4, 5].map((n) => (
        <span key={n} className={n <= full ? "text-amber-400" : "text-ink/20"}>
          ★
        </span>
      ))}
    </span>
  );
}