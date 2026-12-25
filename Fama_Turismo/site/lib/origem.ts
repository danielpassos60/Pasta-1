// De onde a pessoa veio (Instagram, TikTok, Google...). Fica só nesta visita e só no aparelho dela.
// A informação entra no fim da mensagem do WhatsApp, à vista de quem envia, para a Fama saber qual rede traz venda.
const CHAVE = "fama-origem";
const REDES: [RegExp, string][] = [[/instagram|^ig$|^insta$/, "Instagram"], [/tiktok/, "TikTok"], [/facebook|^fb$/, "Facebook"], [/youtu/, "YouTube"], [/google/, "Google"], [/bing/, "Bing"], [/chatgpt|openai|perplexity|gemini|claude/, "assistente de IA"], [/^turma$/, "convite de um amigo"], [/panfleto|cartao|qr/, "material impresso"]];
const nome = (s: string) => REDES.find(([r]) => r.test(s))?.[1];

export function anotarOrigem() {
  try {
    if (sessionStorage.getItem(CHAVE)) return;
    const q = new URLSearchParams(location.search), marca = (q.get("de") || q.get("utm_source") || "").toLowerCase();
    let de = marca ? nome(marca) : undefined;
    if (!de && document.referrer) { const h = new URL(document.referrer).hostname; if (h !== location.hostname) de = nome(h); }
    if (de) sessionStorage.setItem(CHAVE, de);
  } catch {}
}
export function comOrigem(texto: string) {
  try { const de = sessionStorage.getItem(CHAVE); return de && !texto.includes("(Cheguei por:") ? `${texto}\n\n(Cheguei por: ${de})` : texto; } catch { return texto; }
}
// Vale para qualquer link do WhatsApp da Fama, em qualquer página.
export function marcarLink(a: HTMLAnchorElement) {
  if (!/^https:\/\/wa\.me\/\d/.test(a.href)) return;
  const u = new URL(a.href), t = u.searchParams.get("text") ?? "", novo = comOrigem(t);
  if (novo !== t) a.href = `${u.origin}${u.pathname}?text=${encodeURIComponent(novo)}`;
}
