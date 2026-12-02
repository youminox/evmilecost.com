import Link from "next/link";
import ResponsiveImg from "./ResponsiveImg";
import type { Article } from "@/lib/content";
import { safeHref } from "@/lib/content";

export default function ArticleCard({ a }: { a: Article }) {
  return (
    <Link
      href={safeHref(a.path)}
      className="card spot group flex flex-col overflow-hidden"
    >
      <div className="relative aspect-[16/10] w-full overflow-hidden bg-slate-100">
        <ResponsiveImg
          src={a.imageUrl640 || a.imageUrl}
          srcSmall={a.imageUrl640}
          alt={a.image?.alt || a.title}
          sizes="(max-width:768px) 100vw, 400px"
          className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
        />
        {a.isTransactional && (
          <span className="absolute left-3 top-3 rounded-full bg-amber-400 px-2.5 py-0.5 text-[10px] font-extrabold text-slate-950 shadow">
            Amazon Buying Guide
          </span>
        )}
      </div>
      <div className="flex flex-1 flex-col justify-between p-5">
        <div>
          <p className="text-[11px] font-bold uppercase tracking-wider text-emccyandeep">
            {a.pillar.replace(/-/g, " ")}
          </p>
          <h3 className="mt-1.5 font-display text-lg font-extrabold leading-snug text-emcink group-hover:text-emccyan transition">
            {a.title}
          </h3>
          <p className="mt-2 text-xs text-[var(--muted)] line-clamp-2">
            {a.excerpt}
          </p>
        </div>
        <div className="mt-4 flex items-center justify-between text-xs font-bold text-emccyandeep">
          <span>{a.readingMinutes || 7} min read</span>
          <span>Read guide →</span>
        </div>
      </div>
    </Link>
  );
}
