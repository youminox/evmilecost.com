import pricingData from "@/data/pricing.json";
import vehiclesData from "@/data/vehicles.json";
import citiesData from "@/data/cities.json";
import networksData from "@/data/networks.json";

export type VehicleSpec = (typeof vehiclesData)[number];
export type CitySpec = (typeof citiesData)[number];
export type NetworkSpec = (typeof networksData)[number];

export const VEHICLES: VehicleSpec[] = vehiclesData;
export const CITIES: CitySpec[] = citiesData;
export const NETWORKS: NetworkSpec[] = networksData;
export const PRICING = pricingData;

export type EfficiencyMode = "level1_ac" | "level2_ac" | "dcfc";
export type ClimateMode = "mild" | "hot_summer" | "freezing_winter";

export interface EvMileCostInput {
  epaMiPerKwh: number;
  powertrain: "BEV" | "PHEV";
  phevHybridMpg?: number;
  monthlyMiles: number;
  electricSharePct: number; // 0..100 (100 for BEVs)
  ratePerKwh: number;
  efficiencyMode: EfficiencyMode;
  climateMode: ClimateMode;
  gasPricePerGal: number;
  comparisonGasMpg: number;
}

export interface EvMileCostResult {
  realMiPerKwh: number;
  kwhPer100MiVehicle: number;
  kwhPer100MiWall: number;
  chargingEfficiency: number;
  chargingLossPct: number;
  climateMultiplier: number;
  electricMilesPerMonth: number;
  gasMilesPerMonth: number;
  monthlyWallKwh: number;
  costPerMileElectric: number;
  costPerMileGas: number;
  costPerMileBlended: number;
  monthlyElectricCost: number;
  monthlyGasCost: number;
  monthlyTotalCost: number;
  annualTotalCost: number;
  monthlyBaselineGasCost: number;
  monthlySavingsVsGas: number;
  annualSavingsVsGas: number;
  phevPublicBreakEvenRateKwh: number;
}

export function calculateEvMileCost(input: EvMileCostInput): EvMileCostResult {
  const effSpec = PRICING.chargingEfficiency[input.efficiencyMode];
  const climSpec = PRICING.climateFactors[input.climateMode];

  const safeMiPerKwh = Math.max(1.0, input.epaMiPerKwh || 3.4);
  const realMiPerKwh = safeMiPerKwh / climSpec.multiplier;
  const kwhPer100MiVehicle = 100 / realMiPerKwh;
  const kwhPer100MiWall = kwhPer100MiVehicle / effSpec.efficiency;

  const electricShare =
    input.powertrain === "BEV"
      ? 1
      : Math.min(100, Math.max(0, input.electricSharePct)) / 100;
  const electricMilesPerMonth = input.monthlyMiles * electricShare;
  const gasMilesPerMonth = input.monthlyMiles * (1 - electricShare);

  const monthlyWallKwh = (electricMilesPerMonth / realMiPerKwh) / effSpec.efficiency;
  const costPerMileElectric = (1 / realMiPerKwh / effSpec.efficiency) * input.ratePerKwh;

  const activeGasMpg =
    input.powertrain === "PHEV" && input.phevHybridMpg
      ? Math.max(10, input.phevHybridMpg)
      : Math.max(10, input.comparisonGasMpg);
  const costPerMileGas = input.gasPricePerGal / activeGasMpg;

  const monthlyElectricCost = monthlyWallKwh * input.ratePerKwh;
  const monthlyGasCost = (gasMilesPerMonth / activeGasMpg) * input.gasPricePerGal;
  const monthlyTotalCost = monthlyElectricCost + monthlyGasCost;
  const costPerMileBlended =
    input.monthlyMiles > 0 ? monthlyTotalCost / input.monthlyMiles : costPerMileElectric;

  const baselineMpg = Math.max(10, input.comparisonGasMpg || 28);
  const monthlyBaselineGasCost = (input.monthlyMiles / baselineMpg) * input.gasPricePerGal;
  const monthlySavingsVsGas = monthlyBaselineGasCost - monthlyTotalCost;

  // Break-even $/kWh where electric-mode cost/mile equals gas-mode cost/mile
  const phevPublicBreakEvenRateKwh =
    (input.gasPricePerGal / activeGasMpg) * realMiPerKwh * effSpec.efficiency;

  return {
    realMiPerKwh,
    kwhPer100MiVehicle,
    kwhPer100MiWall,
    chargingEfficiency: effSpec.efficiency,
    chargingLossPct: effSpec.lossPct,
    climateMultiplier: climSpec.multiplier,
    electricMilesPerMonth,
    gasMilesPerMonth,
    monthlyWallKwh,
    costPerMileElectric,
    costPerMileGas,
    costPerMileBlended,
    monthlyElectricCost,
    monthlyGasCost,
    monthlyTotalCost,
    annualTotalCost: monthlyTotalCost * 12,
    monthlyBaselineGasCost,
    monthlySavingsVsGas,
    annualSavingsVsGas: monthlySavingsVsGas * 12,
    phevPublicBreakEvenRateKwh,
  };
}

export interface ChargingScenarioRow {
  key: string;
  label: string;
  rateKwh: number;
  efficiencyPct: number;
  costPerMile: number;
  monthlyCost: number;
  annualCost: number;
  monthlyDeltaVsHomeTou: number;
}

