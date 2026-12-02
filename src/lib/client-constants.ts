export const SITE_URL = "https://evmilecost.com";
export const CHAT_ENDPOINT =
  "https://ehwjvuhbimqakvzqbvvg.supabase.co/functions/v1/evmilecost-chat";

export function trackClick(
  source: string,
  extra?: {
    article_slug?: string;
    article_title?: string;
    category?: string;
    target_url?: string;
  }
) {
  if (typeof window === "undefined") return;
  try {
    const sid = window.localStorage.getItem("emc_chat_session_id");
    const vid = window.localStorage.getItem("emc_visitor_id") || "web";
    fetch(CHAT_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        action: "track_click",
        session_id: sid || null,
        visitor_id: vid,
        article_slug: extra?.article_slug || source,
        article_title: extra?.article_title || source,
        category: extra?.category || "amazon",
        target_url: extra?.target_url || window.location.href,
        page_url: window.location.href,
      }),
      keepalive: true,
    }).catch(() => {});
  } catch {
    // ignore analytics failures
  }
}
