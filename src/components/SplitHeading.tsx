export default function SplitHeading({
  text,
  accent,
  as: Tag = "h2",
  className = "section-title",
}: {
  text: string;
  accent?: { text: string; className?: string };
  as?: "h1" | "h2" | "h3";
  className?: string;
}) {
  const words = text.split(" ");
  const accentWords = accent ? accent.text.split(" ") : [];
  return (
    <Tag className={`split ${className}`}>
      {words.map((w, i) => (
        <span key={`${w}-${i}`} style={{ ["--i" as string]: i }}>
          {w}
          {i < words.length - 1 || accentWords.length > 0 ? "\u00a0" : ""}
        </span>
      ))}
      {accentWords.map((w, i) => (
        <span
          key={`acc-${w}-${i}`}
          className={accent?.className || "text-emcemerald"}
          style={{ ["--i" as string]: words.length + i }}
        >
          {w}
          {i < accentWords.length - 1 ? "\u00a0" : ""}
        </span>
      ))}
    </Tag>
  );
}
