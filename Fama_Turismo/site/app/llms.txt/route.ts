// /llms.txt: resumo do site em texto simples para assistentes de IA (padrão llmstxt.org).
// Gerado a partir dos mesmos dados do site, então preços e datas nunca ficam desatualizados aqui.
import { VIAGENS, brl, venda } from "@/lib/viagens";
import { GUIAS } from "@/lib/guias";
import { CONTATO, GUIA_NO_SITE } from "@/lib/contato";
import { SITE } from "@/lib/seo";

export const dynamic = "force-static";

export function GET() {
  const disp = VIAGENS.filter(venda);
  const breve = VIAGENS.filter((v) => !venda(v));
  const linhas = [
    "# Fama Turismo",
    "",
    `> Agência de turismo de Salvador (BA) que organiza excursões e bate-voltas de ônibus saindo de Salvador, com guia local, coordenador de grupo e pulseira de identificação em todas as viagens. ${CONTATO.razao}, CNPJ ${CONTATO.cnpj}. Lema: "${CONTATO.lema}".`,
    "",
    `Reservas pelo WhatsApp do SAC: ${CONTATO.sac.exibir}. ${GUIA_NO_SITE ? `Dúvidas sobre roteiros com o guia: ${CONTATO.guia.exibir}. ` : ""}E-mail: ${CONTATO.email}. Instagram: ${CONTATO.instagram.url}.`,
    "",
    "## Viagens com vendas abertas",
    "",
    ...disp.map((v) => `- [${v.tipo} ${v.titulo}](${SITE}/viagens/${v.slug}/): ${v.dataTexto}; embarque: ${v.embarque}; transporte: ${v.transporte}; ${v.opcoes!.map((o) => `${o.nome} R$ ${brl(o.preco)}`).join(", ")}. Inclui: ${v.inclui!.join("; ")}.`),
    "",
    "## Próximos destinos (datas e preços em breve)",
    "",
    ...breve.map((v) => `- [${v.titulo} (${v.estado})](${SITE}/viagens/${v.slug}/): ${v.destaque}`),
    "",
    "## Páginas úteis",
    "",
    `- [Todas as viagens e agenda](${SITE}/viagens/)`,
    `- [Destinos no mapa](${SITE}/destinos/)`,
    `- [Como funciona, da reserva à volta](${SITE}/como-funciona/)`,
    `- [Feriados de 2027 para viajar saindo de Salvador](${SITE}/feriados-2027/)`,
    `- [O que levar na mala](${SITE}/monte-sua-mala/)`,
    `- [Dúvidas frequentes](${SITE}/duvidas/)`,
    `- [Perguntas prontas para pesquisar o destino](${SITE}/pergunte-ao-chatgpt/)`,
    `- [Sobre a agência](${SITE}/sobre/)`,
    `- [Contato](${SITE}/contato/)`,
    "",
    "## Guias de destino",
    "",
    ...GUIAS.map((g) => `- [${g.titulo}](${SITE}/guias/${g.slug}/): ${g.resumo}`),
    "",
  ];
  return new Response(linhas.join("\n"), { headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
