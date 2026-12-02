import Link from "next/link";
import ResponsiveImg from "../ResponsiveImg";

export interface ScenarioCard {
  img: string;
  t: string;
  d: string;
  href: string;
  alt: string;
}

export default function DriverScenariosCarousel({ items }: { items: ScenarioCard[] }) {
  return (
    <section className="bg-emcsky/50 py-20 border-y border-[var(--line)]">
      <div className="wrap">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <span className="eyebrow">Real US Scenarios</span>
            <h2 className="section-title mt-3 text-emcink">
              Apartment, PHEV & Public-Network Playbooks
            </h2>
          </div>
          <Link href="/apartment-ev-charging-guides/" className="btn btn-ghost text-xs sm:text-sm">
            View All 120 Apartment Guides →
          </Link>
        </div>

        <div className="no-scrollbar mt-8 flex gap-5 overflow-x-auto pb-4 snap-x snap-mandatory">
          {items.map((item) => (
            <Link
              key={item.t}
              href={item.href}
              className="group relative w-[290px] sm:w-[320px] shrink-0 snap-start overflow-hidden rounded-3xl border border-[var(--line)] bg-white shadow-md transition hover:-translate-y-1 hover:shadow-xl"
            >
              <div className="relative aspect-[4/3] w-full overflow-hidden bg-slate-200">
                <ResponsiveImg
                  src={item.img}
                  alt={item.alt}
                  sizes="320px"
                  className="h-full w-full object-cover transition duration-500 group-hover:scale-105"
                />
              </div>
              <div className="p-5">
                <h3 className="font-display text-lg font-extrabold text-emcink group-hover:text-emccyan transition">
                  {item.t}
                </h3>
                <p className="mt-1.5 text-xs text-[var(--muted)] leading-relaxed">
                  {item.d}
                </p>
              </div>
            </Link>
          ))}
        </div>
      </div>
    </section>
  );
}
