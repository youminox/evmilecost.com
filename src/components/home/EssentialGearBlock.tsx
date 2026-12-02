"use client";

import { useState } from "react";
import { getProductsByIds } from "@/lib/amazon";
import AmazonAffiliateBox from "../AmazonAffiliateBox";

const TABS = [
  {
    key: "portable",
    label: "Portable L1/L2 Chargers",
    title: "Dual-Voltage 120V/240V Portable Chargers for Apartment Outlets",
    ids: [
      "lectron-level-1-2-portable-j1772-40a",
      "lectron-level-1-2-portable-nacs",
      "j-plus-booster-2-portable-evse",
    ],
  },
  {
    key: "adapters",
    label: "UL-2252 NACS & L2 Adapters",
    title: "Supercharger & Destination Charger Adapters for CCS1 & J1772 EVs",
    ids: [
      "lectron-vortex-nacs-to-ccs1",
      "a2z-typhoon-pro-nacs-to-ccs1",
      "lectron-tesla-to-j1772-48a",
    ],
  },
  {
    key: "cables",
    label: "L2 Wallboxes & Extension Cords",
    title: "Plug-In Smart Level 2 Chargers, Lockboxes & 20–40 Ft Extensions",
    ids: [
      "chargepoint-home-flex-nema-14-50",
      "ev-j1772-extension-cable-20ft",
      "nema-14-50-splitter-smart-dryer",
    ],
  },
  {
    key: "accessories",
    label: "Apartment & Winter Kit",
    title: "12V EV Jump Starters, Tire Inflators & Cold-Weather Port Shields",
    ids: [
      "noco-boost-gb40-jump-starter",
      "fanttik-x8-apex-tire-inflator",
      "magnetic-ev-charge-port-cover",
    ],
  },
];

export default function EssentialGearBlock() {
  const [active, setActive] = useState(TABS[0].key);
  const current = TABS.find((t) => t.key === active) || TABS[0];
  const products = getProductsByIds(current.ids, 3);

  return (
    <section className="wrap py-20">
      <div className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <span className="eyebrow">Amazon US & ES Hardware Hub</span>
          <h2 className="section-title mt-3 text-emcink">
            Essential Chargers, Adapters & Apartment Gear
          </h2>
        </div>
        <div className="flex flex-wrap gap-2">
          {TABS.map((t) => (
            <button
              key={t.key}
              type="button"
              onClick={() => setActive(t.key)}
              className={`rounded-full px-4 py-2 text-xs font-bold transition ${
                active === t.key
                  ? "bg-[#06131a] text-[#a3e635]"
                  : "bg-slate-100 text-slate-700 hover:bg-slate-200"
              }`}
            >
              {t.label}
            </button>
          ))}
        </div>
      </div>

      <AmazonAffiliateBox
        variant="showcase"
        sectionTitle={current.title}
        sectionSubtitle="Compatible with US NACS, CCS1, and J1772 electric and plug-in hybrid vehicles."
        products={products}
        source={`home-gear-${current.key}`}
      />
    </section>
  );
}
