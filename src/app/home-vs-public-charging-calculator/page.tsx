import type { Metadata } from "next";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import Breadcrumbs from "@/components/Breadcrumbs";
import HomeVsPublicComparator from "@/components/HomeVsPublicComparator";
import ClientEffects from "@/components/ClientEffects";
import { SITE_URL, OG_DEFAULT } from "@/lib/content";

export const metadata: Metadata = {
  title: "Home vs. Public EV Charging Calculator (Apartments) | EVMileCost.com",
  description:
    "Compare Home Off-Peak TOU, 120V outlets, Apartment Shared Level 2, and Public DC Fast Charging costs per mile and per month for US renters.",
  alternates: { canonical: `${SITE_URL}/home-vs-public-charging-calculator/` },
  openGraph: {
    type: "website",
    url: `${SITE_URL}/home-vs-public-charging-calculator/`,
    title: "Home vs. Public EV Charging Calculator | EVMileCost.com",
    description:
      "Side-by-side apartment vs. home EV charging cost comparator across 150 US cities.",
    images: [{ url: OG_DEFAULT(), width: 1200, height: 800, alt: "Home vs Public EV Charging Calculator" }],
  },
};

export default function HomeVsPublicChargingCalculatorPage() {
  return (
    <>
      <Header />
      <main className="pt-[68px]">
        <section className="bg-gradient-to-b from-emcsky via-white to-white py-12 border-b border-[var(--line)]">
          <div className="wrap">
            <Breadcrumbs
              items={[
                {
                  name: "Home vs. Public Charging Calculator",
                  href: "/home-vs-public-charging-calculator/",
                },
              ]}
            />
            <h1 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold text-emcink">
              Home vs. Public Charging Cost Comparator
            </h1>
            <p className="mt-3 max-w-2xl text-base text-[var(--muted)]">
              Compare overnight home TOU, apartment garage Level 2, workplace free L2 blends, and public DC fast charging for your exact EV and US city.
            </p>
          </div>
        </section>

        <section className="wrap py-12">
          <HomeVsPublicComparator />
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
