import type { Metadata } from "next";
import SimplePage from "@/components/SimplePage";
import { LEGAL_EMAIL, LEGAL_LOCATION, LEGAL_OWNER, SITE_URL } from "@/lib/content";

export const metadata: Metadata = {
  title: "Contact EVMileCost.com | CARLOS LINGAN BORJA",
  description:
    "Contact CARLOS LINGAN BORJA (info@charlielingan.com) regarding EVMileCost.com calculators, utility tariff updates, or privacy requests.",
  alternates: { canonical: `${SITE_URL}/contact/` },
};

export default function ContactPage() {
  return (
    <SimplePage
      title="Contact Us"
      subtitle="Reach the EVMileCost.com editorial team for utility rate updates, calculator feedback, or legal inquiries."
      path="/contact/"
    >
      <p>
        We welcome corrections on local US electric utility Time-of-Use tariffs, public charging network rate cards, and Right-to-Charge state legislation.
      </p>
      <h2>Publisher Contact Details</h2>
      <ul>
        <li><strong>Owner &amp; Operator:</strong> {LEGAL_OWNER}</li>
        <li><strong>Domicile:</strong> {LEGAL_LOCATION}</li>
        <li>
          <strong>Email:</strong>{" "}
          <a href={`mailto:${LEGAL_EMAIL}`}>{LEGAL_EMAIL}</a>
        </li>
        <li><strong>Website:</strong> {SITE_URL}</li>
      </ul>
      <p>
        Please include the city, electric utility name, or vehicle model when reporting a tariff update so our team can verify and update our benchmark files promptly.
      </p>
    </SimplePage>
  );
}
