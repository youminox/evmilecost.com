import type { Metadata } from "next";
import { notFound } from "next/navigation";
import ArticleLayout from "@/components/ArticleLayout";
import {
  SITE_URL,
  absolute,
  getAllContent,
  getByKey,
} from "@/lib/content";

export function generateStaticParams() {
  return getAllContent()
    .filter((a) => !a.isPillar)
    .map((a) => ({ category: a.pillar, slug: a.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ category: string; slug: string }>;
}): Promise<Metadata> {
  const { category, slug } = await params;
  const a = getByKey(category, slug);
  if (!a) return {};
  const url = `${SITE_URL}${a.path}`;
  return {
    title: a.seoTitle || a.title,
    description: a.metaDescription || a.excerpt,
    alternates: { canonical: url },
    openGraph: {
      type: "article",
      url,
      title: a.seoTitle || a.title,
      description: a.metaDescription || a.excerpt,
      publishedTime: a.datePublished,
      modifiedTime: a.dateModified,
      images: [
        {
          url: absolute(a.imageUrl),
          width: 1200,
          height: 800,
          alt: a.image?.alt || a.title,
        },
      ],
    },
  };
}

export default async function ArticlePage({
  params,
}: {
  params: Promise<{ category: string; slug: string }>;
}) {
  const { category, slug } = await params;
  const a = getByKey(category, slug);
  if (!a || a.isPillar) notFound();
  return <ArticleLayout a={a} />;
}
