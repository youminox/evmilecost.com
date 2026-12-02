export default function ResponsiveImg({
  src,
  srcSmall,
  alt,
  className = "",
  sizes = "(max-width: 768px) 100vw, 800px",
  priority = false,
}: {
  src: string;
  srcSmall?: string;
  alt: string;
  className?: string;
  sizes?: string;
  priority?: boolean;
}) {
  const small = srcSmall && srcSmall !== src ? srcSmall : undefined;
  return (
    <picture className="block h-full w-full">
      {small && (
        <source
          type="image/webp"
          srcSet={`${small} 640w, ${src} 1200w`}
          sizes={sizes}
        />
      )}
      <img
        src={src}
        alt={alt}
        loading={priority ? "eager" : "lazy"}
        decoding={priority ? "sync" : "async"}
        className={className}
      />
    </picture>
  );
}
