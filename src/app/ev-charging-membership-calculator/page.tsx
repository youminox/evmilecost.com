import type { Metadata } from "next";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import Breadcrumbs from "@/components/Breadcrumbs";
import MembershipBreakEvenTool from "@/components/MembershipBreakEvenTool";
import ClientEffects from "@/components/ClientEffects";
import { SITE_URL, OG_DEFAULT } from "@/lib/content";

export const metadata: Metadata = {
  title: "EV Charging Membership Break-Even Calculator | EVMileCost.com",
  description:
    "Find out exactly how many public fast charges per month make Electrify America Pass+, Tesla Supercharger Membership, or EVgo PlusMAX profitable.",
  alternates: { canonical: `${SITE_URL}/ev-charging-membership-calculator/` },
  openGraph: {
    type: "website",
    url: `${SITE_URL}/ev-charging-membership-calculator/`,
    title: "EV Charging Membership Break-Even Calculator | EVMileCost.com",
    description:
      "Calculate exact monthly sessions and kWh needed to profit from US EV charging network memberships.",
    images: [{ url: OG_DEFAULT(), width: 1200, height: 800, alt: "EV Charging Membership Break-Even Calculator" }],
  },
};

export default function MembershipCalculatorPage() {
  return (
    <>
      <Header />
      <main className="pt-[68px]">
        <section className="bg-gradient-to-b from-emcsky via-white to-white py-12 border-b border-[var(--line)]">
          <div className="wrap">
            <Breadcrumbs
              items={[
                {
                  name: "Charging Membership Break-Even Calculator",
                  href: "/ev-charging-membership-calculator/",
                },
              ]}
            />
            <h1 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold text-emcink">
              EV Charging Membership Break-Even Calculator
            </h1>
            <p className="mt-3 max-w-2xl text-base text-[var(--muted)]">
              Enter your vehicle battery size and monthly network fee to see the exact number of charging sessions per month where a membership starts saving you money.
            </p>
          </div>
        </section>

        <section className="wrap py-12">
          <MembershipBreakEvenTool />
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
