import type { Metadata } from "next";
import Link from "next/link";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import ReadingProgress from "@/components/ReadingProgress";
import SplitHeading from "@/components/SplitHeading";
import ClientEffects from "@/components/ClientEffects";
import CalculatorWidget from "@/components/CalculatorWidget";
import OpenChatButton from "@/components/OpenChatButton";
import { JsonLd } from "@/components/Breadcrumbs";
import Hero from "@/components/home/Hero";
import ScrollStory from "@/components/home/ScrollStory";
import ChargingCurveFlow from "@/components/home/ChargingCurveFlow";
import ChargingCostOrbit from "@/components/home/ChargingCostOrbit";
import EvCostCounters from "@/components/home/EvCostCounters";
import HomeVsPublicSlider from "@/components/home/HomeVsPublicSlider";
import DriverScenariosCarousel, {
  type ScenarioCard,
} from "@/components/home/DriverScenariosCarousel";
import EssentialGearBlock from "@/components/home/EssentialGearBlock";
import CityAndVehicleExplorer from "@/components/home/CityAndVehicleExplorer";
import {
  OG_DEFAULT,
  SITE_URL,
  ambient,
  getCategories,
  safeHref,
} from "@/lib/content";

export const metadata: Metadata = {
  title:
    "EVMileCost.com | US EV & PHEV Charging Cost Per Mile Calculator & Apartment Guide",
  description:
    "Calculate EV and PHEV cost per mile, monthly spend, home vs. public charging costs, and charging membership break-even sessions for US apartment drivers.",
  alternates: { canonical: `${SITE_URL}/` },
  openGraph: {
    type: "website",
    url: `${SITE_URL}/`,
    title: "EVMileCost.com — US EV & PHEV Charging Cost Per Mile Calculator",
    description:
      "Interactive EV/PHEV cost-per-mile estimator, home vs. public charging comparison, membership break-even tool, and 1,200+ US guides.",
    images: [
      {
        url: OG_DEFAULT(),
        width: 1200,
        height: 800,
        alt: "EVMileCost.com — US Electric Vehicle & Apartment Charging Cost Guide",
      },
    ],
  },
};

const MARQUEE_1 = [
  "Tesla Model Y · 3.6 mi/kWh",
  "Hyundai Ioniq 5 · 3.5 mi/kWh",
  "Chevrolet Equinox EV · 3.4 mi/kWh",
  "Ford Mustang Mach-E · 3.1 mi/kWh",
  "Toyota RAV4 Prime PHEV · 42 mi EV",
  "Kia EV6 · 3.5 mi/kWh",
  "Rivian R1S · 2.5 mi/kWh",
  "Honda Prologue · 3.0 mi/kWh",
];

const MARQUEE_2 = [
  "Electrify America Pass+ ($7/mo)",
  "Tesla Supercharger (NACS V3/V4)",
  "EVgo PlusMAX ($12.99/mo)",
  "ChargePoint Apartment L2",
  "UL-2252 NACS-to-CCS1 Adapters",
  "120V/240V Portable Chargers",
  "Right-to-Charge Apartment Laws",
  "PHEV $/kWh vs Gas Break-Even",
];

const FAQ = [
  {
    q: "How much does it cost per mile to charge an EV in an apartment using public stations?",
    a: "For an average 3.4 mi/kWh electric SUV, home overnight charging at $0.12/kWh costs roughly $0.040/mile ($40 per 1,000 miles). Using shared apartment Level 2 stations at $0.29/kWh averages $0.096/mile ($96/month), while public DC fast charging runs $0.13–$0.18/mile depending on membership discounts and off-peak timing.",
  },
  {
    q: "How many times per month do I need to fast charge for a membership like Electrify America Pass+ to pay off?",
    a: "Electrify America Pass+ ($7.00/month) saves roughly $0.14/kWh over standard guest rates, breaking even at ~50 kWh/month—about 1.2 to 2 fast-charge sessions on a typical 75 kWh EV. Tesla's Non-Tesla Supercharger Membership ($12.99/month) breaks even around ~93 kWh/month (roughly 2 to 3 sessions).",
  },
  {
    q: "When is public charging more expensive than gasoline for a plug-in hybrid (PHEV)?",
    a: "For a 38 MPG Toyota RAV4 Prime at $3.45/gallon ($0.091/mile on gas), paying more than ~$0.23–$0.25/kWh at a public Level 2 charger makes electricity cost more per mile than gasoline. Apartment PHEV drivers win financially with free workplace L2, standard 120V outlets, or sub-$0.22/kWh garage charging.",
  },
  {
    q: "What portable charger or adapter should an apartment EV driver keep in the trunk?",
    a: "Most US apartment drivers benefit from a dual-voltage 120V/240V portable EVSE (with NEMA 5-15 and 14-50 plugs) plus the adapter matching their port: a UL-2252 NACS-to-CCS1 adapter and a Tesla-to-J1772 AC adapter for CCS1/J1772 vehicles, or a J1772-to-NACS adapter with a lock ring for Tesla/NACS cars.",
  },
  {
    q: "Does the calculator include charging losses and winter weather?",
    a: "Yes. Every calculation adjusts for wall-to-battery overhead (15% loss on 120V Level 1, 11% on 240V Level 2, and 6% on DC fast charging) as well as seasonal climate multipliers (+13% in hot 95°F+ summer A/C traffic and +28% in freezing winter weather).",
  },
];

