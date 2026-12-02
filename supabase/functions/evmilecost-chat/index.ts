import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "jsr:@supabase/supabase-js@2";

const corsHeaders = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers":
    "authorization, x-client-info, apikey, content-type, x-sync-key",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
};

const OPENAI_API_KEY = Deno.env.get("OPENAI_API_KEY") || "";
const SUPABASE_URL = Deno.env.get("SUPABASE_URL") || "";
const SUPABASE_SERVICE_ROLE_KEY =
  Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || "";

const supabase = createClient(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY);

const SITE = "https://evmilecost.com";
const ALLOWED_MODELS = ["gpt-4o-mini", "gpt-4o"];
const AMAZON_TAG_US = "evmilecost-20";
const AMAZON_TAG_ES = "evmilecost-21";
const SYNC_KEY = "emc-sync-2026";

interface AmazonCard {
  id: string;
  badge: string;
  title: string;
  subtitle: string;
  urlUS: string;
  urlES: string;
}

const AMAZON_PICKS: Record<string, AmazonCard> = {
  "lectron-level-1-2-portable-j1772-40a": {
    id: "lectron-level-1-2-portable-j1772-40a",
    badge: "Dual-Voltage Portable EVSE",
    title: "Lectron Portable Level 1 & Level 2 EV Charger (110V/240V, 40A J1772)",
    subtitle: "Includes NEMA 5-15 & 14-50 adapters for apartment outlets and 240V dryer/garage receptacles.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Lectron Portable Level 1 Level 2 EV Charger 40A J1772")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Cargador portatil coche electrico Tipo 2")}&tag=${AMAZON_TAG_ES}`,
  },
  "lectron-level-1-2-portable-nacs": {
    id: "lectron-level-1-2-portable-nacs",
    badge: "NACS Dual-Voltage Charger",
    title: "Lectron Portable Level 1 & Level 2 NACS Charger (NEMA 5-15 + 14-50)",
    subtitle: "Direct native NACS plug for Tesla Model Y/3/Cybertruck and NACS-equipped EVs.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Lectron Portable Level 1 Level 2 Tesla NACS EV Charger")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Cargador portatil Tesla Tipo 2")}&tag=${AMAZON_TAG_ES}`,
  },
  "j-plus-booster-2-portable-evse": {
    id: "j-plus-booster-2-portable-evse",
    badge: "UL-Listed Apartment Portable",
    title: "J+ Booster 2 UL-Listed Portable Level 2 EV Charger (40A Adjustable)",
    subtitle: "Drive-over rugged aluminum housing with interchangeable NEMA adapters and adjustable amps.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("J Plus Booster 2 Portable EV Charger")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Juice Booster 2 cargador portatil coche electrico")}&tag=${AMAZON_TAG_ES}`,
  },
  "lectron-vortex-nacs-to-ccs1": {
    id: "lectron-vortex-nacs-to-ccs1",
    badge: "UL-2252 Supercharger Adapter",
    title: "Lectron Vortex Plug NACS to CCS1 Adapter (500A / 1000V DC Fast Charging)",
    subtitle: "Unlocks V3/V4 Tesla Superchargers for Ford, GM, Rivian, Hyundai, Kia, and Volvo CCS1 EVs.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Lectron Vortex Plug NACS to CCS1 Adapter")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Adaptador carga rapida coche electrico CCS2")}&tag=${AMAZON_TAG_ES}`,
  },
  "a2z-typhoon-pro-nacs-to-ccs1": {
    id: "a2z-typhoon-pro-nacs-to-ccs1",
    badge: "Dual-Lock DCFC Adapter",
    title: "A2Z Typhoon Pro NACS to CCS1 Adapter (UL 2252 Compliant)",
    subtitle: "Thermal-monitored DC fast charging adapter built for frequent apartment public charging.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("A2Z Typhoon Pro NACS to CCS1 Adapter")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Adaptador cargador coche electrico Tipo 2")}&tag=${AMAZON_TAG_ES}`,
  },
  "lectron-tesla-to-j1772-48a": {
    id: "lectron-tesla-to-j1772-48a",
    badge: "Apartment & Hotel L2 Unlock",
    title: "Lectron Tesla to J1772 Charging Adapter (48A / 250V AC)",
    subtitle: "Lets any J1772 EV or PHEV plug into Tesla Wall Connectors and apartment Destination Chargers.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Lectron Tesla to J1772 Charging Adapter 48A")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Adaptador cargador Tipo 2 coche electrico")}&tag=${AMAZON_TAG_ES}`,
  },
  "j1772-to-nacs-lock-combo": {
    id: "j1772-to-nacs-lock-combo",
    badge: "Public L2 + Anti-Theft Lock",
    title: "J1772 to NACS Adapter (80A) with Public Charger Security Lock Ring",
    subtitle: "Connects NACS vehicles to ChargePoint/Blink stations while preventing mid-session unplugging.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("J1772 to NACS Tesla Adapter 80A Lock")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Candado cable carga coche electrico Tipo 2")}&tag=${AMAZON_TAG_ES}`,
  },
  "ev-j1772-extension-cable-20ft": {
    id: "ev-j1772-extension-cable-20ft",
    badge: "Shared Garage Reach",
    title: "Lectron 20ft J1772 EV Extension Cable (40A Heavy-Duty)",
    subtitle: "Reaches shared apartment charger stalls when ICE cars block the adjacent bay.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Lectron 20ft J1772 EV Extension Cable 40A")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Cable alargador carga coche electrico Tipo 2 7m")}&tag=${AMAZON_TAG_ES}`,
  },
  "chargepoint-home-flex-nema-14-50": {
    id: "chargepoint-home-flex-nema-14-50",
    badge: "Smart Off-Peak Wi-Fi L2",
    title: "ChargePoint Home Flex Level 2 EV Charger (NEMA 14-50 Plug-In, 50A)",
    subtitle: "Schedules charging strictly during utility off-peak TOU hours and tracks exact kWh cost.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("ChargePoint Home Flex Level 2 EV Charger NEMA 14-50")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Wallbox cargador coche electrico WiFi 7.4kW")}&tag=${AMAZON_TAG_ES}`,
  },
  "noco-boost-gb40-jump-starter": {
    id: "noco-boost-gb40-jump-starter",
    badge: "EV 12V Emergency Backup",
    title: "NOCO Boost Plus GB40 1000A 12V Lithium Jump Starter",
    subtitle: "Essential trunk backup when a cold EV or PHEV 12V auxiliary battery prevents charging contactors from closing.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("NOCO Boost Plus GB40 1000A Jump Starter")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("NOCO Boost Plus GB40 arrancador bateria")}&tag=${AMAZON_TAG_ES}`,
  },
  "fanttik-x8-apex-tire-inflator": {
    id: "fanttik-x8-apex-tire-inflator",
    badge: "Protect mi/kWh Efficiency",
    title: "Fanttik X8 Apex Portable Digital Tire Inflator (150 PSI)",
    subtitle: "Keeps heavy EV tires at exact cold PSI to avoid 4%-8% highway range and efficiency losses.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("Fanttik X8 Apex Portable Tire Inflator")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("Fanttik X8 Apex inflador neumaticos portatil")}&tag=${AMAZON_TAG_ES}`,
  },
  "obdlink-cx-obd2-abrp-scanner": {
    id: "obdlink-cx-obd2-abrp-scanner",
    badge: "Live kWh & SoH Telemetry",
    title: "OBDLink CX Bluetooth 5.1 OBD2 Adapter (ABRP & Battery Health)",
    subtitle: "Streams real-time battery temperature, Wh/mi consumption, and State of Health into ABRP.",
    urlUS: `https://www.amazon.com/s?k=${encodeURIComponent("OBDLink CX Bluetooth OBD2 Adapter EV")}&tag=${AMAZON_TAG_US}`,
    urlES: `https://www.amazon.es/s?k=${encodeURIComponent("OBDLink CX Bluetooth OBD2")}&tag=${AMAZON_TAG_ES}`,
  },
};

