import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Terms of Use | EVMileCost.com",
  description:
    "Terms of Use for EVMileCost.com operated by CARLOS LINGAN BORJA, Lima, Peru.",
  alternates: { canonical: `${SITE_URL}/terms-of-use/` },
};

export default function TermsOfUsePage() {
  return (
    <SimplePage
      title="Terms of Use"
      subtitle="Last updated: December 1, 2026"
      path="/terms-of-use/"
    >
      <p>
        By accessing <strong>EVMileCost.com</strong>, owned and operated by <strong>{LEGAL_OWNER}</strong>, domiciled in <strong>{LEGAL_LOCATION}</strong> (<a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>), you agree to the terms below.
      </p>
      <h2>1. Informational Estimates Only</h2>
      <p>
        All cost-per-mile estimates, utility rate benchmarks, PHEV fuel break-even thresholds, and charging membership calculations on this site are provided for educational and informational purposes. Actual charging costs vary by utility tariff changes, ambient weather, driving speed, station congestion fees, and vehicle condition.
      </p>
      <h2>2. Electrical &amp; Charging Safety</h2>
      <p>
        Any discussion of NEMA outlets, dryer splitters, extension cables, or NACS/CCS1 adapters is not a substitute for inspection by a licensed US electrician. Always follow the National Electrical Code (NEC) 80% continuous-load limit and your vehicle manufacturer&apos;s owner manual.
      </p>
      <h2>3. Intellectual Property</h2>
      <p>
        All original guides, calculator logic, data compilations, and media on EVMileCost.com belong to <strong>{LEGAL_OWNER}</strong>. You may link to our pages or quote brief excerpts with attribution.
      </p>
    </SimplePage>
  );
}
