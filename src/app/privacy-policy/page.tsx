import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Privacy Policy | EVMileCost.com",
  description:
    "Privacy Policy for EVMileCost.com operated by CARLOS LINGAN BORJA (Lima, Peru · info@charlielingan.com).",
  alternates: { canonical: `${SITE_URL}/privacy-policy/` },
};

export default function PrivacyPolicyPage() {
  return (
    <SimplePage
      title="Privacy Policy"
      subtitle="Last updated: December 1, 2026"
      path="/privacy-policy/"
    >
      <p>
        This Privacy Policy describes how <strong>EVMileCost.com</strong>, owned and operated by <strong>{LEGAL_OWNER}</strong>, domiciled in <strong>{LEGAL_LOCATION}</strong> (contact email:{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>), collects, uses, and safeguards information when you visit our website.
      </p>
      <h2>1. Data We Collect</h2>
      <ul>
        <li><strong>Calculator Inputs:</strong> All calculations run directly in your browser without requiring registration or personally identifiable information.</li>
        <li><strong>AI Chat Interactions:</strong> If you use our online EV Cost Advisor chat, your questions, anonymized visitor/session identifier, page URL, and outbound link clicks are stored securely to deliver responses and improve accuracy.</li>
        <li><strong>Server &amp; Analytics Logs:</strong> Standard HTTP metadata (IP address, browser type, referrer) may be processed by our hosting provider and advertising partners.</li>
      </ul>
      <h2>2. Google AdSense &amp; Third-Party Cookies</h2>
      <p>
        We use Google AdSense (Publisher ID: <code>pub-1070738569472471</code>) to serve advertisements. Google and its partners may use cookies to serve ads based on your prior visits to this website or other websites. You may opt out of personalized advertising by visiting Google Ads Settings.
      </p>
      <h2>3. Amazon Associates Program</h2>
      <p>
        When you click outbound links to Amazon.com or Amazon.es, Amazon may place cookies to track qualifying affiliate purchases as outlined in their privacy notices.
      </p>
      <h2>4. Your Rights &amp; Contact</h2>
      <p>
        To request deletion of chat session records or ask privacy questions, write to{" "}
        <strong>{LEGAL_OWNER}</strong> ({LEGAL_LOCATION}) at{" "}
        <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>.
      </p>
    </SimplePage>
  );
}
