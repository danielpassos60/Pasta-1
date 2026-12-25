// Imagens que aparecem quando alguém manda um link do site no WhatsApp, no Instagram ou no Facebook (1200x630).
// Uso: node ferramentas/og.mjs   (precisa do Playwright). Rode de novo quando mudar uma viagem.
// Sem preço de propósito: o WhatsApp guarda a imagem por dias e um preço antigo confundiria o cliente.
import { createRequire } from "node:module";
import { readFileSync, mkdirSync } from "node:fs";
import { resolve } from "node:path";
const { chromium } = createRequire(import.meta.url)("playwright");
const raiz = resolve(import.meta.dirname, ".."), ler = (a) => readFileSync(resolve(raiz, a));
const url = (a, t) => `data:${t};base64,${ler(a).toString("base64")}`;

const fonte = ler("lib/viagens.ts").toString(), viagens = [];
for (const parte of fonte.split(/\bslug: "/).slice(1)) {
  const p = (c) => parte.match(new RegExp(`\\b${c}: "([^"]+)"`))?.[1];
  const foto = parte.match(/fotos: \["([^"]+)"/)?.[1];
  if (foto) viagens.push({ arq: parte.split('"')[0], titulo: p("titulo"), foto, linha: p("status") === "disponivel" ? p("dataTexto") : "Em breve, saindo de Salvador", kick: `${p("tipo")}, ${p("estado")}` });
}
const guias = [...ler("lib/guias.ts").toString().matchAll(/\bslug: "([^"]+)"[\s\S]*?titulo: "([^"]+)"[\s\S]*?foto: "([^"]+)"/g)].map(([, s, t, f]) => ({ arq: `guia-${s}`, titulo: t, foto: f, linha: "Guia de viagem", kick: "" }));
const itens = [
  { arq: "fama", titulo: "Viagens saindo de Salvador", foto: "/fotos/trancoso-aerea.jpg", linha: "Excursões e bate-voltas em grupo", kick: "" },
  { arq: "feriados-2027", titulo: "Feriados de 2027 para viajar", foto: "/fotos/porto-seguro-praia.jpg", linha: "Datas para quem sai de Salvador", kick: "" },
  ...viagens, ...guias,
];
mkdirSync(resolve(raiz, "public/og"), { recursive: true });
const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1200, height: 630 } });
for (const i of itens) {
  const g = i.titulo.length > 34 ? 72 : 88;
  await pg.setContent(`<style>
    @font-face{font-family:J;font-weight:800;src:url(${url("app/fonts/PlusJakartaSansExtraBold.woff2", "font/woff2")})}
    @font-face{font-family:J;font-weight:700;src:url(${url("app/fonts/PlusJakartaSansBold.woff2", "font/woff2")})}
    body{margin:0;width:1200px;height:630px;position:relative;overflow:hidden;color:#fff;font-family:J;background:#142A43}
    .f{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
    .g{position:absolute;inset:0;background:linear-gradient(0deg,rgba(20,42,67,.94) 6%,rgba(20,42,67,.42) 62%,rgba(20,42,67,.5))}
    .l{position:absolute;left:64px;top:52px;height:84px}
    .t{position:absolute;left:64px;right:64px;bottom:56px}
    h1{font-size:${g}px;line-height:1;letter-spacing:-.04em;margin:0 0 26px;max-width:12.5em;text-wrap:balance}
    p{margin:0;display:flex;align-items:center;gap:18px;font-weight:700;font-size:32px}
    p b{background:#E77B59;color:#142A43;border-radius:99px;padding:9px 26px 11px}
  </style><img class=f src="${url("public" + i.foto, "image/jpeg")}"><div class=g></div><img class=l src="${url("public/img/fama_horizontal_negativa.svg", "image/svg+xml")}">
  <div class=t><h1>${i.titulo}</h1><p><b>${i.linha}</b>${i.kick}</p></div>`);
  await pg.evaluate(() => Promise.all([document.fonts.ready, ...[...document.images].map((x) => x.decode())]));
  await pg.screenshot({ path: resolve(raiz, `public/og/${i.arq}.jpg`), type: "jpeg", quality: 80 });
}
await b.close();
console.log(itens.length, "imagens em public/og");
