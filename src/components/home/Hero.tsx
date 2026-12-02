"use client";

import Link from "next/link";
import { useEffect, useRef } from "react";
import OpenChatButton from "../OpenChatButton";

function Particles() {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const c = ref.current;
    if (!c || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const ctx = c.getContext("2d");
    if (!ctx) return;
    let raf = 0;
    let running = false;
    let w = 0,
      h = 0;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const resize = () => {
      w = c.clientWidth;
      h = c.clientHeight;
      c.width = w * dpr;
      c.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };
    resize();
    const COLORS = ["52,211,153", "163,230,53", "56,189,248", "2,132,199", "251,191,36"];
    const N = w < 700 ? 40 : 100;
    const ps = Array.from({ length: N }, () => ({
      x: Math.random() * w,
      y: Math.random() * h,
      r: Math.random() * 2.3 + 0.6,
      vx: (Math.random() - 0.5) * 0.25,
      vy: -Math.random() * 0.35 - 0.05,
      c: COLORS[(Math.random() * COLORS.length) | 0],
      a: Math.random() * 0.55 + 0.25,
    }));
    let mx = -999,
      my = -999;
    const onMove = (e: PointerEvent) => {
      const r = c.getBoundingClientRect();
      mx = e.clientX - r.left;
      my = e.clientY - r.top;
    };
    const tick = () => {
      ctx.clearRect(0, 0, w, h);
      for (const p of ps) {
        const dx = p.x - mx,
          dy = p.y - my,
          d2 = dx * dx + dy * dy;
        if (d2 < 16000) {
          const f = (16000 - d2) / 16000;
          p.vx += (dx / 4000) * f;
          p.vy += (dy / 4000) * f;
        }
        p.vx *= 0.975;
        p.vy = p.vy * 0.975 - 0.006;
        p.x += p.vx;
        p.y += p.vy;
        if (p.y < -10) {
          p.y = h + 10;
          p.x = Math.random() * w;
        }
        if (p.x < -10) p.x = w + 10;
        if (p.x > w + 10) p.x = -10;
        ctx.beginPath();
        ctx.fillStyle = `rgba(${p.c},${p.a})`;
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fill();
      }
      raf = requestAnimationFrame(tick);
    };
    const play = () => {
      if (running) return;
      running = true;
      raf = requestAnimationFrame(tick);
    };
    const pause = () => {
      running = false;
      cancelAnimationFrame(raf);
    };
    const io = new IntersectionObserver(([e]) => (e.isIntersecting ? play() : pause()));
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    const ric = (window as any).requestIdleCallback || ((f: () => void) => setTimeout(f, 300));
    ric(() => io.observe(c));
    window.addEventListener("resize", resize);
    window.addEventListener("pointermove", onMove, { passive: true });
    return () => {
      pause();
      io.disconnect();
      window.removeEventListener("resize", resize);
      window.removeEventListener("pointermove", onMove);
    };
  }, []);
  return <canvas ref={ref} className="pointer-events-none absolute inset-0 -z-[1] h-full w-full" aria-hidden />;
}

