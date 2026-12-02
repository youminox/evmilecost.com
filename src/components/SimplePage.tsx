import Header from "./Header";
import Footer from "./Footer";
import Breadcrumbs from "./Breadcrumbs";
import AmazonAffiliateBox from "./AmazonAffiliateBox";
import ClientEffects from "./ClientEffects";
import { getContextualAmazonProducts } from "@/lib/amazon";

export default function SimplePage({
  title,
  subtitle,
  path,
  children,
}: {
  title: string;
  subtitle?: string;
  path: string;
  children: React.ReactNode;
}) {
  const products = getContextualAmazonProducts({ slug: path, count: 3 });

  return (
    <>
      <Header />
      <main className="pt-[68px]">
        <section className="bg-gradient-to-b from-emcsky via-white to-white py-12 border-b border-[var(--line)]">
          <div className="wrap">
            <Breadcrumbs items={[{ name: title, href: path }]} />
            <h1 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold text-emcink">
              {title}
            </h1>
            {subtitle && (
              <p className="mt-3 max-w-2xl text-base sm:text-lg text-[var(--muted)]">
                {subtitle}
              </p>
            )}
          </div>
        </section>

        <section className="wrap py-12">
          <div className="prose-fx max-w-3xl">{children}</div>
          <AmazonAffiliateBox
            variant="showcase"
            sectionTitle="Essential Portable Chargers & Adapters for US EV Drivers"
            sectionSubtitle="Recommended gear for apartment public charging and 120V/240V home outlets on Amazon."
            products={products}
            source={`legal-${path}`}
          />
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
