import type { Metadata } from "next";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import Breadcrumbs, { JsonLd } from "@/components/Breadcrumbs";
import CalculatorWidget from "@/components/CalculatorWidget";
import ClientEffects from "@/components/ClientEffects";
import { SITE_URL, OG_DEFAULT } from "@/lib/content";

export const metadata: Metadata = {
  title: "EV & PHEV Cost-Per-Mile Calculator (US 2026) | EVMileCost.com",
  description:
    "Calculate your EV or PHEV cost per mile, monthly electric spend, wall-to-wheel charging losses, and public vs. home charging costs across 85 vehicles and 150 US cities.",
  alternates: { canonical: `${SITE_URL}/ev-cost-per-mile-calculator/` },
  openGraph: {
    type: "website",
    url: `${SITE_URL}/ev-cost-per-mile-calculator/`,
    title: "EV & PHEV Cost-Per-Mile Calculator | EVMileCost.com",
    description:
      "Interactive EV/PHEV cost-per-mile & monthly charging spend estimator for US apartment and home drivers.",
    images: [{ url: OG_DEFAULT(), width: 1200, height: 800, alt: "EV Cost Per Mile Calculator" }],
  },
};

export default function EvCostPerMileCalculatorPage() {
  return (
    <>
      <Header />
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@type": "WebApplication",
          name: "EVMileCost.com EV & PHEV Cost-Per-Mile Calculator",
          url: `${SITE_URL}/ev-cost-per-mile-calculator/`,
          applicationCategory: "FinanceApplication",
          operatingSystem: "All",
        }}
      />
      <main className="pt-[68px]">
        <section className="bg-gradient-to-b from-emcsky via-white to-white py-12 border-b border-[var(--line)]">
          <div className="wrap">
            <Breadcrumbs
              items={[
                {
                  name: "EV Cost-Per-Mile Calculator",
                  href: "/ev-cost-per-mile-calculator/",
                },
              ]}
            />
            <h1 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold text-emcink">
              EV &amp; PHEV Cost-Per-Mile Calculator
            </h1>
            <p className="mt-3 max-w-2xl text-base text-[var(--muted)]">
              Select from 85 US electric and plug-in hybrid vehicles, adjust monthly miles and electric-mode share, pick any of 150 US cities or your exact $/kWh rate, and see real wall-to-wheel cost per mile.
            </p>
          </div>
        </section>

        <section className="wrap py-12">
          <CalculatorWidget defaultTab="mile" />
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
