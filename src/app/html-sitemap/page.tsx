import type { Metadata } from "next";
import Link from "next/link";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import Breadcrumbs from "@/components/Breadcrumbs";
import AmazonAffiliateBox from "@/components/AmazonAffiliateBox";
import { getContextualAmazonProducts } from "@/lib/amazon";
import {
  SITE_URL,
  getArticlesIn,
  getCategories,
  safeHref,
} from "@/lib/content";

export const metadata: Metadata = {
  title: "Full HTML Sitemap (1,225+ Pages) | EVMileCost.com",
  description:
    "Browse every calculator, category hub, EV/PHEV cost guide, 150 US city benchmarks, and 200 Amazon EV charger and adapter guides on EVMileCost.com.",
  alternates: { canonical: `${SITE_URL}/html-sitemap/` },
};

export default function HtmlSitemapPage() {
  const cats = getCategories();
  const products = getContextualAmazonProducts({ count: 3 });

  return (
    <>
      <Header />
      <main className="pt-[68px]">
        <section className="bg-gradient-to-b from-emcsky via-white to-white py-12 border-b border-[var(--line)]">
          <div className="wrap">
            <Breadcrumbs items={[{ name: "HTML Sitemap", href: "/html-sitemap/" }]} />
            <h1 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold text-emcink">
              EVMileCost.com Sitemap
            </h1>
            <p className="mt-3 max-w-2xl text-base text-[var(--muted)]">
              Complete directory of all calculators, 13 topic hubs, 1,000 informational SEO guides, 200 exclusive Amazon EV gear pages, and policy pages. XML Sitemap:{" "}
              <a href="/sitemap.xml" className="font-bold text-emccyandeep underline">
                /sitemap.xml
              </a>
            </p>
          </div>
        </section>

        <section className="wrap py-12 space-y-12">
          <div className="grid gap-6 md:grid-cols-2">
            <div className="rounded-2xl border border-[var(--line)] bg-white p-6">
              <h2 className="font-display text-xl font-extrabold text-emcink">
                Interactive Calculators
              </h2>
              <ul className="mt-4 space-y-2 text-sm font-semibold text-emccyandeep">
                <li>
                  <Link href="/ev-cost-per-mile-calculator/" className="hover:underline">
                    EV &amp; PHEV Cost-Per-Mile Calculator
                  </Link>
                </li>
                <li>
                  <Link href="/home-vs-public-charging-calculator/" className="hover:underline">
                    Home vs. Public Charging Calculator
                  </Link>
                </li>
                <li>
                  <Link href="/ev-charging-membership-calculator/" className="hover:underline">
                    EV Charging Membership Break-Even Calculator
                  </Link>
                </li>
              </ul>
            </div>

            <div className="rounded-2xl border border-[var(--line)] bg-white p-6">
              <h2 className="font-display text-xl font-extrabold text-emcink">
                Company, Policies &amp; Disclosures
              </h2>
              <ul className="mt-4 grid grid-cols-2 gap-2 text-sm font-semibold text-emccyandeep">
                <li><Link href="/about/" className="hover:underline">About Us</Link></li>
                <li><Link href="/contact/" className="hover:underline">Contact</Link></li>
                <li><Link href="/editorial-policy/" className="hover:underline">Editorial Policy</Link></li>
                <li><Link href="/affiliate-disclosure/" className="hover:underline">Affiliate Disclosure</Link></li>
                <li><Link href="/privacy-policy/" className="hover:underline">Privacy Policy</Link></li>
                <li><Link href="/cookie-policy/" className="hover:underline">Cookie Policy</Link></li>
                <li><Link href="/terms-of-use/" className="hover:underline">Terms of Use</Link></li>
              </ul>
            </div>
          </div>

          <AmazonAffiliateBox
            variant="compact"
            sectionTitle="Top Amazon EV Charging Gear Pick"
            products={products}
            source="html-sitemap"
          />

          <div className="space-y-10">
            {cats.map((c) => {
              const items = getArticlesIn(c.slug);
              return (
                <div key={c.slug} className="rounded-2xl border border-[var(--line)] bg-white p-6">
                  <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[var(--line)] pb-3">
                    <h2 className="font-display text-xl font-extrabold text-emcink">
                      <Link href={`/${c.slug}/`} className="hover:text-emccyan">
                        {c.name}
                      </Link>
                    </h2>
                    <span className="rounded-full bg-slate-100 px-3 py-0.5 text-xs font-bold text-slate-600">
                      {items.length} guides published
                    </span>
                  </div>
                  <ul className="mt-4 grid gap-x-6 gap-y-1.5 sm:grid-cols-2 lg:grid-cols-3 text-xs">
                    {items.map((a) => (
                      <li key={a.slug}>
                        <Link
                          href={safeHref(a.path)}
                          className="text-slate-700 hover:text-emccyan hover:underline"
                        >
                          {a.title}
                        </Link>
                      </li>
                    ))}
                  </ul>
                </div>
              );
            })}
          </div>
        </section>
      </main>
      <Footer />
    </>
  );
}
