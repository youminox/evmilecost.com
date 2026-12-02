import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Editorial Policy | EVMileCost.com",
  description:
    "Editorial standards, EPA efficiency sources, and utility tariff verification on EVMileCost.com.",
  alternates: { canonical: `${SITE_URL}/editorial-policy/` },
};

export default function EditorialPolicyPage() {
  return (
    <SimplePage
      title="Editorial Policy"
      subtitle="How we verify EV efficiency, utility tariffs, and charging hardware specs"
      path="/editorial-policy/"
    >
      <p>
        <strong>EVMileCost.com</strong> is published by <strong>{LEGAL_OWNER}</strong> ({LEGAL_LOCATION} · <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>). Our editorial mission is to give US EV and PHEV drivers honest, mathematically transparent charging cost guidance.
      </p>
      <h2>1. Data Sources &amp; Formulas</h2>
      <ul>
        <li><strong>Vehicle Efficiency:</strong> Based on US EPA combined ratings converted to usable mi/kWh and adjusted for real-world Level 1 (15%), Level 2 (11%), and DC fast charging (6%) wall-to-battery losses.</li>
        <li><strong>Utility &amp; Public Network Tariffs:</strong> Grounded in published residential/TOU utility schedules and major public charging network pricing tiers.</li>
        <li><strong>Hardware Safety:</strong> We prioritize UL, cETLus, CSA, and UL 2252 safety-tested portable chargers, Level 2 EVSEs, and DC fast-charging adapters.</li>
      </ul>
      <h2>2. Editorial Independence</h2>
      <p>
        Affiliate partnerships with Amazon Associates and display advertising via Google AdSense never influence our mathematical break-even formulas or cost-per-mile rankings.
      </p>
    </SimplePage>
  );
}
