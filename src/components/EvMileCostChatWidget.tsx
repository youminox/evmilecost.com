"use client";

import Link from "next/link";
import { useEffect, useRef, useState, type FormEvent } from "react";
import { CHAT_ENDPOINT } from "@/lib/client-constants";
import { detectUserAmazonRegion } from "@/lib/amazon";

interface RecommendedArticle {
  slug: string;
  title: string;
  category: string;
  category_name?: string;
  url: string;
}

interface RecommendedProduct {
  id: string;
  badge: string;
  title: string;
  subtitle: string;
  urlUS: string;
  urlES?: string;
}

interface ChatMsg {
  id: string;
  role: "user" | "assistant";
  text: string;
  options?: string[];
  articles?: RecommendedArticle[];
  products?: RecommendedProduct[];
}

const DEFAULT_WELCOME =
  "Hi! 👋 I am the EVMileCost.com AI Charging & Cost Advisor (fast mini model). Share your EV or PHEV model, monthly miles, and city or $/kWh rate—I will calculate your cost per mile, compare home vs. apartment public charging, find your membership break-even, and suggest compatible Amazon chargers or adapters.";

const INITIAL_CHIPS = [
  "Tesla Model Y monthly cost at $0.42/kWh",
  "Is Electrify America Pass+ worth 3 charges/mo?",
  "RAV4 Prime electric vs gas break-even $/kWh",
  "Best portable charger for apartment 120V/240V",
];

