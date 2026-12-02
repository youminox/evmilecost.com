"use client";

import CalculatorWidget from "./CalculatorWidget";
import AmazonAffiliateBox from "./AmazonAffiliateBox";
import { getContextualAmazonProducts } from "@/lib/amazon";

export default function MembershipBreakEvenTool() {
  const products = getContextualAmazonProducts({
    pillar: "nacs-and-j1772-charging-adapters",
    slug: "nacs-to-ccs1-membership",
    count: 3,
  });

  return (
    <div className="space-y-10">
      <CalculatorWidget defaultTab="membership" />
      <AmazonAffiliateBox
        variant="showcase"
        sectionTitle="Unlock More Off-Peak Public Networks With UL-2252 & Level 2 Adapters"
        sectionSubtitle="Don't get trapped on one expensive network—carry NACS-to-CCS1 and Tesla-to-J1772 adapters in your glovebox."
        products={products}
        source="tool-membership"
      />
    </div>
  );
}
