"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import { CITIES, VEHICLES } from "@/lib/pricing";

export default function CityAndVehicleExplorer() {
  const [mode, setMode] = useState<"cities" | "vehicles">("cities");
  const [query, setQuery] = useState("");
  const [region, setRegion] = useState("All");

  const filteredCities = useMemo(() => {
    const q = query.trim().toLowerCase();
    return CITIES.filter((c) => {
      if (region !== "All" && c.region !== region) return false;
      if (!q) return true;
      return (
        c.city.toLowerCase().includes(q) ||
        c.state.toLowerCase().includes(q) ||
        c.stateCode.toLowerCase() === q ||
        c.utilityName.toLowerCase().includes(q)
      );
    }).slice(0, 18);
  }, [query, region]);

  const filteredVehicles = useMemo(() => {
    const q = query.trim().toLowerCase();
    return VEHICLES.filter((v) => {
      if (!q) return true;
      return (
        v.name.toLowerCase().includes(q) ||
        v.make.toLowerCase().includes(q) ||
        v.powertrain.toLowerCase().includes(q)
      );
    }).slice(0, 18);
  }, [query]);

  return (
    <section className="wrap py-20">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <span className="eyebrow">US Benchmarks Directory</span>
          <h2 className="section-title mt-3 text-emcink">
            Explore 150 US Cities & 85 EV/PHEV Models
          </h2>
        </div>
        <div className="flex gap-2">
          <button
            type="button"
            onClick={() => { setMode("cities"); setQuery(""); }}
            className={`rounded-full px-4 py-2 text-xs font-bold ${
              mode === "cities" ? "bg-[#06131a] text-[#a3e635]" : "bg-slate-100 text-slate-700"
            }`}
          >
            150 US Cities
          </button>
          <button
            type="button"
            onClick={() => { setMode("vehicles"); setQuery(""); }}
            className={`rounded-full px-4 py-2 text-xs font-bold ${
              mode === "vehicles" ? "bg-[#06131a] text-[#a3e635]" : "bg-slate-100 text-slate-700"
            }`}
          >
            85 EVs & PHEVs
          </button>
        </div>
      </div>

      <div className="mt-6 flex flex-wrap items-center gap-3">
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder={
            mode === "cities"
              ? "Filter by city, state, or utility (e.g., Austin, Con Edison, Seattle)..."
              : "Filter by EV/PHEV make or model (e.g., Model Y, RAV4 Prime, Ioniq 5)..."
          }
          className="flex-1 min-w-[240px] rounded-2xl border border-[var(--line)] bg-slate-50 px-4 py-3 text-sm outline-none focus:border-emccyan"
        />
        {mode === "cities" && (
          <div className="flex flex-wrap gap-1.5">
            {["All", "Northeast", "South", "Midwest", "West"].map((r) => (
              <button
                key={r}
                type="button"
                onClick={() => setRegion(r)}
                className={`rounded-full px-3 py-2 text-xs font-bold ${
                  region === r ? "bg-emccyan text-white" : "bg-slate-100 text-slate-600"
                }`}
              >
                {r}
              </button>
            ))}
          </div>
        )}
      </div>

      {mode === "cities" ? (
        <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {filteredCities.map((c) => (
            <Link
              key={c.slug}
              href={`/city-ev-charging-costs/${c.slug}-ev-charging-cost/`}
              className="card spot p-5"
            >
              <div className="flex items-center justify-between text-xs font-bold text-emccyandeep">
                <span>{c.region}</span>
                <span>{c.stateCode}</span>
              </div>
              <h3 className="mt-1 font-display text-lg font-extrabold text-emcink">
                {c.city}, {c.stateCode}
              </h3>
              <p className="text-xs text-slate-500">{c.utilityName}</p>
              <div className="mt-3 grid grid-cols-3 gap-2 rounded-xl bg-emcsky/60 p-2.5 text-center text-[11px]">
                <div>
                  <span className="block text-slate-500">Home TOU</span>
                  <strong className="text-emcink">${c.touOffPeakRateKwh.toFixed(2)}</strong>
                </div>
                <div>
                  <span className="block text-slate-500">Apt L2</span>
                  <strong className="text-emcink">${c.apartmentL2RateKwh.toFixed(2)}</strong>
                </div>
                <div>
                  <span className="block text-slate-500">DCFC</span>
                  <strong className="text-emcink">${c.publicDcfcRateKwh.toFixed(2)}</strong>
                </div>
              </div>
            </Link>
          ))}
        </div>
      ) : (
        <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {filteredVehicles.map((v) => {
            const href =
              v.powertrain === "BEV"
                ? `/ev-cost-per-mile-by-model/${v.slug}-cost-per-mile/`
                : `/phev-electric-vs-gas-costs/${v.slug}-electric-vs-gas-cost/`;
            return (
              <Link key={v.slug} href={href} className="card spot p-5">
                <div className="flex items-center justify-between text-xs font-bold">
                  <span className={v.powertrain === "PHEV" ? "text-emerald-700" : "text-emccyandeep"}>
                    {v.powertrain} · {v.bodyStyle}
                  </span>
                  <span className="rounded bg-slate-100 px-2 py-0.5 text-slate-700">{v.nativePort}</span>
                </div>
                <h3 className="mt-1.5 font-display text-base font-extrabold text-emcink">
                  {v.name}
                </h3>
                <div className="mt-3 flex items-center justify-between text-xs text-slate-600">
                  <span>{v.epaMiPerKwh} mi/kWh</span>
                  <span>{v.usableKwh} kWh pack</span>
                  <span>{v.maxAcKw} kW AC</span>
                </div>
              </Link>
            );
          })}
        </div>
      )}
    </section>
  );
}
