"use client";

import { useEffect, useRef, useState } from "react";

const STATS = [
  { v: 4.1, dec: 1, prefix: "", suffix: "¢", label: "Home Off-Peak / Mile", sub: "$0.12/kWh overnight TOU" },
  { v: 9.6, dec: 1, prefix: "", suffix: "¢", label: "Apartment L2 / Mile", sub: "$0.29/kWh shared garage" },
  { v: 14.8, dec: 1, prefix: "", suffix: "¢", label: "Public DCFC / Mile", sub: "With Pass+ / Member rate" },
  { v: 2, dec: 0, prefix: "", suffix: "x/mo", label: "Membership Break-Even", sub: "Typical EA Pass+ threshold" },
  { v: 85, dec: 0, prefix: "", suffix: "", label: "EV & PHEV Models", sub: "EPA + climate adjusted" },
  { v: 150, dec: 0, prefix: "", suffix: "", label: "US Cities Indexed", sub: "All 50 states + DC" },
];

export default function EvCostCounters() {
  const ref = useRef<HTMLDivElement>(null);
  const [prog, setProg] = useState(0);

  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    let started = false;
    const io = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting && !started) {
          started = true;
          const t0 = performance.now();
          const tick = (now: number) => {
            const p = Math.min(1, (now - t0) / 1100);
            setProg(1 - Math.pow(1 - p, 3));
            if (p < 1) requestAnimationFrame(tick);
          };
          requestAnimationFrame(tick);
          io.disconnect();
        }
      },
      { threshold: 0.25 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, []);

  return (
    <section ref={ref} className="bg-gradient-to-r from-[#06131a] via-[#0a2533] to-[#062b22] py-16 text-white">
      <div className="wrap">
        <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-6">
          {STATS.map((s) => (
            <div key={s.label} className="spot spot-dark rounded-2xl border border-white/10 bg-white/5 p-5">
              <p className="font-display text-3xl font-extrabold text-[#a3e635]">
                {s.prefix}
                {(s.v * prog).toFixed(s.dec)}
                {s.suffix}
              </p>
              <p className="mt-1.5 text-sm font-bold text-white">{s.label}</p>
              <p className="mt-0.5 text-[11px] text-white/60">{s.sub}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
