"use client";

import { useState } from "react";

export default function HomeVsPublicSlider() {
  const [pct, setPct] = useState(50);

  return (
    <section className="wrap py-20">
      <div className="mb-8 max-w-2xl">
        <span className="eyebrow">Drag To Compare</span>
        <h2 className="section-title mt-3 text-emcink">
          Home Off-Peak Level 2 vs. Peak Public Fast Charging
        </h2>
        <p className="mt-3 text-base text-[var(--muted)]">
          Slide left or right to see how charging at $0.12/kWh overnight compares against $0.56/kWh peak public DC fast charging for a 1,000 mi/mo driver.
        </p>
      </div>

      <div className="daynight border border-[var(--line)] bg-white shadow-xl">
        <div className="relative min-h-[340px] sm:min-h-[380px] overflow-hidden">
          {/* Left Layer: Home Overnight TOU */}
          <div className="absolute inset-0 bg-gradient-to-br from-[#ecfdf5] via-white to-[#edf7fb] p-6 sm:p-10 flex flex-col justify-between">
            <div className="max-w-md">
              <span className="inline-block rounded-full bg-[#10b981] px-3 py-1 text-xs font-extrabold text-white">
                Home Overnight TOU (11:00 PM · $0.12/kWh)
              </span>
              <h3 className="mt-4 font-display text-3xl sm:text-4xl font-extrabold text-emcink">
                $40 / month
              </h3>
              <p className="mt-1 text-sm font-bold text-[#059669]">
                4.0¢ per mile (including 11% Level 2 wall loss)
              </p>
              <ul className="mt-5 space-y-2 text-sm text-slate-700">
                <li>✓ Wake up with 80% every morning automatically</li>
                <li>✓ Saves ~$83/mo vs. a 28 MPG gas car ($3.45/gal)</li>
                <li>✓ Zero idle fees, zero station waits</li>
              </ul>
            </div>
            <p className="text-xs font-semibold text-slate-500">
              Best for: Townhomes, duplexes, or landlords allowing NEMA 14-50 / 14-30 smart splitters.
            </p>
          </div>

          {/* Right Layer: Peak Public DCFC */}
          <div
            className="absolute inset-0 bg-gradient-to-br from-[#06131a] via-[#0c2330] to-[#2a1215] p-6 sm:p-10 text-white flex flex-col justify-between"
            style={{ clipPath: `inset(0 0 0 ${pct}%)` }}
          >
            <div className="ml-auto max-w-md text-right">
              <span className="inline-block rounded-full bg-amber-500 px-3 py-1 text-xs font-extrabold text-slate-950">
                Public Peak DCFC (5:30 PM · $0.56/kWh)
              </span>
              <h3 className="mt-4 font-display text-3xl sm:text-4xl font-extrabold text-white">
                $175 / month
              </h3>
              <p className="mt-1 text-sm font-bold text-amber-300">
                17.5¢ per mile (including 6% DCFC thermal loss)
              </p>
              <ul className="mt-5 space-y-2 text-sm text-white/85">
                <li>• Costs $135/mo more than home overnight TOU</li>
                <li>• Can exceed $3.45/gal gasoline on 32+ MPG hybrids</li>
                <li>• Cut to ~$122/mo by using Pass+ & off-peak hours</li>
              </ul>
            </div>
            <p className="ml-auto text-right text-xs font-semibold text-white/60">
              Fix this gap: Mix workplace/grocery L2 + Off-Peak DCFC + Membership Pass.
            </p>
          </div>

          {/* Divider line */}
          <div
            className="pointer-events-none absolute inset-y-0 z-10 w-0.5 bg-white shadow-[0_0_12px_rgba(0,0,0,0.45)]"
            style={{ left: `${pct}%` }}
          >
            <div className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 rounded-full bg-[#06131a] px-2.5 py-1 text-xs font-extrabold text-[#a3e635] shadow-lg">
              ↔
            </div>
          </div>
        </div>

        <div className="border-t border-[var(--line)] bg-slate-50 px-6 py-4">
          <div className="flex items-center justify-between text-xs font-bold text-slate-600 mb-2">
            <span>← Home Off-Peak ($40/mo)</span>
            <span>Public Peak DCFC ($175/mo) →</span>
          </div>
          <input
            type="range"
            min={5}
            max={95}
            value={pct}
            aria-label="Compare home off-peak versus public fast charging"
            onChange={(e) => setPct(Number(e.target.value))}
          />
        </div>
      </div>
    </section>
  );
}