export default function HomePage() {
  const cats = getCategories();

  const scenarios: ScenarioCard[] = [
    {
      img: ambient("home-apartment-l2"),
      t: "No Home Garage Playbook",
      d: "Blend free grocery/workplace L2 with off-peak DC fast charging to keep monthly spend under $95.",
      href: "/apartment-ev-charging-guides/owning-an-ev-in-an-apartment-without-home-charging/",
      alt: "Electric crossover parked at an apartment shared Level 2 pedestal",
    },
    {
      img: ambient("home-public-dcfc"),
      t: "Membership Break-Even Math",
      d: "See the exact kWh and monthly session threshold for EA Pass+, Tesla Non-Tesla, and EVgo PlusMAX.",
      href: "/ev-charging-membership-calculator/",
      alt: "EV charging at a public US DC fast charging station",
    },
    {
      img: ambient("home-phev-commute"),
      t: "PHEV Electric vs. Gas Line",
      d: "Find the exact $/kWh ceiling where plugging in a RAV4 Prime or Prius Prime beats gasoline.",
      href: "/phev-electric-vs-gas-costs/",
      alt: "Plug-in hybrid SUV plugged into a residential Level 2 charger",
    },
    {
      img: ambient("home-nacs-adapter"),
      t: "UL-2252 NACS Adapter Guide",
      d: "Unlock V3/V4 Superchargers and apartment Tesla Destination Chargers safely on CCS1/J1772 EVs.",
      href: "/nacs-and-j1772-charging-adapters/",
      alt: "Close-up of a NACS to CCS1 charging adapter connected cleanly",
    },
    {
      img: ambient("home-portable-trunk"),
      t: "120V & Dryer Outlet Charging",
      d: "Safe 12A NEMA 5-15 and 24A NEMA 14-30 dryer splitter setups for duplex and townhome renters.",
      href: "/portable-ev-chargers/",
      alt: "Portable dual-voltage EV charger packed in an electric vehicle trunk",
    },
    {
      img: ambient("home-winter-street"),
      t: "Winter Curbside & Cold Losses",
      d: "Manage +25% cold-weather consumption, Sentry Mode vampire drain, and frozen charge ports.",
      href: "/ev-charging-efficiency-and-kwh-math/cold-weather-ev-efficiency-loss-by-temperature/",
      alt: "Electric vehicle plugged in curbside during winter snow conditions",
    },
  ];

  return (
    <>
      <ReadingProgress />
      <Header variant="dark" />
      <JsonLd
        data={{
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "WebPage",
              "@id": `${SITE_URL}/#webpage`,
              url: `${SITE_URL}/`,
              name: "EVMileCost.com — US EV & PHEV Charging Cost Per Mile Calculator",
              inLanguage: "en-US",
              isPartOf: { "@id": `${SITE_URL}/#website` },
              primaryImageOfPage: `${SITE_URL}${OG_DEFAULT()}`,
            },
            {
              "@type": "FAQPage",
              "@id": `${SITE_URL}/#faq`,
              mainEntity: FAQ.map((f) => ({
                "@type": "Question",
                name: f.q,
                acceptedAnswer: { "@type": "Answer", text: f.a },
              })),
            },
          ],
        }}
      />

      <main>
        <Hero />

        {/* Dual Opposite Infinite Marquee */}
        <div className="relative border-b border-[var(--line)] bg-white py-5">
          <div className="marquee">
            {[0, 1].map((k) => (
              <div
                key={k}
                className="marquee-track font-display text-base sm:text-lg font-bold text-emcink/80"
                aria-hidden={k === 1}
              >
                {MARQUEE_1.map((t) => (
                  <span key={t} className="flex items-center gap-3 whitespace-nowrap">
                    <span className="h-2.5 w-2.5 rotate-45 rounded-[2px] bg-gradient-to-br from-[#a3e635] to-[#0284c7]" />
                    {t}
                  </span>
                ))}
              </div>
            ))}
          </div>
          <div className="marquee reverse mt-3" aria-hidden>
            {[0, 1].map((k) => (
              <div
                key={k}
                className="marquee-track text-xs sm:text-sm font-semibold uppercase tracking-[0.14em] text-emccyandeep/80"
              >
                {MARQUEE_2.map((t) => (
                  <span key={t} className="flex items-center gap-3 whitespace-nowrap">
                    <span className="h-1.5 w-1.5 rounded-full bg-emcemerald" />
                    {t}
                  </span>
                ))}
              </div>
            ))}
          </div>
        </div>

        {/* Embedded 3-in-1 Interactive Calculator */}
        <section id="calculator" className="wrap py-20">
          <div className="mb-8 flex flex-wrap items-end justify-between gap-4">
            <div>
              <span className="eyebrow">Interactive 3-in-1 Calculator</span>
              <SplitHeading
                text="Estimate Cost Per Mile,"
                accent={{ text: "Home vs. Public & Membership ROI", className: "text-emcemerald" }}
                className="section-title mt-3"
              />
            </div>
            <div className="flex flex-wrap gap-2">
              <Link href="/home-vs-public-charging-calculator/" className="btn btn-ghost !px-4 !py-2 text-xs">
                Home vs. Public Tool
              </Link>
              <Link href="/ev-charging-membership-calculator/" className="btn btn-ghost !px-4 !py-2 text-xs">
                Membership Break-Even Tool
              </Link>
            </div>
          </div>

          <CalculatorWidget defaultTab="mile" />
        </section>

        <ScrollStory />
        <ChargingCurveFlow />
        <ChargingCostOrbit />
        <EvCostCounters />
        <HomeVsPublicSlider />
        <DriverScenariosCarousel items={scenarios} />
        <EssentialGearBlock />
        <CityAndVehicleExplorer />

        {/* Bento Grid of All 13 Silos */}
        <section className="bg-emcsky/55 py-20 border-y border-[var(--line)]">
          <div className="wrap">
            <div className="flex flex-wrap items-end justify-between gap-4">
              <div>
                <span className="eyebrow">13 Topic Silos · 1,213 Guides</span>
                <h2 className="section-title mt-3 text-emcink">
                  Complete US EV &amp; PHEV Cost Library
                </h2>
              </div>
              <Link href="/html-sitemap/" className="btn btn-primary !px-5 !py-2.5 text-xs">
                View Full Sitemap →
              </Link>
            </div>

            <div className="mt-8 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
              {cats.map((c) => (
                <Link
                  key={c.slug}
                  href={safeHref(`/${c.slug}/`)}
                  className="card spot flex flex-col justify-between p-6"
                >
                  <div>
                    <div className="flex items-center justify-between gap-2">
                      <span
                        className={`rounded-full px-2.5 py-0.5 text-[10px] font-extrabold uppercase ${
                          c.group === "transactional"
                            ? "bg-amber-200 text-amber-950"
                            : "bg-emcsky text-emccyandeep"
                        }`}
                      >
                        {c.group === "transactional" ? "Amazon Gear Hub" : "Cost & SEO Hub"}
                      </span>
                      <span className="text-xs font-extrabold text-slate-400">
                        {c.count} guides
                      </span>
                    </div>
                    <h3 className="mt-3 font-display text-xl font-extrabold text-emcink">
                      {c.name}
                    </h3>
                    <p className="mt-2 text-xs text-[var(--muted)] leading-relaxed">
                      {c.description}
                    </p>
                  </div>
                  <span className="mt-4 text-xs font-extrabold text-emccyandeep">
                    Explore hub →
                  </span>
                </Link>
              ))}
            </div>
          </div>
        </section>

        {/* Home FAQs */}
        <section className="wrap py-20">
          <div className="max-w-3xl">
            <span className="eyebrow">Common Questions</span>
            <h2 className="section-title mt-3 text-emcink">
              EV &amp; Apartment Charging FAQ
            </h2>
            <div className="mt-7 space-y-3">
              {FAQ.map((f) => (
                <details
                  key={f.q}
                  className="group rounded-2xl border border-[var(--line)] bg-white p-5 open:border-[#10b981]/50 open:shadow-sm"
                >
                  <summary className="cursor-pointer list-none font-display text-base font-bold text-emcink flex items-center justify-between gap-3">
                    <span>{f.q}</span>
                    <span className="text-emccyan group-open:rotate-45 transition text-xl">+</span>
                  </summary>
                  <p className="mt-3 text-sm leading-relaxed text-[var(--muted)]">{f.a}</p>
                </details>
              ))}
            </div>
          </div>
        </section>
      </main>

      <Footer />
      <ClientEffects />
    </>
  );
}
