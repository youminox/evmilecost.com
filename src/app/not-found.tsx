import Link from "next/link";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import AmazonAffiliateBox from "@/components/AmazonAffiliateBox";
import { getContextualAmazonProducts } from "@/lib/amazon";

export default function NotFound() {
  const products = getContextualAmazonProducts({ count: 3 });

  return (
    <>
      <Header />
      <main className="pt-[68px]">
        <section className="wrap py-20 text-center">
          <p className="eyebrow justify-center">404 · Page Not Found</p>
          <h1 className="mt-3 font-display text-4xl sm:text-5xl font-extrabold text-emcink">
            Let&apos;s Reroute Your EV Charging Guide
          </h1>
          <p className="mx-auto mt-4 max-w-xl text-base text-[var(--muted)]">
            That URL is unavailable or moved. Use our interactive calculators or browse our 1,200+ EV &amp; PHEV charging guides below.
          </p>
          <div className="mt-8 flex flex-wrap justify-center gap-3">
            <Link href="/" className="btn btn-primary">
              Back to Home
            </Link>
            <Link href="/ev-cost-per-mile-calculator/" className="btn btn-lime">
              EV Cost-Per-Mile Calculator
            </Link>
            <Link href="/html-sitemap/" className="btn btn-ghost">
              Browse Full Sitemap
            </Link>
          </div>
          <div className="mt-14 text-left">
            <AmazonAffiliateBox
              variant="showcase"
              sectionTitle="Essential EV Portable Chargers & Adapters on Amazon"
              products={products}
              source="404-page"
            />
          </div>
        </section>
      </main>
      <Footer />
    </>
  );
}
