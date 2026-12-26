import { logoUrl } from "@/lib/api";

export default function Logo({
  name,
  path,
  size = "h-14 w-14",
  text = "text-xl",
}: {
  name: string;
  path?: string | null;
  size?: string;
  text?: string;
}) {
  const src = logoUrl(path);
  if (src) {
    return (
      // eslint-disable-next-line @next/next/no-img-element
      <img
        src={src}
        alt={name}
        className={`${size} shrink-0 rounded-xl object-cover`}
      />
    );
  }
  return (
    <div
      className={`bg-brand-gradient flex ${size} shrink-0 items-center justify-center rounded-xl font-bold text-white ${text}`}
    >
      {name.charAt(0).toUpperCase()}
    </div>
  );
}