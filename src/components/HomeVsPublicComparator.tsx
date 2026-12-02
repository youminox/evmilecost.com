"use client";

import CalculatorWidget from "./CalculatorWidget";
import AmazonAffiliateBox from "./AmazonAffiliateBox";
import { getContextualAmazonProducts } from "@/lib/amazon";

export default function HomeVsPublicComparator() {
  const products = getContextualAmazonProducts({
    pillar: "portable-ev-chargers",
    slug: "home-vs-public-charging",
    count: 3,
  });

  return (
    <div className="space-y-10">
      <CalculatorWidget defaultTab="compare" />
      <AmazonAffiliateBox
        variant="showcase"
        sectionTitle="Cut Public Charging Costs With Dual-Voltage Portable EVSEs & Adapters"
        sectionSubtitle="Equip your apartment trunk to use 120V outlets, 240V dryer plugs, and free Destination Chargers."
        products={products}
        source="tool-home-vs-public"
      />
    </div>
  );
}