export function compareHomeVsPublic(opts: {
  epaMiPerKwh: number;
  monthlyMiles: number;
  climateMode: ClimateMode;
  homeTouRate: number;
  homeResRate: number;
  apartmentL2Rate: number;
  publicDcfcRate: number;
  workplaceFreeSharePct: number;
}): {
  scenarios: ChargingScenarioRow[];
  blendedApartmentCost: number;
  blendedApartmentCostPerMile: number;
  blendedMonthlySavingsVsPeakDcfc: number;
} {
  const clim = PRICING.climateFactors[opts.climateMode].multiplier;
  const realMiPerKwh = Math.max(1.0, opts.epaMiPerKwh) / clim;

  const makeRow = (
    key: string,
    label: string,
    rateKwh: number,
    eff: number
  ): ChargingScenarioRow => {
    const cpm = (1 / realMiPerKwh / eff) * rateKwh;
    const mo = cpm * opts.monthlyMiles;
    return {
      key,
      label,
      rateKwh,
      efficiencyPct: Math.round(eff * 100),
      costPerMile: cpm,
      monthlyCost: mo,
      annualCost: mo * 12,
      monthlyDeltaVsHomeTou: 0,
    };
  };

  const rows = [
    makeRow("home_tou", "Home Overnight Off-Peak (L2)", opts.homeTouRate, 0.89),
    makeRow("home_res", "Home Residential Standard (L2)", opts.homeResRate, 0.89),
    makeRow("home_l1", "Home / Garage 120V Outlet (L1)", opts.homeResRate, 0.85),
    makeRow("apt_l2", "Apartment Shared Garage (L2)", opts.apartmentL2Rate, 0.89),
    makeRow("dcfc_offpeak", "Public DC Fast Off-Peak", Math.max(0.24, opts.publicDcfcRate - 0.14), 0.94),
    makeRow("dcfc_peak", "Public DC Fast Peak", opts.publicDcfcRate, 0.94),
  ];

  const baseTou = rows[0].monthlyCost;
  for (const r of rows) {
    r.monthlyDeltaVsHomeTou = r.monthlyCost - baseTou;
  }

  const freeShare = Math.min(90, Math.max(0, opts.workplaceFreeSharePct)) / 100;
  const paidShare = 1 - freeShare;
  const offPeakRate = Math.max(0.24, opts.publicDcfcRate - 0.14);
  const blendedCpm = paidShare * ((1 / realMiPerKwh / 0.94) * offPeakRate);
  const blendedMo = blendedCpm * opts.monthlyMiles;
  const peakMo = rows[rows.length - 1].monthlyCost;

  return {
    scenarios: rows,
    blendedApartmentCost: blendedMo,
    blendedApartmentCostPerMile: blendedCpm,
    blendedMonthlySavingsVsPeakDcfc: Math.max(0, peakMo - blendedMo),
  };
}

export interface MembershipBreakEvenResult {
  netPerKwhSavings: number;
  breakEvenKwhPerMonth: number;
  sessionKwhDelivered: number;
  breakEvenSessionsPerMonth: number;
  exactBreakEvenSessions: number;
  rows: Array<{
    sessions: number;
    monthlyKwh: number;
    nonMemberCost: number;
    memberCost: number;
    netSavings: number;
    profitable: boolean;
  }>;
}

export function calculateMembershipBreakEven(opts: {
  monthlyFee: number;
  standardRateKwh: number;
  memberRateKwh: number;
  standardSessionFee: number;
  memberSessionFee: number;
  batteryUsableKwh: number;
  chargeWindowPct?: number; // default 60% (20% -> 80%)
}): MembershipBreakEvenResult {
  const windowRatio = (opts.chargeWindowPct ?? 60) / 100;
  const sessionKwhDelivered = Math.max(8, opts.batteryUsableKwh * windowRatio);
  const netPerKwhSavings = Math.max(0, opts.standardRateKwh - opts.memberRateKwh);
  const sessionFeeSavings = Math.max(0, opts.standardSessionFee - opts.memberSessionFee);

  const perSessionSavings = sessionKwhDelivered * netPerKwhSavings + sessionFeeSavings;
  const exactBreakEvenSessions =
    perSessionSavings > 0 ? opts.monthlyFee / perSessionSavings : Infinity;
  const breakEvenSessionsPerMonth =
    Number.isFinite(exactBreakEvenSessions) ? Math.ceil(exactBreakEvenSessions) : 99;

  const breakEvenKwhPerMonth =
    netPerKwhSavings > 0 ? opts.monthlyFee / netPerKwhSavings : Infinity;

  const rows = Array.from({ length: 10 }, (_, idx) => {
    const sessions = idx + 1;
    const monthlyKwh = sessions * sessionKwhDelivered;
    const nonMemberCost =
      monthlyKwh * opts.standardRateKwh + sessions * opts.standardSessionFee;
    const memberCost =
      opts.monthlyFee + monthlyKwh * opts.memberRateKwh + sessions * opts.memberSessionFee;
    const netSavings = nonMemberCost - memberCost;
    return {
      sessions,
      monthlyKwh,
      nonMemberCost,
      memberCost,
      netSavings,
      profitable: netSavings > 0,
    };
  });

  return {
    netPerKwhSavings,
    breakEvenKwhPerMonth,
    sessionKwhDelivered,
    breakEvenSessionsPerMonth,
    exactBreakEvenSessions,
    rows,
  };
}
