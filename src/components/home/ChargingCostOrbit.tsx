"use client";

import Link from "next/link";
import { useState } from "react";

export interface OrbitFactor {
  k: string;
  name: string;
  impact: string;
  d: string;
  href: string;
}

const FACTORS: OrbitFactor[] = [
  {
    k: "rate",
    name: "Utility $/kWh",
    impact: "4.1¢ → 18¢/mi",
    d: "Your electricity rate drives 75% of monthly charging cost—ranging from $0.09/kWh overnight TOU to $0.58/kWh peak DCFC.",
    href: "/city-ev-charging-costs/",
  },
  {
    k: "eff",
    name: "Vehicle mi/kWh",
    impact: "2.2 → 4.3 mi/kWh",
    d: "A sleek sedan (4.1 mi/kWh) uses nearly half the electricity per mile of a large 3-row SUV or electric pickup (2.2 mi/kWh).",
    href: "/ev-cost-per-mile-by-model/",
  },
  {
    k: "loss",
    name: "Wall Losses",
    impact: "6% – 15% Loss",
    d: "120V outlets lose ~15% in overhead; 240V Level 2 loses ~11%; DC fast chargers lose ~6% before energy reaches the pack.",
    href: "/ev-charging-efficiency-and-kwh-math/",
  },
  {
    k: "pass",
    name: "Memberships",
    impact: "-25% DCFC Rate",
    d: "Passes like Electrify America Pass+ ($7/mo) or Tesla Non-Tesla ($12.99/mo) pay off once you exceed ~2 sessions/month.",
    href: "/public-charging-networks-and-memberships/",
  },
  {
    k: "winter",
    name: "Winter Cold",
    impact: "+22%–28% kWh",
    d: "Freezing 15°F–25°F winters force cabin heating and cold-battery preconditioning, raising real-world cents per mile.",
    href: "/ev-charging-efficiency-and-kwh-math/cold-weather-ev-efficiency-loss-by-temperature/",
  },
  {
    k: "vampire",
    name: "Vampire Drain",
    impact: "$8–$22 / mo",
    d: "Leaving Sentry Mode or Cabin Overheat Protection running on apartment street parking can burn 30–70 kWh/month.",
    href: "/ev-charging-efficiency-and-kwh-math/sentry-mode-vampire-drain-monthly-cost/",
  },
  {
    k: "adapter",
    name: "NACS Adapters",
    impact: "Network Access",
    d: "Carrying UL-2252 NACS-to-CCS1 and Tesla-to-J1772 adapters prevents getting stuck on overpriced guest stations.",
    href: "/nacs-and-j1772-charging-adapters/",
  },
  {
    k: "speed",
    name: "Highway Speed",
    impact: "+22% at 75 mph",
    d: "Aerodynamic drag rises with speed squared; cruising 65 mph vs. 75 mph stretches apartment battery intervals dramatically.",
    href: "/home-vs-public-charging-comparisons/comparing-cost-per-mile-at-65-vs-75-mph/",
  },
];

export default function ChargingCostOrbit() {
  const [selected, setSelected] = useState<OrbitFactor>(FACTORS[0]);

  return (
    <section className="wrap py-20">
      <div className="grid items-center gap-12 lg:grid-cols-[1fr_1.05fr]">
        <div>
          <span className="eyebrow">8 Cost Variables</span>
          <h2 className="section-title mt-3 text-emcink">
            What Actually Determines Your EV Cost Per Mile
          </h2>
          <p className="mt-4 text-base text-[var(--muted)]">
            Hover or click any node in the charging orbit to inspect how each real-world factor moves your monthly electricity spend.
          </p>

          <div className="mt-7 rounded-3xl border border-[#10b981]/35 bg-gradient-to-br from-emcsky to-white p-6 shadow-md">
            <div className="flex items-center justify-between gap-2">
              <span className="text-xs font-extrabold uppercase tracking-wider text-emccyandeep">
                Selected Driver Factor
              </span>
              <span className="rounded-full bg-[#06131a] px-3 py-0.5 text-xs font-bold text-[#a3e635]">
                {selected.impact}
              </span>
            </div>
            <h3 className="mt-2 font-display text-2xl font-extrabold text-emcink">
              {selected.name}
            </h3>
            <p className="mt-2 text-sm text-slate-700 leading-relaxed">
              {selected.d}
            </p>
            <Link href={selected.href} className="btn btn-primary mt-5 !px-5 !py-2.5 text-xs">
              Explore {selected.name} Guides →
            </Link>
          </div>
        </div>

        <div className="orbit mx-auto w-full max-w-[430px]">
          <div className="orbit-ring" />
          <div className="orbit-ring r2" />
          <div className="absolute inset-0 grid place-items-center">
            <div className="grid h-28 w-28 place-items-center rounded-full bg-gradient-to-br from-[#06131a] to-[#0a2f3d] text-center text-white shadow-xl border border-[#10b981]/50">
              <div>
                <span className="block text-xl">⚡</span>
                <span className="block font-display text-xs font-extrabold">$/Mile</span>
                <span className="block text-[10px] text-[#a3e635]">8 Factors</span>
              </div>
            </div>
          </div>

          <div className="orbit-spin">
            {FACTORS.map((f, idx) => {
              const angle = (idx / FACTORS.length) * Math.PI * 2;
              const x = 50 + Math.cos(angle) * 42;
              const y = 50 + Math.sin(angle) * 42;
              const active = selected.k === f.k;
              return (
                <div
                  key={f.k}
                  className="orbit-item absolute -translate-x-1/2 -translate-y-1/2"
                  style={{ left: `${x}%`, top: `${y}%` }}
                >
                  <button
                    type="button"
                    onMouseEnter={() => setSelected(f)}
                    onClick={() => setSelected(f)}
                    className={`rounded-full px-3 py-1.5 text-xs font-bold shadow-md transition ${
                      active
                        ? "bg-[#06131a] text-[#a3e635] ring-2 ring-[#10b981]"
                        : "bg-white text-emcink border border-[var(--line)] hover:border-emccyan"
                    }`}
                  >
                    {f.name}
                  </button>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
}
