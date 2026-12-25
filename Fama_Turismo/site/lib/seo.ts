// Dados estruturados (schema.org em JSON-LD) e perguntas frequentes geradas a partir dos dados das viagens.
// É o formato oficial que Google, ChatGPT, Gemini e Perplexity leem para entender quem é a agência,
// quais viagens ela vende, quando, por quanto e de onde saem. Tudo aqui sai de lib/viagens.ts e
// lib/contato.ts, então as respostas ficam sempre iguais ao que está escrito na página.
import { CONTATO, GUIA_NO_SITE } from "./contato";
import { RODOVIARIA } from "./conteudo";
import { Viagem, brl, venda } from "./viagens";

export const SITE = "https://famaturismooficial.com.br";
const ID_AGENCIA = `${SITE}/#agencia`;

const tel = (n: string) => `+${n.slice(0, 2)} ${n.slice(2, 4)} ${n.slice(4, 9)}-${n.slice(9)}`;

// Imagem e textos que aparecem quando alguém manda o link no WhatsApp ou no Instagram. As imagens saem de ferramentas/og.mjs.
export const og = (imagem: string, url?: string) => ({
  openGraph: { type: "website" as const, locale: "pt_BR", siteName: "Fama Turismo", ...(url && { url }), images: [{ url: imagem, width: 1200, height: 630 }] },
  twitter: { card: "summary_large_image" as const, images: [imagem] },
});

export function jsonLdAgencia() {
  return {
    "@context": "https://schema.org",
    "@type": "TravelAgency",
    "@id": ID_AGENCIA,
    name: "Fama Turismo",
    legalName: CONTATO.razao,
    taxID: CONTATO.cnpj,
    slogan: CONTATO.lema,
    description: "Agência de turismo de Salvador (BA) que organiza excursões e bate-voltas de ônibus saindo de Salvador, com guia local, coordenador de grupo e pulseira de identificação em todas as viagens.",
    url: SITE,
    sameAs: [CONTATO.instagram.url],
    logo: `${SITE}/img/fama_horizontal_positiva.svg`,
    image: `${SITE}/fotos/trancoso-aerea.jpg`,
    email: CONTATO.email,
    telephone: tel(CONTATO.sac.numero),
    address: { "@type": "PostalAddress", addressLocality: "Salvador", addressRegion: "BA", addressCountry: "BR" },
    areaServed: [{ "@type": "City", name: "Salvador" }, { "@type": "State", name: "Bahia" }],
    contactPoint: [
      { "@type": "ContactPoint", contactType: "sales", telephone: tel(CONTATO.sac.numero), availableLanguage: "pt-BR", description: "SAC: compras e reservas pelo WhatsApp" },
      ...(GUIA_NO_SITE ? [{ "@type": "ContactPoint", contactType: "customer support", telephone: tel(CONTATO.guia.numero), availableLanguage: "pt-BR", description: "Guia: dúvidas sobre roteiros e destinos pelo WhatsApp" }] : []),
    ],
    knowsAbout: ["excursões saindo de Salvador", "bate-volta saindo de Salvador", "turismo no Nordeste", "viagens em grupo de ônibus"],
  };
}

export function jsonLdViagem(v: Viagem) {
  const url = `${SITE}/viagens/${v.slug}/`;
  const base = {
    "@context": "https://schema.org",
    "@type": "TouristTrip",
    "@id": `${url}#viagem`,
    name: `${v.tipo} ${v.titulo} saindo de Salvador`,
    description: [v.destaque, ...v.descricao].join(" "),
    url,
    image: v.fotos.map((f) => `${SITE}${f}`),
    touristType: ["Viagem em grupo", "Família", "Amigos"],
    provider: { "@id": ID_AGENCIA },
    itinerary: (v.pontos ?? [{ nome: v.curto, texto: v.destaque }]).map((p) => ({
      "@type": "TouristAttraction", name: p.nome, description: p.texto,
    })),
  };
  if (!venda(v)) return base;
  return {
    ...base,
    subjectOf: {
      "@type": "Event",
      name: `${v.titulo} (${v.dataTexto})`,
      startDate: v.dataIda,
      endDate: v.dataVolta,
      eventStatus: "https://schema.org/EventScheduled",
      eventAttendanceMode: "https://schema.org/OfflineEventAttendanceMode",
      location: { "@type": "Place", name: v.embarque, address: { "@type": "PostalAddress", addressLocality: "Salvador", addressRegion: "BA", addressCountry: "BR" } },
      organizer: { "@id": ID_AGENCIA },
      offers: v.opcoes!.map((o) => ({
        "@type": "Offer", name: o.nome, price: o.preco.toFixed(2), priceCurrency: "BRL",
        availability: "https://schema.org/InStock", validThrough: `${v.inscricoesAte ?? v.dataIda}T23:59:59-03:00`, url, seller: { "@id": ID_AGENCIA },
      })),
    },
  };
}

