import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Cookie Policy | EVMileCost.com",
  description:
    "Cookie Policy for EVMileCost.com (CARLOS LINGAN BORJA, Lima, Peru, info@charlielingan.com).",
  alternates: { canonical: `${SITE_URL}/cookie-policy/` },
};

export default function CookiePolicyPage() {
  return (
    <SimplePage
      title="Cookie Policy"
      subtitle="How cookies and local storage operate on EVMileCost.com"
      path="/cookie-policy/"
    >
      <p>
        <strong>EVMileCost.com</strong>, operated by <strong>{LEGAL_OWNER}</strong> ({LEGAL_LOCATION} · <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>), uses minimal browser storage and third-party cookies to support site features and monetization.
      </p>
      <h2>1. Essential Local Storage</h2>
      <p>
        Our AI Charging Advisor stores an anonymous <code>emc_visitor_id</code> and <code>emc_chat_session_id</code> in browser <code>localStorage</code> so your conversation persists across pages.
      </p>
      <h2>2. Advertising &amp; Affiliate Cookies</h2>
      <ul>
        <li><strong>Google AdSense:</strong> Uses cookies (such as the DART/DoubleClick cookie) to serve relevant ads and measure performance.</li>
        <li><strong>Amazon Associates:</strong> Outbound product links include our tracking tags (<code>evmilecost-20</code> on Amazon.com and <code>evmilecost-21</code> on Amazon.es) so Amazon can attribute qualifying purchases within its standard cookie window.</li>
      </ul>
      <p>
        You can clear or block cookies anytime in your browser settings.
      </p>
    </SimplePage>
  );
}
