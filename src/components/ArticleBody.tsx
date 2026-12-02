import Link from "next/link";
import type { Block } from "@/lib/content";
import Inline, { slugify } from "./Inline";

const CALLOUT_STYLES: Record<
  "benchmark" | "warning" | "compliance" | "tip",
  { wrap: string; label: string; icon: string }
> = {
  benchmark: {
    wrap: "border-[#0284c7]/35 bg-[#edf7fb]",
    label: "Cost Benchmark",
    icon: "📊",
  },
  warning: {
    wrap: "border-amber-300 bg-amber-50/90",
    label: "Watch Out",
    icon: "⚠️",
  },
  compliance: {
    wrap: "border-emerald-300 bg-emerald-50/85",
    label: "Safety & NEC Rule",
    icon: "🔌",
  },
  tip: {
    wrap: "border-[#10b981]/35 bg-[#ecfdf5]",
    label: "Apartment Strategy",
    icon: "💡",
  },
};

export default function ArticleBody({ blocks }: { blocks: Block[] }) {
  return (
    <div className="prose-fx">
      {blocks.map((b, i) => {
        if (b.type === "h2") {
          const id = slugify(b.text);
          return (
            <h2 key={i} id={id}>
              {b.text}
            </h2>
          );
        }
        if (b.type === "h3") {
          return <h3 key={i}>{b.text}</h3>;
        }
        if (b.type === "p") {
          return (
            <p key={i}>
              <Inline text={b.text} />
            </p>
          );
        }
        if (b.type === "ul") {
          return (
            <ul key={i}>
              {b.items.map((it, j) => (
                <li key={j}>
                  <Inline text={it} />
                </li>
              ))}
            </ul>
          );
        }
        if (b.type === "ol") {
          return (
            <ol key={i}>
              {b.items.map((it, j) => (
                <li key={j}>
                  <Inline text={it} />
                </li>
              ))}
            </ol>
          );
        }
        if (b.type === "table") {
          return (
            <div key={i} className="my-7 overflow-x-auto rounded-2xl border border-[var(--line)] bg-white shadow-sm">
              {b.caption && (
                <p className="border-b border-[var(--line)] bg-slate-50 px-4 py-2.5 text-xs font-extrabold uppercase tracking-wider text-slate-600">
                  {b.caption}
                </p>
              )}
              <table>
                <thead>
                  <tr>
                    {b.headers.map((h, j) => (
                      <th key={j}>{h}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {b.rows.map((r, ri) => (
                    <tr key={ri}>
                      {r.map((cell, ci) => (
                        <td key={ci}>
                          <Inline text={String(cell)} />
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          );
        }
        if (b.type === "callout") {
          const st = CALLOUT_STYLES[b.variant] || CALLOUT_STYLES.tip;
          return (
            <aside
              key={i}
              className={`my-6 rounded-2xl border p-5 ${st.wrap}`}
            >
              <p className="text-xs font-extrabold uppercase tracking-wider text-emcink">
                {st.icon} {b.title || st.label}
              </p>
              <p className="mt-1.5 text-sm leading-relaxed text-slate-800">
                <Inline text={b.text} />
              </p>
            </aside>
          );
        }
        if (b.type === "steps") {
          return (
            <ol key={i} className="my-6">
              {(b.items ?? []).map((s, j) => (
                <li key={j}>
                  <strong>{s.name}: </strong>
                  <Inline text={s.text} />
                </li>
              ))}
            </ol>
          );
        }
        if (b.type === "cta") {
          return (
            <div
              key={i}
              className="my-8 rounded-2xl bg-gradient-to-r from-[#06131a] to-[#0b2a3b] p-6 text-white shadow-lg"
            >
              <p className="text-xs font-extrabold uppercase tracking-wider text-[#a3e635]">
                Run Your Own Numbers
              </p>
              <p className="mt-1.5 text-sm text-white/85 leading-relaxed">
                <Inline text={b.text} />
              </p>
              <div className="mt-4 flex flex-wrap gap-3">
                <Link
                  href="/ev-cost-per-mile-calculator/"
                  className="btn btn-lime !px-5 !py-2.5 text-xs"
                >
                  Open Cost-Per-Mile Calculator →
                </Link>
                <Link
                  href="/ev-charging-membership-calculator/"
                  className="btn btn-glass !px-5 !py-2.5 text-xs"
                >
                  Membership Break-Even Tool
                </Link>
              </div>
            </div>
          );
        }
        return null;
      })}
    </div>
  );
}
