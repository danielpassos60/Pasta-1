// Medição de visitas e anúncios. Só liga com o código da conta E com o "Aceitar" do visitante (LGPD).
// Para ativar: cole os códigos abaixo e publique. São códigos públicos, não são senhas.
export const GA4: string = process.env.NEXT_PUBLIC_GA4 || ""; // Google Analytics, formato G-XXXXXXXXXX
export const META: string = process.env.NEXT_PUBLIC_META || ""; // Meta Pixel, só números
export const TEM_RASTREIO = Boolean(GA4 || META);

export const CHAVE = "fama-cookies"; // guarda "sim" ou "nao" no aparelho
export const REABRIR = "fama:cookies"; // o rodapé dispara para abrir o aviso de novo

export type Evento = "ver_viagem" | "reserva" | "contato" | "cadastro";
type Dados = { viagem?: string; valor?: number; canal?: string };
type Janela = Window & { dataLayer?: unknown[]; gtag?: (...a: unknown[]) => void; fbq?: Fbq; _fbq?: Fbq };
type Fbq = { (...a: unknown[]): void; callMethod?: (...a: unknown[]) => void; queue: unknown[]; push: unknown; loaded: boolean; version: string };

const NOMES: Record<Evento, [string, string]> = { ver_viagem: ["view_item", "ViewContent"], reserva: ["generate_lead", "Lead"], contato: ["contato_whatsapp", "Contact"], cadastro: ["sign_up", "CompleteRegistration"] };
let ligado = false;
const fila: [Evento, Dados][] = [];

export const escolha = () => { try { return localStorage.getItem(CHAVE); } catch { return null; } };

export function rastrear(ev: Evento, d: Dados = {}) {
  if (!TEM_RASTREIO) return;
  if (!ligado) { if (fila.length < 20) fila.push([ev, d]); return; }
  const w = window as Janela, [ga, meta] = NOMES[ev], preco = d.valor ? { value: d.valor, currency: "BRL" } : {};
  w.gtag?.("event", ga, { ...preco, ...(d.viagem && { items: [{ item_name: d.viagem }] }), ...(d.canal && { canal: d.canal }) });
  w.fbq?.("track", meta, { ...preco, ...(d.viagem && { content_name: d.viagem }) });
}

const script = (src: string) => { const s = document.createElement("script"); s.async = true; s.src = src; document.head.appendChild(s); };

export function ligar() {
  if (ligado || !TEM_RASTREIO) return;
  ligado = true;
  const w = window as Janela;
  if (GA4) {
    w.dataLayer = w.dataLayer || [];
    // O Google exige o objeto "arguments" aqui, por isso não é uma função de seta.
    w.gtag = function () { w.dataLayer!.push(arguments); };
    w.gtag("js", new Date());
    w.gtag("config", GA4);
    script(`https://www.googletagmanager.com/gtag/js?id=${GA4}`);
  }
  if (META) {
    const f = function (...a: unknown[]) { if (f.callMethod) f.callMethod(...a); else f.queue.push(a); } as Fbq;
    f.queue = []; f.push = f; f.loaded = true; f.version = "2.0"; w.fbq = w._fbq = f;
    f("set", "autoConfig", false, META); // não lê formulários nem botões por conta própria
    f("init", META);
    f("track", "PageView");
    script("https://connect.facebook.net/pt_BR/fbevents.js");
  }
  fila.splice(0).forEach(([e, d]) => rastrear(e, d));
}

// Quem muda de ideia: apaga os cookies de medição e recarrega sem eles.
export function desligar() {
  const casa = location.hostname.replace(/^www\./, "");
  document.cookie.split(";").map((c) => c.split("=")[0].trim()).filter((n) => /^(_ga|_gid|_gcl|_fbp|_fbc)/.test(n))
    .forEach((n) => ["", `; domain=${casa}`, `; domain=.${casa}`].forEach((d) => { document.cookie = `${n}=; max-age=0; path=/${d}`; }));
  if (ligado) location.reload();
}
