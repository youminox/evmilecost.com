"use client";

import { useMemo, useState } from "react";
import {
  CITIES,
  ClimateMode,
  EfficiencyMode,
  NETWORKS,
  VEHICLES,
  calculateEvMileCost,
  calculateMembershipBreakEven,
  compareHomeVsPublic,
} from "@/lib/pricing";
import { getContextualAmazonProducts } from "@/lib/amazon";
import AmazonAffiliateBox from "./AmazonAffiliateBox";

export default function CalculatorWidget({
  defaultTab = "mile",
}: {
  defaultTab?: "mile" | "compare" | "membership";
}) {
  const [tab, setTab] = useState<"mile" | "compare" | "membership">(defaultTab);

  // Shared Vehicle & City state
  const [vehicleSlug, setVehicleSlug] = useState("tesla-model-y-long-range");
  const [customMiPerKwh, setCustomMiPerKwh] = useState<number | null>(null);
  const [citySlug, setCitySlug] = useState("los-angeles");
  const [monthlyMiles, setMonthlyMiles] = useState(1000);
  const [electricSharePct, setElectricSharePct] = useState(80);
  const [efficiencyMode, setEfficiencyMode] = useState<EfficiencyMode>("level2_ac");
  const [climateMode, setClimateMode] = useState<ClimateMode>("mild");
  const [customRateKwh, setCustomRateKwh] = useState<number | null>(null);
  const [gasPrice, setGasPrice] = useState<number | null>(null);
  const [gasCompareMpg, setGasCompareMpg] = useState(28);
  const [workplaceFreePct, setWorkplaceFreePct] = useState(35);

  // Membership state
  const [networkSlug, setNetworkSlug] = useState("electrify-america-pass-plus");
  const [customFee, setCustomFee] = useState<number | null>(null);
  const [customStdRate, setCustomStdRate] = useState<number | null>(null);
  const [customMemRate, setCustomMemRate] = useState<number | null>(null);
  const [chargeWindowPct, setChargeWindowPct] = useState(60);

  const vehicle = useMemo(
    () => VEHICLES.find((v) => v.slug === vehicleSlug) || VEHICLES[0],
    [vehicleSlug]
  );
  const city = useMemo(
    () => CITIES.find((c) => c.slug === citySlug) || CITIES[0],
    [citySlug]
  );
  const network = useMemo(
    () => NETWORKS.find((n) => n.slug === networkSlug) || NETWORKS[0],
    [networkSlug]
  );

  const activeMiPerKwh = customMiPerKwh ?? vehicle.epaMiPerKwh;
  const activeGasPrice = gasPrice ?? city.localGasPriceGal;
  const defaultRateForMode =
    efficiencyMode === "dcfc"
      ? city.publicDcfcRateKwh
      : efficiencyMode === "level1_ac"
      ? city.residentialRateKwh
      : city.apartmentL2RateKwh;
  const activeRateKwh = customRateKwh ?? defaultRateForMode;

  const mileResult = useMemo(
    () =>
      calculateEvMileCost({
        epaMiPerKwh: activeMiPerKwh,
        powertrain: vehicle.powertrain as "BEV" | "PHEV",
        phevHybridMpg: vehicle.phevHybridMpg ?? undefined,
        monthlyMiles,
        electricSharePct: vehicle.powertrain === "BEV" ? 100 : electricSharePct,
        ratePerKwh: activeRateKwh,
        efficiencyMode,
        climateMode,
        gasPricePerGal: activeGasPrice,
        comparisonGasMpg: gasCompareMpg,
      }),
    [
      activeMiPerKwh,
      vehicle,
      monthlyMiles,
      electricSharePct,
      activeRateKwh,
      efficiencyMode,
      climateMode,
      activeGasPrice,
      gasCompareMpg,
    ]
  );

  const compareResult = useMemo(
    () =>
      compareHomeVsPublic({
        epaMiPerKwh: activeMiPerKwh,
        monthlyMiles,
        climateMode,
        homeTouRate: city.touOffPeakRateKwh,
        homeResRate: city.residentialRateKwh,
        apartmentL2Rate: city.apartmentL2RateKwh,
        publicDcfcRate: city.publicDcfcRateKwh,
        workplaceFreeSharePct: workplaceFreePct,
      }),
    [activeMiPerKwh, monthlyMiles, climateMode, city, workplaceFreePct]
  );

  const memFee = customFee ?? (network.monthlyFee || 7.0);
  const memStdRate = customStdRate ?? network.standardRateKwh;
  const memRate = customMemRate ?? network.memberRateKwh;

  const membershipResult = useMemo(
    () =>
      calculateMembershipBreakEven({
        monthlyFee: memFee,
        standardRateKwh: memStdRate,
        memberRateKwh: memRate,
        standardSessionFee: network.standardSessionFee,
        memberSessionFee: network.memberSessionFee,
        batteryUsableKwh: vehicle.usableKwh,
        chargeWindowPct,
      }),
    [memFee, memStdRate, memRate, network, vehicle.usableKwh, chargeWindowPct]
  );

  const compatibleProducts = useMemo(
    () =>
      getContextualAmazonProducts({
        productIds: vehicle.compatibleProductIds,
        port: vehicle.nativePort,
        count: 3,
      }),
    [vehicle]
  );

  return (
    <div className="rounded-3xl border border-[var(--line)] bg-white p-5 sm:p-8 shadow-[0_28px_70px_-34px_rgba(6,19,26,0.28)]">
      {/* Tabs */}
      <div className="flex flex-wrap gap-2 border-b border-[var(--line)] pb-4">
        {[
          { id: "mile", label: "1. Cost Per Mile & Monthly Spend" },
          { id: "compare", label: "2. Home vs. Public Charging" },
          { id: "membership", label: "3. Membership Break-Even (Sessions/Mo)" },
        ].map((t) => (
          <button
            key={t.id}
            type="button"
            onClick={() => setTab(t.id as "mile" | "compare" | "membership")}
            className={`rounded-full px-4 py-2 text-xs sm:text-sm font-bold transition ${
              tab === t.id
                ? "bg-[#06131a] text-[#a3e635] shadow-md"
                : "bg-slate-100 text-slate-700 hover:bg-slate-200"
            }`}
          >
            {t.label}
          </button>
        ))}
      </div>

      {/* Shared Vehicle & City Controls */}
      <div className="mt-6 grid gap-4 md:grid-cols-3">
        <div>
          <label className="block text-xs font-extrabold uppercase tracking-wider text-slate-500">
            EV or PHEV Model (85 US Models)
          </label>
          <select
            value={vehicleSlug}
            onChange={(e) => {
              setVehicleSlug(e.target.value);
              setCustomMiPerKwh(null);
            }}
            className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-slate-50 px-3.5 py-2.5 text-sm font-semibold text-emcink outline-none focus:border-emccyan"
          >
            <optgroup label="Battery Electric Vehicles (BEVs)">
              {VEHICLES.filter((v) => v.powertrain === "BEV").map((v) => (
                <option key={v.slug} value={v.slug}>
                  {v.name} ({v.epaMiPerKwh} mi/kWh · {v.nativePort})
                </option>
              ))}
            </optgroup>
            <optgroup label="Plug-In Hybrids (PHEVs)">
              {VEHICLES.filter((v) => v.powertrain === "PHEV").map((v) => (
                <option key={v.slug} value={v.slug}>
                  {v.name} ({v.epaMiPerKwh} mi/kWh · {v.phevHybridMpg} MPG)
                </option>
              ))}
            </optgroup>
          </select>
        </div>

        <div>
          <label className="block text-xs font-extrabold uppercase tracking-wider text-slate-500">
            US City Benchmark (150 Cities)
          </label>
          <select
            value={citySlug}
            onChange={(e) => {
              setCitySlug(e.target.value);
              setCustomRateKwh(null);
              setGasPrice(null);
            }}
            className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-slate-50 px-3.5 py-2.5 text-sm font-semibold text-emcink outline-none focus:border-emccyan"
          >
            {CITIES.map((c) => (
              <option key={c.slug} value={c.slug}>
                {c.city}, {c.stateCode} (Apt L2 ${c.apartmentL2RateKwh.toFixed(2)} · DCFC ${c.publicDcfcRateKwh.toFixed(2)})
              </option>
            ))}
          </select>
        </div>

        <div>
          <label className="block text-xs font-extrabold uppercase tracking-wider text-slate-500">
            Season / Climate Load
          </label>
          <select
            value={climateMode}
            onChange={(e) => setClimateMode(e.target.value as ClimateMode)}
            className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-slate-50 px-3.5 py-2.5 text-sm font-semibold text-emcink outline-none focus:border-emccyan"
          >
            <option value="mild">Mild Weather (65°F–75°F · 1.00x)</option>
            <option value="hot_summer">Hot Summer A/C (95°F+ · +13% kWh)</option>
            <option value="freezing_winter">Freezing Winter (15°F–25°F · +28% kWh)</option>
          </select>
        </div>
      </div>

      {/* TAB 1: COST PER MILE */}
      {tab === "mile" && (
        <div className="mt-6 grid gap-6 lg:grid-cols-[1.05fr_1fr]">
          <div className="space-y-4 rounded-2xl border border-[var(--line)] bg-slate-50/70 p-5">
            <div className="grid gap-4 sm:grid-cols-2">
              <div>
                <label className="block text-xs font-bold text-slate-600">
                  Monthly Distance: <strong className="text-emcink">{monthlyMiles.toLocaleString()} mi</strong>
                </label>
                <input
                  type="range"
                  min={200}
                  max={3000}
                  step={50}
                  value={monthlyMiles}
                  onChange={(e) => setMonthlyMiles(Number(e.target.value))}
                  className="mt-2 w-full accent-[#0284c7]"
                />
              </div>

              <div>
                <label className="block text-xs font-bold text-slate-600">
                  Vehicle Efficiency (mi/kWh)
                </label>
                <input
                  type="number"
                  min={1.2}
                  max={6.0}
                  step={0.1}
                  value={activeMiPerKwh}
                  onChange={(e) => setCustomMiPerKwh(Number(e.target.value))}
                  className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-emcink"
                />
              </div>
            </div>

            {vehicle.powertrain === "PHEV" && (
              <div className="rounded-xl border border-emerald-200 bg-emerald-50/70 p-3.5">
                <label className="block text-xs font-bold text-emerald-900">
                  PHEV Electric Mode Share: <strong>{electricSharePct}% Electric</strong> ({100 - electricSharePct}% Gas @ {vehicle.phevHybridMpg} MPG)
                </label>
                <input
                  type="range"
                  min={10}
                  max={100}
                  step={5}
                  value={electricSharePct}
                  onChange={(e) => setElectricSharePct(Number(e.target.value))}
                  className="mt-2 w-full accent-[#059669]"
                />
              </div>
            )}

            <div className="grid gap-4 sm:grid-cols-2">
              <div>
                <label className="block text-xs font-bold text-slate-600">
                  Charging Station Type (Wall Loss)
                </label>
                <select
                  value={efficiencyMode}
                  onChange={(e) => {
                    setEfficiencyMode(e.target.value as EfficiencyMode);
                    setCustomRateKwh(null);
                  }}
                  className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-semibold text-emcink"
                >
                  <option value="level2_ac">Level 2 AC (240V / Apt L2 · 11% loss)</option>
                  <option value="dcfc">Public DC Fast Charging (6% loss)</option>
                  <option value="level1_ac">Level 1 AC (120V Outlet · 15% loss)</option>
                </select>
              </div>

              <div>
                <label className="block text-xs font-bold text-slate-600">
                  Electricity Rate ($/kWh)
                </label>
                <input
                  type="number"
                  min={0.04}
                  max={1.0}
                  step={0.01}
                  value={activeRateKwh}
                  onChange={(e) => setCustomRateKwh(Number(e.target.value))}
                  className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-emcink"
                />
              </div>
            </div>

            <div className="grid gap-4 sm:grid-cols-2">
              <div>
                <label className="block text-xs font-bold text-slate-600">
                  Local Gas Price ($/gal)
                </label>
                <input
                  type="number"
                  min={2.0}
                  max={7.0}
                  step={0.05}
                  value={activeGasPrice}
                  onChange={(e) => setGasPrice(Number(e.target.value))}
                  className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-emcink"
                />
              </div>
              <div>
                <label className="block text-xs font-bold text-slate-600">
                  Comparison Gas Car (MPG)
                </label>
                <input
                  type="number"
                  min={14}
                  max={55}
                  step={1}
                  value={gasCompareMpg}
                  onChange={(e) => setGasCompareMpg(Number(e.target.value))}
                  className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-white px-3 py-2 text-sm font-bold text-emcink"
                />
              </div>
            </div>
          </div>

          <div className="flex flex-col justify-between rounded-2xl bg-[#06131a] p-6 text-white">
            <div>
              <p className="text-xs font-bold uppercase tracking-wider text-[#a3e635]">
                {vehicle.name} · {city.city}, {city.stateCode}
              </p>
              <div className="mt-4 grid grid-cols-2 gap-4">
                <div className="rounded-xl border border-white/15 bg-white/5 p-4">
                  <p className="text-xs text-white/65">Electric Cost / Mile</p>
                  <p className="mt-1 font-display text-3xl font-extrabold text-[#34d399]">
                    ${mileResult.costPerMileElectric.toFixed(3)}
                  </p>
                  <p className="mt-1 text-[11px] text-white/60">
                    {(mileResult.costPerMileElectric * 100).toFixed(1)}¢/mi (incl. {mileResult.chargingLossPct}% loss)
                  </p>
                </div>
                <div className="rounded-xl border border-white/15 bg-white/5 p-4">
                  <p className="text-xs text-white/65">Monthly Spend</p>
                  <p className="mt-1 font-display text-3xl font-extrabold text-white">
                    ${mileResult.monthlyTotalCost.toFixed(0)}
                  </p>
                  <p className="mt-1 text-[11px] text-white/60">
                    {mileResult.monthlyWallKwh.toFixed(0)} kWh billed/mo
                  </p>
                </div>
              </div>

              <div className="mt-4 space-y-2 rounded-xl border border-white/10 bg-white/5 p-4 text-xs">
                <div className="flex justify-between">
                  <span className="text-white/70">Real-World Efficiency:</span>
                  <strong className="text-white">
                    {mileResult.realMiPerKwh.toFixed(2)} mi/kWh ({mileResult.kwhPer100MiWall.toFixed(1)} kWh/100 mi wall)
                  </strong>
                </div>
                <div className="flex justify-between">
                  <span className="text-white/70">vs. {gasCompareMpg} MPG Gas Car (${activeGasPrice.toFixed(2)}/gal):</span>
                  <strong className={mileResult.monthlySavingsVsGas >= 0 ? "text-[#a3e635]" : "text-amber-300"}>
                    {mileResult.monthlySavingsVsGas >= 0
                      ? `Save $${mileResult.monthlySavingsVsGas.toFixed(0)}/mo ($${mileResult.annualSavingsVsGas.toFixed(0)}/yr)`
                      : `+$${Math.abs(mileResult.monthlySavingsVsGas).toFixed(0)}/mo vs gas`}
                  </strong>
                </div>
                <div className="flex justify-between">
                  <span className="text-white/70">Gas vs. Electric Break-Even Rate:</span>
                  <strong className="text-sky-300">
                    ${mileResult.phevPublicBreakEvenRateKwh.toFixed(2)}/kWh ceiling
                  </strong>
                </div>
              </div>
            </div>

            <p className="mt-4 text-[11px] text-white/65">
              Native Port: <strong className="text-white">{vehicle.nativePort}</strong> · Utility: {city.utilityName}
            </p>
          </div>
        </div>
      )}

      {/* TAB 2: HOME VS PUBLIC */}
      {tab === "compare" && (
        <div className="mt-6 space-y-5">
          <div className="grid gap-4 sm:grid-cols-2 rounded-2xl border border-[var(--line)] bg-slate-50 p-4">
            <div>
              <label className="block text-xs font-bold text-slate-600">
                Monthly Miles: <strong className="text-emcink">{monthlyMiles.toLocaleString()} mi/mo</strong>
              </label>
              <input
                type="range"
                min={200}
                max={3000}
                step={50}
                value={monthlyMiles}
                onChange={(e) => setMonthlyMiles(Number(e.target.value))}
                className="mt-2 w-full accent-[#0284c7]"
              />
            </div>
            <div>
              <label className="block text-xs font-bold text-slate-600">
                Free Workplace / Grocery L2 Share: <strong className="text-[#059669]">{workplaceFreePct}%</strong>
              </label>
              <input
                type="range"
                min={0}
                max={90}
                step={5}
                value={workplaceFreePct}
                onChange={(e) => setWorkplaceFreePct(Number(e.target.value))}
                className="mt-2 w-full accent-[#059669]"
              />
            </div>
          </div>

          <div className="overflow-x-auto rounded-2xl border border-[var(--line)]">
            <table className="w-full text-left text-sm">
              <thead className="bg-emcsky text-xs uppercase text-emcink">
                <tr>
                  <th className="px-4 py-3">Charging Scenario ({city.city}, {city.stateCode})</th>
                  <th className="px-4 py-3">Rate ($/kWh)</th>
                  <th className="px-4 py-3">Cost / Mile</th>
                  <th className="px-4 py-3">Monthly Cost</th>
                  <th className="px-4 py-3">Annual Cost</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[var(--line)]">
                {compareResult.scenarios.map((row) => (
                  <tr key={row.key} className="hover:bg-slate-50">
                    <td className="px-4 py-3 font-semibold text-emcink">{row.label}</td>
                    <td className="px-4 py-3">${row.rateKwh.toFixed(2)}</td>
                    <td className="px-4 py-3 font-bold">${row.costPerMile.toFixed(3)}/mi</td>
                    <td className="px-4 py-3 font-bold">${row.monthlyCost.toFixed(0)}/mo</td>
                    <td className="px-4 py-3">${row.annualCost.toFixed(0)}/yr</td>
                  </tr>
                ))}
                <tr className="bg-emerald-50/75 font-bold text-emerald-950">
                  <td className="px-4 py-3">
                    Apartment Blended Strategy ({workplaceFreePct}% Free L2 + {100 - workplaceFreePct}% Off-Peak DCFC)
                  </td>
                  <td className="px-4 py-3">Blended</td>
                  <td className="px-4 py-3">${compareResult.blendedApartmentCostPerMile.toFixed(3)}/mi</td>
                  <td className="px-4 py-3">${compareResult.blendedApartmentCost.toFixed(0)}/mo</td>
                  <td className="px-4 py-3">
                    Save ${compareResult.blendedMonthlySavingsVsPeakDcfc.toFixed(0)}/mo vs Peak DCFC
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* TAB 3: MEMBERSHIP BREAK-EVEN */}
      {tab === "membership" && (
        <div className="mt-6 grid gap-6 lg:grid-cols-[1fr_1.1fr]">
          <div className="space-y-4 rounded-2xl border border-[var(--line)] bg-slate-50/70 p-5">
            <div>
              <label className="block text-xs font-extrabold uppercase tracking-wider text-slate-500">
                Public Network Plan
              </label>
              <select
                value={networkSlug}
                onChange={(e) => {
                  setNetworkSlug(e.target.value);
                  setCustomFee(null);
                  setCustomStdRate(null);
                  setCustomMemRate(null);
                }}
                className="mt-1.5 w-full rounded-xl border border-[var(--line)] bg-white px-3.5 py-2.5 text-sm font-semibold text-emcink"
              >
                {NETWORKS.filter((n) => n.monthlyFee > 0).map((n) => (
                  <option key={n.slug} value={n.slug}>
                    {n.name} (${n.monthlyFee.toFixed(2)}/mo · ${n.standardRateKwh.toFixed(2)} → ${n.memberRateKwh.toFixed(2)}/kWh)
                  </option>
                ))}
              </select>
            </div>

            <div className="grid grid-cols-3 gap-3">
              <div>
                <label className="block text-[11px] font-bold text-slate-600">Monthly Fee ($)</label>
                <input
                  type="number"
                  min={1}
                  max={50}
                  step={0.5}
                  value={memFee}
                  onChange={(e) => setCustomFee(Number(e.target.value))}
                  className="mt-1 w-full rounded-lg border border-[var(--line)] bg-white px-2.5 py-2 text-sm font-bold"
                />
              </div>
              <div>
                <label className="block text-[11px] font-bold text-slate-600">Standard $/kWh</label>
                <input
                  type="number"
                  min={0.15}
                  max={1.0}
                  step={0.01}
                  value={memStdRate}
                  onChange={(e) => setCustomStdRate(Number(e.target.value))}
                  className="mt-1 w-full rounded-lg border border-[var(--line)] bg-white px-2.5 py-2 text-sm font-bold"
                />
              </div>
              <div>
                <label className="block text-[11px] font-bold text-slate-600">Member $/kWh</label>
                <input
                  type="number"
                  min={0.1}
                  max={0.95}
                  step={0.01}
                  value={memRate}
                  onChange={(e) => setCustomMemRate(Number(e.target.value))}
                  className="mt-1 w-full rounded-lg border border-[var(--line)] bg-white px-2.5 py-2 text-sm font-bold"
                />
              </div>
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-600">
                Typical Fast-Charge Session Size: <strong>{chargeWindowPct}%</strong> of {vehicle.usableKwh} kWh pack ({membershipResult.sessionKwhDelivered.toFixed(1)} kWh/session)
              </label>
              <input
                type="range"
                min={25}
                max={80}
                step={5}
                value={chargeWindowPct}
                onChange={(e) => setChargeWindowPct(Number(e.target.value))}
                className="mt-2 w-full accent-[#0284c7]"
              />
            </div>

            <div className="rounded-2xl bg-[#06131a] p-5 text-white">
              <p className="text-xs font-bold uppercase tracking-wider text-[#a3e635]">
                Break-Even Verdict
              </p>
              <p className="mt-1 font-display text-2xl sm:text-3xl font-extrabold">
                {membershipResult.breakEvenSessionsPerMonth} charges / month
              </p>
              <p className="mt-1 text-xs text-white/75">
                You break even after buying{" "}
                <strong className="text-white">
                  {Number.isFinite(membershipResult.breakEvenKwhPerMonth)
                    ? `${membershipResult.breakEvenKwhPerMonth.toFixed(0)} kWh`
                    : "N/A"}
                </strong>{" "}
                per month (~{membershipResult.exactBreakEvenSessions.toFixed(1)} sessions of{" "}
                {membershipResult.sessionKwhDelivered.toFixed(0)} kWh each).
              </p>
            </div>
          </div>

          <div className="overflow-x-auto rounded-2xl border border-[var(--line)]">
            <table className="w-full text-left text-xs sm:text-sm">
              <thead className="bg-emcsky text-[11px] uppercase text-emcink">
                <tr>
                  <th className="px-3 py-2.5">Charges/Mo</th>
                  <th className="px-3 py-2.5">Monthly kWh</th>
                  <th className="px-3 py-2.5">Pay-As-You-Go</th>
                  <th className="px-3 py-2.5">With Pass</th>
                  <th className="px-3 py-2.5">Net Savings</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[var(--line)]">
                {membershipResult.rows.slice(0, 7).map((r) => (
                  <tr
                    key={r.sessions}
                    className={
                      r.sessions === membershipResult.breakEvenSessionsPerMonth
                        ? "bg-emerald-50 font-bold"
                        : ""
                    }
                  >
                    <td className="px-3 py-2 font-semibold">{r.sessions}x / mo</td>
                    <td className="px-3 py-2">{r.monthlyKwh.toFixed(0)} kWh</td>
                    <td className="px-3 py-2">${r.nonMemberCost.toFixed(2)}</td>
                    <td className="px-3 py-2">${r.memberCost.toFixed(2)}</td>
                    <td
                      className={`px-3 py-2 font-bold ${
                        r.netSavings >= 0 ? "text-[#059669]" : "text-rose-600"
                      }`}
                    >
                      {r.netSavings >= 0
                        ? `+$${r.netSavings.toFixed(2)}`
                        : `-$${Math.abs(r.netSavings).toFixed(2)}`}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {/* Contextual Amazon Charger / Adapter Recommendation for Selected Vehicle */}
      <div className="mt-6">
        <AmazonAffiliateBox
          variant="compact"
          sectionTitle={`Compatible Charging Gear for ${vehicle.name}`}
          products={compatibleProducts}
          source={`calc-${vehicle.slug}`}
        />
      </div>
    </div>
  );
}
