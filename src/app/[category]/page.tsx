import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import ArticleLayout from "@/components/ArticleLayout";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import ArticleCard from "@/components/ArticleCard";
import AmazonAffiliateBox from "@/components/AmazonAffiliateBox";
import Breadcrumbs from "@/components/Breadcrumbs";
import ClientEffects from "@/components/ClientEffects";
import { getContextualAmazonProducts } from "@/lib/amazon";
import {
  OG_DEFAULT,
  SITE_URL,
  absolute,
  getArticlesIn,
  getByPath,
  getCategories,
  getCategory,
} from "@/lib/content";

export function generateStaticParams() {
  return getCategories().map((c) => ({ category: c.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ category: string }>;
}): Promise<Metadata> {
  const { category } = await params;
  const cat = getCategory(category);
  if (!cat) return {};
  const pillar = getByPath(`/${category}/`);
  const title = pillar?.seoTitle || `${cat.name} | EVMileCost.com`;
  const description = pillar?.metaDescription || cat.description;
  const img = pillar?.imageUrl || OG_DEFAULT();
  return {
    title,
    description,
    alternates: { canonical: `${SITE_URL}/${category}/` },
    openGraph: {
      type: "website",
      url: `${SITE_URL}/${category}/`,
      title,
      description,
      images: [{ url: absolute(img), width: 1200, height: 800, alt: title }],
    },
  };
}

export default async function CategoryPage({
  params,
}: {
  params: Promise<{ category: string }>;
}) {
  const { category } = await params;
  const cat = getCategory(category);
  if (!cat) notFound();

  const pillar = getByPath(`/${category}/`);
  if (pillar) {
    return <ArticleLayout a={pillar} />;
  }

  const articles = getArticlesIn(category);
  const products = getContextualAmazonProducts({ pillar: category, count: 3 });

  return (
    <>
      <Header />
      <main className="pt-[68px]">
        <section className="bg-gradient-to-b from-emcsky via-white to-white py-12 border-b border-[var(--line)]">
          <div className="wrap">
            <Breadcrumbs items={[{ name: cat.name, href: `/${cat.slug}/` }]} />
            <h1 className="mt-4 font-display text-3xl sm:text-5xl font-extrabold text-emcink">
              {cat.name}
            </h1>
            <p className="mt-3 max-w-2xl text-base text-[var(--muted)]">
              {cat.description}
            </p>
            <div className="mt-6">
              <Link href="/ev-cost-per-mile-calculator/" className="btn btn-primary text-xs">
                Open 3-in-1 EV Calculator →
              </Link>
            </div>
          </div>
        </section>

        <section className="wrap py-12">
          <AmazonAffiliateBox
            variant="showcase"
            sectionTitle={`Recommended Hardware for ${cat.name}`}
            products={products}
            source={`cat-${cat.slug}`}
          />
          <div className="mt-10 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
            {articles.map((a) => (
              <ArticleCard key={a.slug} a={a} />
            ))}
          </div>
        </section>
      </main>
      <Footer />
      <ClientEffects />
    </>
  );
}
