// Textos usados em mais de uma página (home, Como funciona, Dúvidas, Sobre).
import { CONTATO, GUIA_NO_SITE } from "./contato";
import { DOC_CRIANCA, DOC_LEVE } from "./documentos";

export const DIFERENCIAIS: [string, string, string][] = [
  ["onibus", "Ônibus confortável", "Executivo, semi-leito ou double deck, sempre com ar-condicionado."],
  ["guia", "Guia local", "Quem conhece o destino mostra o melhor de cada lugar."],
  ["coordenador", "Coordenador no grupo", "Uma pessoa da Fama acompanha você do embarque à volta."],
  ["pulseira", "Pulseira de identificação", "Mais segurança e organização para todo o grupo."],
  ["embarque", "Saída de Salvador", "Embarque na Rodoviária de Salvador, sem complicação."],
  ["seguro", "Compra segura", "Pagamento para o CNPJ da empresa e atendimento pelo SAC."],
];

export const PASSOS: [string, string][] = [
  ["Escolha a viagem", "Veja datas, preços, roteiro e tudo o que está incluso."],
  ["Reserve pelo WhatsApp", "O SAC confirma a vaga e envia os dados do Pix para o CNPJ da Fama."],
  ["Embarque e aproveite", "No dia, é só chegar no ponto de embarque. O resto é com a gente."],
];

// A rodoviária de Salvador mudou para Águas Claras em 20/01/2026 e a antiga (Av. ACM) fechou. O aviso evita que alguém vá para o lugar errado.
export const RODOVIARIA = {
  serve: (embarque?: string) => /rodovi/i.test(embarque ?? ""),
  aviso: "A rodoviária fica em Águas Claras, ao lado do metrô, desde janeiro de 2026.",
  mapa: "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent("Nova Rodoviária de Salvador, Águas Claras"),
};

export type Pergunta = [string, string];
export const DUVIDAS: { tema: string; itens: Pergunta[] }[] = [
  {
    tema: "Reserva e pagamento",
    itens: [
      ["Como faço para reservar?", "Escolha a viagem, clique em \"Reservar pelo WhatsApp\" e fale com o SAC. A vaga é confirmada depois do pagamento."],
      ["Quais as formas de pagamento?", "Hoje o pagamento é por Pix para o CNPJ 68.582.992/0001-46 (Fama Turismo). Em breve também com cartão pelo site."],
      ["Criança paga?", "Depende da viagem. No Xingó, por exemplo, crianças até 6 anos pagam R$ 50. As regras de cada viagem estão na página dela."],
      ["E se eu desistir?", "Quem compra pela internet ou pelo WhatsApp pode desistir em até 7 dias corridos depois da compra e receber tudo de volta. Depois disso, valem as condições informadas pelo SAC na confirmação da reserva."],
      ["Como sei que estou pagando para a Fama?", "O Pix é sempre para o CNPJ 68.582.992/0001-46. Antes de confirmar, veja se o nome que aparece no aplicativo do banco é o da Fama Turismo. Na dúvida, não pague e fale com o SAC."],
      ["Posso reservar para um grupo de amigos?", "Pode. Na página da viagem, escolha a quantidade de pessoas e envie o pedido de uma vez só para o SAC."],
    ],
  },
  {
    tema: "Embarque e viagem",
    itens: [
      ["De onde saem as viagens?", "As viagens saem de Salvador. O local e o horário exatos de embarque estão na página de cada viagem e são confirmados pelo coordenador. Atenção: desde janeiro de 2026 a rodoviária de Salvador funciona em Águas Claras, ao lado do metrô."],
      ["Quais documentos levar?", `${DOC_LEVE} ${DOC_CRIANCA}`],
      ["Para que serve a pulseira?", "Ela identifica quem é do grupo. Ajuda o guia e o coordenador nas paradas, nos passeios e na volta ao ônibus."],
      ["O que levar na mala?", "Use a página Monte sua mala: escolha a viagem, marque o que já separou e mande a lista para o seu WhatsApp."],
    ],
  },
  {
    tema: "Atendimento",
    itens: [
      ["Posso tirar dúvidas antes de comprar?", GUIA_NO_SITE ? `Claro! Fale com o guia pelo WhatsApp ${CONTATO.guia.exibir} para dúvidas sobre roteiro e destino.` : `Claro! Fale com o SAC pelo WhatsApp ${CONTATO.sac.exibir}.`],
      ["Quero viajar para um destino que está em breve. O que faço?", "Abra a página do destino e toque em \"Quero ser avisado\". O SAC avisa você quando a data e o preço saírem."],
    ],
  },
];
// As seis principais aparecem também na página inicial.
const t = (p: string) => DUVIDAS.flatMap((d) => d.itens).find(([q]) => q.startsWith(p))!;
export const FAQ: Pergunta[] = [t("Como faço"), t("Quais as formas"), t("De onde"), t("Criança"), t("Posso tirar"), t("Quais documentos")];
