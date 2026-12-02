"use client";

import { useEffect, useRef, useState } from "react";

const STEPS = [
  {
    n: "01",
    tag: "Off-Peak Timing",
    title: "Shift DC Fast Charging After 9 PM or Early Morning",
    desc: "Dynamic Time-of-Use pricing on Tesla Superchargers and EVgo cuts rates by $0.14–$0.22/kWh overnight, saving $45–$65/month for apartment drivers.",
    metric: "-28% $/kWh",
  },
  {
    n: "02",
    tag: "Membership Math",
    title: "Subscribe Only Above Your Monthly Session Break-Even",
    desc: "EA Pass+ ($7/mo) pays for itself after ~50 kWh (about 1.5 charges/month). Below that threshold, pay-as-you-go keeps more money in your pocket.",
    metric: "~2 Sessions ROI",
  },
  {
    n: "03",
    tag: "NACS & L2 Adapters",
    title: "Carry Both UL-2252 DC & Destination AC Adapters",
    desc: "A glovebox NACS-to-CCS1 adapter plus a Tesla-to-J1772 AC adapter unlocks off-peak Superchargers and free hotel/apartment Wall Connectors.",
    metric: "+18,000 Stalls",
  },
  {
    n: "04",
    tag: "80% Taper Discipline",
    title: "Unplug at 80% SoC to Dodge Idle & Congestion Fees",
    desc: "Charging 80%–100% on a public fast charger doubles time per kWh and triggers $0.40–$1.00/min idle or congestion surcharges.",
    metric: "$0 Idle Fees",
  },
];

export default function ScrollStory() {
  const wrapRef = useRef<HTMLDivElement>(null);
  const [active, setActive] = useState(0);

  useEffect(() => {
    let ctx: { revert: () => void } | undefined;
    (async () => {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      const gsap = (await import("gsap")).default;
      const { ScrollTrigger } = await import("gsap/ScrollTrigger");
      gsap.registerPlugin(ScrollTrigger);
      if (!wrapRef.current) return;
      ctx = gsap.context(() => {
        ScrollTrigger.create({
          trigger: wrapRef.current,
          start: "top 18%",
          end: "bottom 75%",
          onUpdate: (self) => {
            const idx = Math.min(STEPS.length - 1, Math.floor(self.progress * STEPS.length));
            setActive(idx);
          },
        });
      }, wrapRef);
    })();
    return () => ctx?.revert();
  }, []);

  return (
    <section ref={wrapRef} className="wrap py-20">
      <div className="grid gap-10 lg:grid-cols-[0.95fr_1.05fr] lg:items-start">
        <div className="lg:sticky lg:top-28 rounded-3xl bg-gradient-to-br from-[#06131a] via-[#0a2330] to-[#083329] p-7 sm:p-9 text-white shadow-2xl">
          <span className="eyebrow !text-[#a3e635]">Apartment Charging Playbook</span>
          <h2 className="mt-3 font-display text-3xl sm:text-4xl font-extrabold leading-tight">
            4 Habits That Slash Public Charging Costs by 45%
          </h2>
          <p className="mt-3 text-sm text-white/75 leading-relaxed">
            Without a home garage, your real cost per mile depends on timing, network selection, adapter flexibility, and stopping at 80%.
          </p>

          <div className="mt-7 rounded-2xl border border-white/15 bg-white/5 p-5">
            <div className="flex items-center justify-between text-xs font-bold uppercase tracking-wider text-[#a3e635]">
              <span>Step {STEPS[active].n} · {STEPS[active].tag}</span>
              <span>{STEPS[active].metric}</span>
            </div>
            <h3 className="mt-2 font-display text-xl font-extrabold text-white">
              {STEPS[active].title}
            </h3>
            <p className="mt-2 text-sm text-white/80 leading-relaxed">
              {STEPS[active].desc}
            </p>
            <div className="mt-4 flex gap-1.5">
              {STEPS.map((s, idx) => (
                <button
                  key={s.n}
                  type="button"
                  onClick={() => setActive(idx)}
                  aria-label={`Select step ${s.n}`}
                  className={`h-2 flex-1 rounded-full transition ${
                    idx === active ? "bg-[#a3e635]" : "bg-white/20 hover:bg-white/35"
                  }`}
                />
              ))}
            </div>
          </div>
        </div>

        <div className="space-y-4">
          {STEPS.map((s, idx) => (
            <button
              key={s.n}
              type="button"
              onClick={() => setActive(idx)}
              className={`spot w-full text-left rounded-2xl border p-6 transition ${
                idx === active
                  ? "border-[#10b981] bg-[#ecfdf5]/70 shadow-lg"
                  : "border-[var(--line)] bg-white hover:border-sky-300"
              }`}
            >
              <div className="flex items-center justify-between gap-2">
                <span className="text-xs font-extrabold uppercase tracking-wider text-emccyandeep">
                  {s.n} · {s.tag}
                </span>
                <span className="rounded-full bg-[#06131a] px-2.5 py-0.5 text-[11px] font-bold text-[#a3e635]">
                  {s.metric}
                </span>
              </div>
              <h3 className="mt-2 font-display text-lg font-extrabold text-emcink">
                {s.title}
              </h3>
              <p className="mt-1.5 text-sm text-[var(--muted)] leading-relaxed">
                {s.desc}
              </p>
            </button>
          ))}
        </div>
      </div>
    </section>
  );
}