export default function Hero() {
  const card = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const el = card.current;
    if (!el || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    let tx = 0,
      ty = 0,
      cx = 0,
      cy = 0,
      raf = 0;
    const loop = () => {
      cx += (tx - cx) * 0.08;
      cy += (ty - cy) * 0.08;
      el.style.transform = `rotateY(${cx}deg) rotateX(${cy}deg)`;
      if (Math.abs(tx - cx) > 0.01 || Math.abs(ty - cy) > 0.01) raf = requestAnimationFrame(loop);
      else raf = 0;
    };
    const kick = () => {
      if (!raf) raf = requestAnimationFrame(loop);
    };
    const onMove = (e: PointerEvent) => {
      if (e.pointerType !== "mouse") return;
      tx = (e.clientX / window.innerWidth - 0.5) * 20;
      ty = -(e.clientY / window.innerHeight - 0.5) * 14;
      kick();
    };
    window.addEventListener("pointermove", onMove, { passive: true });
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("pointermove", onMove);
    };
  }, []);

  const words = ["EV", "Cost", "Per", "Mile"];
  return (
    <section className="hero min-h-[96svh] pt-[68px]">
      <div className="hero-aurora" />
      <div className="hero-grid" />
      <Particles />
      <div className="wrap grid min-h-[calc(96svh-68px)] items-center gap-10 py-14 lg:grid-cols-[1.12fr_1fr] lg:py-10">
        <div className="relative z-10">
          <span className="chip text-white/90">
            <span className="h-2 w-2 animate-pulse rounded-full bg-[#a3e635]" />
            US EV & PHEV Charging Guide · Apartment & Public Network Math
          </span>

          <h1 className="hero-title mt-6">
            <span className="block">
              {words.map((w, i) => (
                <span key={w}>
                  <span
                    className="hw"
                    style={{ animationDelay: `${0.06 + i * 0.1}s, ${-i * 1.1}s` }}
                  >
                    {w}
                  </span>
                  {i < words.length - 1 ? " " : ""}
                </span>
              ))}
            </span>
            <span className="mt-1 block text-white">Without Guesswork.</span>
          </h1>

          <p className="mt-5 max-w-xl text-base sm:text-lg text-white/80 leading-relaxed">
            Built for US electric vehicle and plug-in hybrid drivers—especially apartment renters relying on public charging. Calculate real{" "}
            <strong className="text-white">$/mile</strong>, compare{" "}
            <strong className="text-white">home vs. public stations</strong>, and find exact{" "}
            <strong className="text-[#a3e635]">membership break-even sessions</strong>.
          </p>

          <div className="mt-8 flex flex-wrap items-center gap-3.5">
            <a
              href="#calculator"
              data-magnetic
              className="btn btn-lime shine text-sm sm:text-base"
            >
              Launch 3-in-1 EV Calculator →
            </a>
            <OpenChatButton className="btn btn-glass text-sm sm:text-base" />
          </div>

          <div className="mt-8 flex flex-wrap gap-6 text-xs sm:text-sm text-white/75">
            <div>
              <strong className="block font-display text-xl text-white">85</strong>
              <span>US EV & PHEV Models</span>
            </div>
            <div>
              <strong className="block font-display text-xl text-white">150</strong>
              <span>US City Utility Rates</span>
            </div>
            <div>
              <strong className="block font-display text-xl text-white">1,200+</strong>
              <span>SEO & Gear Guides</span>
            </div>
          </div>
        </div>

        <div className="tilt-stage relative mx-auto w-full max-w-[480px]">
          <div ref={card} className="tilt-card relative rounded-[30px] border border-white/15 bg-[#061822]/90 p-6 sm:p-7 shadow-2xl">
            <div className="tilt-glow" />
            <div className="halo-ring" />

            <div className="price-badge -right-4 -top-6 z-20 hidden sm:grid">
              <svg viewBox="0 0 120 120" className="h-full w-full">
                <defs>
                  <path
                    id="badgeArc"
                    d="M 60,60 m -44,0 a 44,44 0 1,1 88,0 a 44,44 0 1,1 -88,0"
                  />
                </defs>
                <text fill="#052e16" fontSize="9.5" fontWeight="800" letterSpacing="2.3">
                  <textPath href="#badgeArc">
                    EV & PHEV COST • HOME VS PUBLIC • BREAK-EVEN •
                  </textPath>
                </text>
              </svg>
              <div className="leading-tight">
                <span className="block font-display text-xl font-extrabold">4.1¢</span>
                <span className="block text-[9px] font-extrabold uppercase tracking-wider">
                  Home / Mi
                </span>
              </div>
            </div>

            <div className="relative z-10">
              <p className="text-[11px] font-bold uppercase tracking-[0.15em] text-[#a3e635]">
                Live Benchmark · 3.4 mi/kWh SUV · 1,000 mi/mo
              </p>
              <h2 className="mt-1.5 font-display text-2xl font-extrabold text-white">
                Apartment vs. Home Spend
              </h2>

              <div className="mt-5 space-y-3">
                {[
                  {
                    label: "Home Overnight TOU ($0.12/kWh)",
                    val: "$0.040/mi",
                    mo: "$40/mo",
                    pct: "22%",
                    bar: "bg-[#34d399]",
                  },
                  {
                    label: "Apartment Shared L2 ($0.29/kWh)",
                    val: "$0.096/mi",
                    mo: "$96/mo",
                    pct: "54%",
                    bar: "bg-[#38bdf8]",
                  },
                  {
                    label: "Public DCFC w/ Pass+ ($0.42/kWh)",
                    val: "$0.131/mi",
                    mo: "$131/mo",
                    pct: "74%",
                    bar: "bg-[#fbbf24]",
                  },
                  {
                    label: "Public DCFC Peak Guest ($0.56/kWh)",
                    val: "$0.175/mi",
                    mo: "$175/mo",
                    pct: "96%",
                    bar: "bg-rose-400",
                  },
                ].map((item) => (
                  <div key={item.label} className="rounded-xl bg-white/5 p-3 border border-white/10">
                    <div className="flex items-center justify-between text-xs">
                      <span className="text-white/85 font-medium">{item.label}</span>
                      <span className="font-display font-extrabold text-white">
                        {item.val} <span className="text-white/60 font-normal">({item.mo})</span>
                      </span>
                    </div>
                    <div className="mt-2 h-1.5 w-full rounded-full bg-white/10 overflow-hidden">
                      <div className={`h-full rounded-full ${item.bar}`} style={{ width: item.pct }} />
                    </div>
                  </div>
                ))}
              </div>

              <div className="mt-5 flex items-center justify-between border-t border-white/10 pt-4 text-xs text-white/75">
                <span>Gasoline @ $3.45/gal (28 MPG): <strong className="text-white">$0.123/mi</strong></span>
                <Link href="/ev-charging-membership-calculator/" className="font-bold text-[#a3e635] hover:underline">
                  Break-Even →
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