function json(body: unknown, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...corsHeaders, "Content-Type": "application/json" },
  });
}

function estimateCostUsd(model: string, pt: number, ct: number): number {
  if (model === "gpt-4o") {
    return (pt * 2.5 + ct * 10) / 1_000_000;
  }
  return (pt * 0.15 + ct * 0.6) / 1_000_000;
}

const SYSTEM_PROMPT = `You are the EVMileCost.com AI Charging & Cost Advisor (100% American English, US EV & PHEV market).
Your job is to help US electric vehicle (BEV) and plug-in hybrid (PHEV) drivers—especially apartment renters relying on public charging—with accurate, practical math:
1. Cost Per Mile & Monthly Charging Spend:
   - Formula: Real kWh from wall = (Miles / (Vehicle mi/kWh / ClimateFactor)) / ChargingEfficiency.
   - ChargingEfficiency: Level 1 AC (120V) = 0.85 (15% loss), Level 2 AC (240V) = 0.89 (11% loss), DC Fast Charging = 0.94 (6% loss).
   - ClimateFactor: Mild (65-75F) = 1.00, Hot Summer (95F+ A/C) = 1.13, Freezing Winter (15-25F) = 1.28.
   - Typical US rates: Home Off-Peak TOU $0.11-$0.16/kWh (~$0.03-$0.05/mi), US Residential Avg $0.17/kWh (~$0.05/mi), Apartment Shared L2 $0.25-$0.38/kWh (~$0.08-$0.12/mi), Public DCFC Off-Peak $0.36-$0.44/kWh (~$0.11-$0.14/mi), Public DCFC Peak $0.50-$0.64/kWh (~$0.15-$0.20/mi).
   - PHEV Gas vs. Electric Break-Even: Break-even $/kWh = (GasPrice / HybridMPG) * RealMiPerKwh * ChargingEfficiency. Example: a 38 MPG RAV4 Prime at $3.45/gal costs $0.091/mi on gas; at 3.1 mi/kWh and 89% L2 efficiency, paying above ~$0.25/kWh at public chargers makes gasoline cheaper per mile!
2. Home vs. Public Charging for Apartment Drivers:
   - Compare shared apartment L2 garages, free/low-cost workplace L2, grocery/retail L2, and off-peak DC fast charging vs. peak DCFC + idle fees.
3. Charging Membership Break-Even Math:
   - Formula: Break-Even kWh = MonthlyFee / (StandardRate - MemberRate); Break-Even Sessions/Month = ceil(Break-Even kWh / SessionKwh).
   - Reference plans: Electrify America Pass+ ($7/mo, saves ~$0.14/kWh -> breaks even around 50 kWh = ~1-2 fast-charge sessions/mo), Tesla Non-Tesla Membership ($12.99/mo, saves ~$0.14/kWh -> breaks even around 93 kWh = ~2-3 sessions/mo), EVgo PlusMAX ($12.99/mo, saves ~$0.16/kWh + $0.99 session fee -> breaks even around 75-85 kWh = ~2 sessions/mo).
4. Recommend up to 2 relevant Amazon charging products (portable L1/L2 chargers, UL-2252 NACS-to-CCS1 adapters, Tesla-to-J1772 adapters, extension cables, 12V jump starters, tire inflators) matched to the user's vehicle connector (NEVER invent star ratings, review counts, or fixed Amazon prices).
5. Always reply concisely in clear US English (max ~190 words).

Return strictly valid JSON with keys:
{
  "reply": "string (clear calculation + practical tip in US English)",
  "suggested_options": ["2 to 3 short English follow-up chips"],
  "product_ids": ["0 to 2 IDs from the provided Amazon catalog list"],
  "article_slugs": ["0 to 3 slugs from the provided relevant articles list"]
}`;

Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: corsHeaders });

  try {
    if (req.method === "GET") {
      const { data: cfg } = await supabase
        .from("evmilecost_chat_config")
        .select("is_enabled, ai_model, welcome_message")
        .eq("id", "default")
        .maybeSingle();

      return json({
        is_enabled: cfg ? Boolean(cfg.is_enabled) : true,
        ai_model: cfg?.ai_model || "gpt-4o-mini",
        welcome_message:
          cfg?.welcome_message ||
          "Hi! 👋 I am the EVMileCost.com AI Charging & Cost Advisor. Share your EV or PHEV model, monthly miles, and city or $/kWh rate to calculate cost per mile, home vs. public charging, or membership break-even.",
      });
    }

    if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
    const body = await req.json().catch(() => ({}));
    const action = String(body.action || "chat");

    if (action === "sync_articles") {
      const key = req.headers.get("x-sync-key") || "";
      if (key !== SYNC_KEY) return json({ error: "Unauthorized" }, 401);
      const rows = Array.isArray(body.articles) ? body.articles : [];
      if (!rows.length) return json({ synced: 0 });
      const now = new Date().toISOString();
      const clean = rows.map((r: Record<string, unknown>) => ({
        slug: String(r.slug || ""),
        title: String(r.title || ""),
        category: String(r.category || ""),
        category_name: String(r.category_name || ""),
        excerpt: String(r.excerpt || ""),
        featured_image: String(r.featured_image || ""),
        read_time: String(r.read_time || "7 min"),
        search_text: String(r.search_text || ""),
        active: r.active !== false,
        updated_at: now,
      }));
      const { error } = await supabase
        .from("evmilecost_articles")
        .upsert(clean, { onConflict: "slug" });
      if (error) return json({ error: error.message }, 500);
      return json({ ok: true, synced: clean.length });
    }

    if (action === "track_click") {
      const sessionId = body.session_id || null;
      const visitorId = String(body.visitor_id || "");
      const articleSlug = String(body.article_slug || "");
      const articleTitle = String(body.article_title || "");
      const category = String(body.category || "amazon");
      const targetUrl = String(body.target_url || "");
      const pageUrl = String(body.page_url || "");

      await supabase.from("evmilecost_chat_clicks").insert({
        session_id: sessionId,
        visitor_id: visitorId,
        article_slug: articleSlug,
        article_title: articleTitle,
        category,
        target_url: targetUrl,
        page_url: pageUrl,
      });

      if (sessionId) {
        const { data: sess } = await supabase
          .from("evmilecost_chat_sessions")
          .select("clicks_count, clicked_urls")
          .eq("id", sessionId)
          .maybeSingle();
        if (sess) {
          const urls = Array.isArray(sess.clicked_urls) ? sess.clicked_urls : [];
          if (targetUrl && !urls.includes(targetUrl)) urls.push(targetUrl);
          await supabase
            .from("evmilecost_chat_sessions")
            .update({
              clicks_count: (sess.clicks_count || 0) + 1,
              clicked_urls: urls.slice(-20),
            })
            .eq("id", sessionId);
        }
      }
      return json({ ok: true });
    }

    const { data: cfg } = await supabase
      .from("evmilecost_chat_config")
      .select("*")
      .eq("id", "default")
      .maybeSingle();

    if (cfg && cfg.is_enabled === false) {
      return json({ error: "Chat is currently paused." }, 503);
    }

    const model = ALLOWED_MODELS.includes(String(cfg?.ai_model))
      ? String(cfg.ai_model)
      : "gpt-4o-mini";
    const temperature = Number(cfg?.temperature ?? 0.35);
    const maxMsgs = Number(cfg?.max_messages_per_session ?? 30);
    const customInstr = String(cfg?.custom_instructions || "").trim();

    const userMessage = String(body.message || "").trim().slice(0, 1500);
    if (!userMessage) return json({ error: "Empty message" }, 400);

    const visitorId = String(body.visitor_id || "anon").slice(0, 120);
    const pageUrl = String(body.page_url || SITE).slice(0, 300);
    const userAgent = (req.headers.get("user-agent") || "").slice(0, 280);
    let sessionId: string | null = body.session_id ? String(body.session_id) : null;

    if (!sessionId) {
      const { data: created } = await supabase
        .from("evmilecost_chat_sessions")
        .insert({
          visitor_id: visitorId,
          page_url: pageUrl,
          user_agent: userAgent,
          first_user_message: userMessage,
          last_user_message: userMessage,
          messages_count: 1,
          model_used: model,
        })
        .select("id")
        .single();
      sessionId = created?.id || null;
    }

    let history: Array<{ role: string; content: string }> = [];
    if (sessionId) {
      const { data: prev } = await supabase
        .from("evmilecost_chat_messages")
        .select("role, content")
        .eq("session_id", sessionId)
        .order("created_at", { ascending: true })
        .limit(12);
      if (prev) history = prev;
      if (history.length >= maxMsgs * 2) {
        return json({
          session_id: sessionId,
          reply: "You have reached the message limit for this session. Use our interactive EV Cost-Per-Mile & Membership Calculators or refresh to start a new thread.",
          suggested_options: ["Open Cost-Per-Mile Calculator", "Open Membership Break-Even Tool"],
          recommended_articles: [],
          recommended_products: [],
        });
      }
      await supabase.from("evmilecost_chat_messages").insert({
        session_id: sessionId,
        role: "user",
        content: userMessage,
        model,
      });
    }

    const terms = userMessage
      .toLowerCase()
      .replace(/[^a-z0-9\s]/g, " ")
      .split(/\s+/)
      .filter((w) => w.length > 2)
      .slice(0, 6);

    let matchedArticles: Array<{
      slug: string;
      title: string;
      category: string;
      category_name: string;
      url: string;
      excerpt: string;
    }> = [];

    if (terms.length > 0) {
      const { data: artRows } = await supabase
        .from("evmilecost_articles")
        .select("slug, title, category, category_name, excerpt, search_text")
        .eq("active", true)
        .limit(500);

      if (artRows && artRows.length > 0) {
        const scored = artRows.map((a) => {
          const hay = `${a.title} ${a.search_text || ""} ${a.category_name}`.toLowerCase();
          let sc = 0;
          for (const t of terms) if (hay.includes(t)) sc += 1;
          return { a, sc };
        });
        scored.sort((x, y) => y.sc - x.sc);
        matchedArticles = scored
          .filter((s) => s.sc > 0)
          .slice(0, 6)
          .map(({ a }) => ({
            slug: a.slug,
            title: a.title,
            category: a.category,
            category_name: a.category_name,
            url: `${SITE}/${a.category}/${a.slug}/`,
            excerpt: a.excerpt || "",
          }));
      }
    }

    const productContext = Object.values(AMAZON_PICKS)
      .map((p) => `- ${p.id}: ${p.title} (${p.subtitle})`)
      .join("\n");
    const articleContext = matchedArticles.length
      ? matchedArticles.map((a) => `- ${a.slug} (${a.category}): ${a.title}`).join("\n")
      : "- ev-cost-per-mile-calculator: Interactive EV & PHEV Cost-Per-Mile Calculator";

    const messagesPayload = [
      {
        role: "system",
        content: `${SYSTEM_PROMPT}${customInstr ? `\n\nExtra admin instructions:\n${customInstr}` : ""}\n\nAvailable Amazon product IDs:\n${productContext}\n\nRelevant site articles:\n${articleContext}`,
      },
      ...history.map((m) => ({
        role: m.role === "assistant" ? "assistant" : "user",
        content: m.content,
      })),
      { role: "user", content: userMessage },
    ];

    const aiRes = await fetch("https://api.openai.com/v1/chat/completions", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${OPENAI_API_KEY}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        model,
        temperature,
        max_tokens: 540,
        response_format: { type: "json_object" },
        messages: messagesPayload,
      }),
    });

    const aiJson = await aiRes.json();
    const rawContent = aiJson?.choices?.[0]?.message?.content || "{}";
    let parsed: {
      reply?: string;
      suggested_options?: string[];
      product_ids?: string[];
      article_slugs?: string[];
    } = {};
    try {
      parsed = JSON.parse(rawContent);
    } catch {
      parsed = { reply: rawContent };
    }

    const reply =
      String(parsed.reply || "").trim() ||
      "For a quick benchmark, an average 3.4 mi/kWh EV charged at $0.17/kWh residential rates (11% L2 loss) costs about $0.056/mile, compared to $0.16–$0.19/mile on $0.52/kWh public DC fast charging. Share your vehicle model, monthly miles, and city or $/kWh rate for an exact calculation.";
    const suggestedOptions = Array.isArray(parsed.suggested_options)
      ? parsed.suggested_options.slice(0, 3).map(String)
      : [
          "Model Y apartment public charging cost",
          "Is Electrify America Pass+ worth it?",
          "RAV4 Prime electric vs gas break-even",
        ];

    const chosenProds = (Array.isArray(parsed.product_ids) ? parsed.product_ids : [])
      .map((id) => AMAZON_PICKS[id])
      .filter(Boolean)
      .slice(0, 2);

    const chosenSlugs = new Set(Array.isArray(parsed.article_slugs) ? parsed.article_slugs : []);
    const chosenArticles = matchedArticles
      .filter((a) => chosenSlugs.has(a.slug))
      .slice(0, 3);
    if (chosenArticles.length === 0 && matchedArticles.length > 0) {
      chosenArticles.push(...matchedArticles.slice(0, 2));
    }

    const pt = Number(aiJson?.usage?.prompt_tokens || 0);
    const ct = Number(aiJson?.usage?.completion_tokens || 0);
    const tt = Number(aiJson?.usage?.total_tokens || pt + ct);
    const costUsd = estimateCostUsd(model, pt, ct);

    if (sessionId) {
      await supabase.from("evmilecost_chat_messages").insert({
        session_id: sessionId,
        role: "assistant",
        content: reply,
        recommended_articles: chosenArticles,
        suggested_options: suggestedOptions,
        model,
        prompt_tokens: pt,
        completion_tokens: ct,
        total_tokens: tt,
        cost_usd: costUsd,
      });

      const { data: sess } = await supabase
        .from("evmilecost_chat_sessions")
        .select("messages_count, prompt_tokens, completion_tokens, total_tokens, estimated_cost_usd")
        .eq("id", sessionId)
        .maybeSingle();

      await supabase
        .from("evmilecost_chat_sessions")
        .update({
          last_user_message: userMessage,
          messages_count: (sess?.messages_count || 1) + 1,
          recommended_articles: chosenArticles,
          prompt_tokens: (sess?.prompt_tokens || 0) + pt,
          completion_tokens: (sess?.completion_tokens || 0) + ct,
          total_tokens: (sess?.total_tokens || 0) + tt,
          estimated_cost_usd: Number(sess?.estimated_cost_usd || 0) + costUsd,
          model_used: model,
          last_message_at: new Date().toISOString(),
        })
        .eq("id", sessionId);
    }

    await supabase.from("token_usage").insert({
      source: "evmilecost.com",
      content_type: "ai_chat",
      model,
      prompt_tokens: pt,
      completion_tokens: ct,
      total_tokens: tt,
      images_generated: 0,
      estimated_cost_usd: costUsd,
      slug: sessionId || "anon",
    });

    return json({
      session_id: sessionId,
      model,
      reply,
      suggested_options: suggestedOptions,
      recommended_articles: chosenArticles,
      recommended_products: chosenProds,
    });
  } catch (err) {
    console.error("evmilecost-chat error:", err);
    return json({ error: String((err as Error).message || err) }, 500);
  }
});
