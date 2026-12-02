import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "About EVMileCost.com | CARLOS LINGAN BORJA",
  description:
    "Learn about EVMileCost.com, our EV and PHEV cost-per-mile calculation methodology, and publisher CARLOS LINGAN BORJA (Lima, Peru).",
  alternates: { canonical: `${SITE_URL}/about/` },
};

export default function AboutPage() {
  return (
    <SimplePage
      title="About EVMileCost.com"
      subtitle="Independent US electric vehicle and plug-in hybrid charging economics for apartment renters and public-network drivers."
      path="/about/"
    >
      <p>
        <strong>EVMileCost.com</strong> is an independent digital publication and interactive calculator suite built to help electric vehicle (BEV) and plug-in hybrid (PHEV) drivers in the United States understand their true driving energy costs—especially apartment and condo residents who rely on shared Level 2 garages and public DC fast charging networks.
      </p>
      <h2>Publisher &amp; Legal Ownership</h2>
      <p>
        This website is owned and operated by <strong>{LEGAL_OWNER}</strong>, domiciled in <strong>{LEGAL_LOCATION}</strong>. For editorial inquiries, utility rate corrections, or partnership questions, contact{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>.
      </p>
      <h2>Our Cost Modeling Methodology</h2>
      <ul>
        <li><strong>Wall-to-Wheel Losses:</strong> Rather than quoting optimistic dashboard mi/kWh figures, our calculators apply realistic AC/DC charging overhead (15% loss for 120V Level 1, 11% for 240V Level 2, and 6% for DC fast charging).</li>
        <li><strong>Seasonal Climate Multipliers:</strong> Freezing winter heating and hot summer A/C loads are explicitly modeled across 150 US metro areas.</li>
        <li><strong>Membership Break-Even Math:</strong> Every public charging pass recommendation shows the exact monthly kWh and session count needed to turn a profit.</li>
      </ul>
    </SimplePage>
  );
}
