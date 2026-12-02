import Link from "next/link";
import {
  AFFILIATE_DISCLOSURE,
  LEGAL_EMAIL,
  LEGAL_LOCATION,
  LEGAL_OWNER,
  getCategories,
} from "@/lib/content";

export default function Footer() {
  const cats = getCategories();
  return (
    <footer className="bg-[#06131a] text-white/80 pt-16 pb-12 border-t border-white/10">
      <div className="wrap grid gap-10 md:grid-cols-2 lg:grid-cols-4">
        <div>
          <Link href="/" className="inline-flex items-center gap-2 font-display text-xl font-extrabold text-white">
            <span className="grid h-8 w-8 place-items-center rounded-lg bg-gradient-to-br from-[#10b981] to-[#0284c7] text-sm">
              ⚡
            </span>
            <span>
              EV<span className="text-[#34d399]">MileCost</span>.com
            </span>
          </Link>
          <p className="mt-3 text-sm leading-relaxed text-white/65">
            Independent US electric vehicle and plug-in hybrid charging cost guide for apartment renters and public-network drivers.
          </p>
          <div className="mt-4 rounded-xl border border-white/10 bg-white/5 p-3.5 text-xs text-white/75 space-y-1">
            <p className="font-bold text-white">{LEGAL_OWNER}</p>
            <p>Domiciled in {LEGAL_LOCATION}</p>
            <p>
              Email:{" "}
              <a href={`mailto:${LEGAL_EMAIL}`} className="text-[#34d399] underline">
                {LEGAL_EMAIL}
              </a>
            </p>
          </div>
        </div>

        <div>
          <p className="font-display text-sm font-bold uppercase tracking-wider text-white">
            Interactive Tools
          </p>
          <ul className="mt-3 space-y-2 text-sm">
            <li>
              <Link href="/ev-cost-per-mile-calculator/" className="hover:text-[#34d399]">
                EV & PHEV Cost-Per-Mile Calculator
              </Link>
            </li>
            <li>
              <Link href="/home-vs-public-charging-calculator/" className="hover:text-[#34d399]">
                Home vs. Public Charging Calculator
              </Link>
            </li>
            <li>
              <Link href="/ev-charging-membership-calculator/" className="hover:text-[#34d399]">
                Membership Break-Even Calculator
              </Link>
            </li>
            <li>
              <Link href="/html-sitemap/" className="hover:text-[#34d399]">
                HTML Sitemap (1,225+ Pages)
              </Link>
            </li>
          </ul>
        </div>

        <div>
          <p className="font-display text-sm font-bold uppercase tracking-wider text-white">
            Guides & Amazon Gear
          </p>
          <ul className="mt-3 space-y-1.5 text-xs">
            {cats.map((c) => (
              <li key={c.slug}>
                <Link href={`/${c.slug}/`} className="hover:text-[#34d399]">
                  {c.name} ({c.count})
                </Link>
              </li>
            ))}
          </ul>
        </div>

        <div>
          <p className="font-display text-sm font-bold uppercase tracking-wider text-white">
            Policies & Transparency
          </p>
          <ul className="mt-3 space-y-2 text-sm">
            <li><Link href="/about/" className="hover:text-[#34d399]">About Us</Link></li>
            <li><Link href="/contact/" className="hover:text-[#34d399]">Contact</Link></li>
            <li><Link href="/editorial-policy/" className="hover:text-[#34d399]">Editorial Policy</Link></li>
            <li><Link href="/affiliate-disclosure/" className="hover:text-[#34d399]">Affiliate Disclosure</Link></li>
            <li><Link href="/privacy-policy/" className="hover:text-[#34d399]">Privacy Policy</Link></li>
            <li><Link href="/cookie-policy/" className="hover:text-[#34d399]">Cookie Policy</Link></li>
            <li><Link href="/terms-of-use/" className="hover:text-[#34d399]">Terms of Use</Link></li>
          </ul>
        </div>
      </div>

      <div className="wrap mt-10 border-t border-white/10 pt-6 text-xs text-white/55 space-y-2">
        <p>{AFFILIATE_DISCLOSURE}</p>
        <p>
          © {new Date().getFullYear()} EVMileCost.com — Operated by {LEGAL_OWNER} ({LEGAL_LOCATION}) · {LEGAL_EMAIL}. All charging cost estimates are informational benchmarks.
        </p>
      </div>
    </footer>
  );
}