export default function EvMileCostChatWidget() {
  const [open, setOpen] = useState(false);
  const [enabled, setEnabled] = useState(true);
  const [messages, setMessages] = useState<ChatMsg[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [visitorId, setVisitorId] = useState<string>("web");
  const [region, setRegion] = useState<"US" | "ES">("US");
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    setRegion(detectUserAmazonRegion());
    let vid = window.localStorage.getItem("emc_visitor_id");
    if (!vid) {
      vid = `v_${Math.random().toString(36).slice(2, 10)}${Date.now().toString(36)}`;
      window.localStorage.setItem("emc_visitor_id", vid);
    }
    setVisitorId(vid);
    const savedSid = window.localStorage.getItem("emc_chat_session_id");
    if (savedSid) setSessionId(savedSid);

    fetch(CHAT_ENDPOINT)
      .then((r) => r.json())
      .then((cfg) => {
        if (cfg.is_enabled === false) setEnabled(false);
        setMessages([
          {
            id: "welcome",
            role: "assistant",
            text: cfg.welcome_message || DEFAULT_WELCOME,
            options: INITIAL_CHIPS,
          },
        ]);
      })
      .catch(() => {
        setMessages([
          {
            id: "welcome",
            role: "assistant",
            text: DEFAULT_WELCOME,
            options: INITIAL_CHIPS,
          },
        ]);
      });

    const onOpen = (ev: Event) => {
      setOpen(true);
      const custom = ev as CustomEvent<{ prompt?: string }>;
      if (custom.detail?.prompt) {
        setInput(custom.detail.prompt);
      }
    };
    window.addEventListener("emc:open-chat", onOpen);
    return () => window.removeEventListener("emc:open-chat", onOpen);
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading, open]);

  const track = (
    type: "amazon" | "article",
    targetId: string,
    title: string,
    url: string
  ) => {
    fetch(CHAT_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        action: "track_click",
        session_id: sessionId,
        visitor_id: visitorId,
        article_slug: targetId,
        article_title: title,
        category: type,
        target_url: url,
        page_url: window.location.href,
      }),
      keepalive: true,
    }).catch(() => {});
  };

  const sendText = async (text: string) => {
    const clean = text.trim();
    if (!clean || loading) return;
    setInput("");
    const userMsg: ChatMsg = {
      id: `u_${Date.now()}`,
      role: "user",
      text: clean,
    };
    setMessages((prev) => [...prev, userMsg]);
    setLoading(true);

    try {
      const res = await fetch(CHAT_ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          action: "chat",
          session_id: sessionId,
          visitor_id: visitorId,
          page_url: window.location.href,
          message: clean,
        }),
      });
      const data = await res.json();
      if (data.session_id && data.session_id !== sessionId) {
        setSessionId(data.session_id);
        window.localStorage.setItem("emc_chat_session_id", data.session_id);
      }
      setMessages((prev) => [
        ...prev,
        {
          id: `a_${Date.now()}`,
          role: "assistant",
          text:
            data.reply ||
            data.error ||
            "Please share your EV/PHEV model, monthly miles, and $/kWh rate so I can calculate your exact charging cost.",
          options: Array.isArray(data.suggested_options)
            ? data.suggested_options
            : undefined,
          articles: Array.isArray(data.recommended_articles)
            ? data.recommended_articles
            : undefined,
          products: Array.isArray(data.recommended_products)
            ? data.recommended_products
            : undefined,
        },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          id: `err_${Date.now()}`,
          role: "assistant",
          text: "Connection error. Please try again or use our interactive EV Cost-Per-Mile Calculator.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    sendText(input);
  };

  if (!enabled) return null;

  return (
    <>
      {!open && (
        <button
          type="button"
          onClick={() => setOpen(true)}
          aria-label="Open EV Cost AI Chat"
          className="fixed bottom-20 right-4 md:bottom-6 md:right-6 z-40 flex items-center gap-2.5 rounded-full bg-gradient-to-r from-[#06131a] to-[#0a2a38] px-4 py-3 text-white shadow-2xl border border-[#10b981]/50 hover:scale-105 transition"
        >
          <span className="flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-br from-[#34d399] to-[#0284c7] text-sm">
            ⚡
          </span>
          <span className="text-left leading-tight">
            <span className="block text-[10px] font-bold uppercase tracking-wider text-[#a3e635]">
              AI Cost Advisor
            </span>
            <span className="block text-xs font-extrabold">
              EV & Charger Help
            </span>
          </span>
        </button>
      )}

      {open && (
        <div className="fixed bottom-4 right-4 z-50 flex h-[540px] max-h-[82vh] w-[calc(100vw-2rem)] max-w-[400px] flex-col overflow-hidden rounded-3xl border border-[var(--line)] bg-white shadow-2xl">
          <div className="flex items-center justify-between bg-gradient-to-r from-[#06131a] to-[#0a2838] px-4 py-3.5 text-white">
            <div className="flex items-center gap-2.5">
              <span className="grid h-8 w-8 place-items-center rounded-xl bg-gradient-to-br from-[#34d399] to-[#0284c7] text-sm">
                ⚡
              </span>
              <div>
                <p className="font-display text-sm font-extrabold">
                  EVMileCost AI Advisor
                </p>
                <p className="text-[10px] text-[#a3e635]">
                  Online · Cost/Mile, Apartments & Chargers
                </p>
              </div>
            </div>
            <button
              type="button"
              onClick={() => setOpen(false)}
              aria-label="Close chat"
              className="rounded-lg bg-white/10 px-2.5 py-1 text-xs font-bold hover:bg-white/20"
            >
              ✕
            </button>
          </div>

          <div className="flex-1 overflow-y-auto bg-slate-50 p-4 space-y-3">
            {messages.map((m) => (
              <div
                key={m.id}
                className={`flex flex-col ${
                  m.role === "user" ? "items-end" : "items-start"
                }`}
              >
                <div
                  className={`max-w-[88%] rounded-2xl px-3.5 py-2.5 text-xs sm:text-[13px] leading-relaxed ${
                    m.role === "user"
                      ? "bg-[#0284c7] text-white"
                      : "bg-white text-emcink border border-[var(--line)] shadow-sm"
                  }`}
                >
                  {m.text}
                </div>

                {m.products && m.products.length > 0 && (
                  <div className="mt-2 w-[92%] space-y-2">
                    {m.products.map((p) => {
                      const url = region === "ES" && p.urlES ? p.urlES : p.urlUS;
                      return (
                        <a
                          key={p.id}
                          href={url}
                          target="_blank"
                          rel="sponsored nofollow noopener noreferrer"
                          onClick={() => track("amazon", p.id, p.title, url)}
                          className="block rounded-xl border border-amber-300 bg-amber-50/80 p-3 text-xs hover:bg-amber-100/80 transition"
                        >
                          <p className="text-[10px] font-extrabold uppercase text-amber-800">
                            {p.badge} · Amazon {region === "ES" ? "ES" : "US"}
                          </p>
                          <p className="mt-0.5 font-bold text-emcink">
                            {p.title}
                          </p>
                          <p className="mt-1 font-extrabold text-amber-700">
                            Check Price on Amazon →
                          </p>
                        </a>
                      );
                    })}
                  </div>
                )}

                {m.articles && m.articles.length > 0 && (
                  <div className="mt-2 w-[92%] space-y-1.5">
                    {m.articles.map((a) => (
                      <Link
                        key={a.slug}
                        href={`/${a.category}/${a.slug}/`}
                        onClick={() => track("article", a.slug, a.title, a.url)}
                        className="block rounded-xl border border-[var(--line)] bg-white p-2.5 text-xs hover:border-emccyan transition"
                      >
                        <p className="text-[10px] font-bold uppercase text-emccyandeep">
                          {a.category_name || a.category}
                        </p>
                        <p className="font-bold text-emcink">{a.title} →</p>
                      </Link>
                    ))}
                  </div>
                )}

                {m.options && m.options.length > 0 && (
                  <div className="mt-2 flex flex-wrap gap-1.5">
                    {m.options.map((opt) => (
                      <button
                        key={opt}
                        type="button"
                        onClick={() => sendText(opt)}
                        className="rounded-full border border-[#0284c7]/30 bg-white px-3 py-1 text-[11px] font-semibold text-emccyandeep hover:bg-emcsky transition"
                      >
                        {opt}
                      </button>
                    ))}
                  </div>
                )}
              </div>
            ))}

            {loading && (
              <div className="inline-block rounded-2xl border border-[var(--line)] bg-white px-3.5 py-2 text-xs text-slate-500">
                Calculating EV charging numbers...
              </div>
            )}
            <div ref={bottomRef} />
          </div>

          <form
            onSubmit={handleSubmit}
            className="flex items-center gap-2 border-t border-[var(--line)] bg-white p-3"
          >
            <input
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask about cost/mile, city rates, or chargers..."
              className="flex-1 rounded-full border border-[var(--line)] bg-slate-50 px-4 py-2 text-xs text-emcink outline-none focus:border-emccyan"
            />
            <button
              type="submit"
              disabled={loading || !input.trim()}
              className="rounded-full bg-[#06131a] px-4 py-2 text-xs font-extrabold text-[#a3e635] disabled:opacity-40"
            >
              Send
            </button>
          </form>
        </div>
      )}
    </>
  );
}
