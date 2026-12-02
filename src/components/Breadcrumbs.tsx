import Link from "next/link";
import { SITE_URL, safeHref } from "@/lib/content";

export function JsonLd({ data }: { data: Record<string, unknown> }) {
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(data) }}
    />
  );
}

export default function Breadcrumbs({
  items,
}: {
  items: { name: string; href: string }[];
}) {
  const all = [{ name: "Home", href: "/" }, ...items];
  const ld = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: all.map((it, idx) => ({
      "@type": "ListItem",
      position: idx + 1,
      name: it.name,
      item: `${SITE_URL}${safeHref(it.href)}`,
    })),
  };

  return (
    <>
      <JsonLd data={ld} />
      <nav aria-label="Breadcrumb" className="text-xs sm:text-sm text-[var(--muted)]">
        <ol className="flex flex-wrap items-center gap-1.5">
          {all.map((it, i) => {
            const last = i === all.length - 1;
            return (
              <li key={it.href} className="flex items-center gap-1.5">
                {i > 0 && <span aria-hidden>/</span>}
                {last ? (
                  <span className="font-semibold text-emcink line-clamp-1">
                    {it.name}
                  </span>
                ) : (
                  <Link href={safeHref(it.href)} className="hover:text-emccyan">
                    {it.name}
                  </Link>
                )}
              </li>
            );
          })}
        </ol>
      </nav>
    </>
  );
}
