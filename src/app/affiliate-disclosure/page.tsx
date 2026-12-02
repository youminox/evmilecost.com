import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Affiliate Disclosure | EVMileCost.com",
  description:
    "Amazon Associates affiliate disclosure for EVMileCost.com operated by CARLOS LINGAN BORJA.",
  alternates: { canonical: `${SITE_URL}/affiliate-disclosure/` },
};

export default function AffiliateDisclosurePage() {
  return (
    <SimplePage
      title="Affiliate Disclosure"
      subtitle="Transparency regarding Amazon Associates links on EVMileCost.com"
      path="/affiliate-disclosure/"
    >
      <p>
        <strong>EVMileCost.com</strong> is owned and operated by <strong>{LEGAL_OWNER}</strong>, domiciled in <strong>{LEGAL_LOCATION}</strong> (<a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>).
      </p>
      <h2>Amazon Associates Program Statement</h2>
      <p>
        EVMileCost.com is a participant in the <strong>Amazon Services LLC Associates Program</strong> (Tracking ID: <code>evmilecost-20</code>) and the <strong>Amazon EU Associates Programme</strong> (Tracking ID: <code>evmilecost-21</code>), affiliate advertising programs designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com and Amazon.es.
      </p>
      <p>
        <strong>As an Amazon Associate we earn from qualifying purchases.</strong> Clicking an affiliate link never increases the price you pay on Amazon.
      </p>
      <h2>No Fabricated Pricing or Star Ratings</h2>
      <p>
        Product pricing and availability on Amazon change frequently. We describe portable EV chargers, NACS-to-CCS1 adapters, extension cords, and accessories by their verified electrical specifications (amperage, voltage, NEMA plug, and UL/CSA/ETL certifications) and link directly to Amazon so you can verify live pricing and customer reviews.
      </p>
    </SimplePage>
  );
}
