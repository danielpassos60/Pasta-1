// Textos usados em mais de uma página (home, Como funciona, Dúvidas, Sobre).
import { CONTATO } from "./contato";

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

export type Pergunta = [string, string];
export const DUVIDAS: { tema: string; itens: Pergunta[] }[] = [
  {
    tema: "Reserva e pagamento",
    itens: [
      ["Como faço para reservar?", "Escolha a viagem, clique em \"Reservar pelo WhatsApp\" e fale com o SAC. A vaga é confirmada depois do pagamento."],
      ["Quais as formas de pagamento?", "Hoje o pagamento é por Pix para o CNPJ 68.582.992/0001-46 (Fama Turismo). Em breve também com cartão pelo site."],
      ["Criança paga?", "Depende da viagem. No Xingó, por exemplo, crianças até 6 anos pagam R$ 50. As regras de cada viagem estão na página dela."],
      ["Posso reservar para um grupo de amigos?", "Pode. Na página da viagem, escolha a quantidade de pessoas e envie o pedido de uma vez só para o SAC."],
    ],
  },
  {
    tema: "Embarque e viagem",
    itens: [
      ["De onde saem as viagens?", "As viagens saem de Salvador. O local e o horário exatos de embarque estão na página de cada viagem e são confirmados pelo coordenador."],
      ["Quais documentos levar?", "Documento oficial com foto. Crianças precisam de certidão de nascimento ou RG."],
      ["Para que serve a pulseira?", "Ela identifica quem é do grupo. Ajuda o guia e o coordenador nas paradas, nos passeios e na volta ao ônibus."],
      ["O que levar na mala?", "Use a página Monte sua mala: escolha a viagem, marque o que já separou e mande a lista para o seu WhatsApp."],
    ],
  },
  {
    tema: "Atendimento",
    itens: [
      ["Posso tirar dúvidas antes de comprar?", `Claro! Fale com o guia pelo WhatsApp ${CONTATO.guia.exibir} para dúvidas sobre roteiro e destino.`],
      ["Quero viajar para um destino que está em breve. O que faço?", "Abra a página do destino e toque em \"Quero ser avisado\". O SAC avisa você quando a data e o preço saírem."],
    ],
  },
];
// As seis principais aparecem também na página inicial.
const t = (p: string) => DUVIDAS.flatMap((d) => d.itens).find(([q]) => q.startsWith(p))!;
export const FAQ: Pergunta[] = [t("Como faço"), t("Quais as formas"), t("De onde"), t("Criança"), t("Posso tirar"), t("Quais documentos")];