// Perguntas que as pessoas fazem ao Google e ao ChatGPT ("quanto custa excursão para o Xingó saindo de Salvador?").
// As respostas usam só dados da viagem: nada inventado.
export function faqViagem(v: Viagem): [string, string][] {
  if (v.status === "disponivel" && !venda(v)) return [[`Quando é a próxima viagem para ${v.curto}?`, `A última saída já aconteceu e a próxima data ainda não foi divulgada. Para ser avisado primeiro, fale com o SAC pelo WhatsApp ${CONTATO.sac.exibir}.`]];
  if (v.status !== "disponivel") {
    return [
      [`Tem excursão para ${v.curto} saindo de Salvador?`, `Sim, a Fama Turismo está preparando uma excursão para ${v.titulo} saindo de Salvador. Datas e preços ainda não foram divulgados. Para ser avisado primeiro, fale com o SAC pelo WhatsApp ${CONTATO.sac.exibir}.`],
      [`O que conhecer em ${v.curto}?`, v.descricao.join(" ")],
    ];
  }
  const precos = v.opcoes!.map((o) => `${o.nome}${o.detalhe ? ` (${o.detalhe})` : ""}: R$ ${brl(o.preco)}`).join("; ");
  const f: [string, string][] = [
    [`Quanto custa a ${v.tipo.toLowerCase()} para ${v.curto} saindo de Salvador?`, `${precos}.${v.reserva ? ` ${v.reserva}.` : ""} Reservas pelo WhatsApp do SAC da Fama Turismo: ${CONTATO.sac.exibir}.`],
    [`Quando é a próxima viagem para ${v.curto}?`, `${v.dataTexto}, com embarque em ${v.embarque}.${v.saida ? ` ${v.saida}.` : ""}${RODOVIARIA.serve(v.embarque) ? ` ${RODOVIARIA.aviso}` : ""}`],
    [`O que está incluso na viagem para ${v.curto}?`, `${v.inclui!.join(", ")}.${v.naoInclui ? ` Não incluso: ${v.naoInclui.join(", ").toLowerCase()}.` : ""}`],
    [`Como é o transporte?`, `${v.transporte}, saindo de Salvador, com guia local e coordenador de grupo acompanhando a viagem.`],
    [`Qual é o roteiro?`, v.roteiro!.map((d) => `${d.dia}: ${d.titulo}. ${d.texto}`).join(" ")],
    [`O que levar?`, v.informacoes!.join(" ")],
    [`Como reservar?`, `Pelo WhatsApp do SAC da Fama Turismo, ${CONTATO.sac.exibir}.${GUIA_NO_SITE ? ` Dúvidas sobre o roteiro com o guia: ${CONTATO.guia.exibir}.` : ""}`],
  ];
  return f;
}

export function jsonLdFaq(itens: [string, string][]) {
  return {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: itens.map(([q, a]) => ({ "@type": "Question", name: q, acceptedAnswer: { "@type": "Answer", text: a } })),
  };
}

export function jsonLdMigalha(itens: [string, string][]) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: itens.map(([nome, url], k) => ({ "@type": "ListItem", position: k + 1, name: nome, item: `${SITE}${url}` })),
  };
}

// Componente-texto: serializa com segurança (escapa "<" para não fechar a tag script).
export const ld = (o: unknown) => ({ __html: JSON.stringify(o).replace(/</g, "\\u003c") });
