// Perguntas prontas para o visitante pesquisar no ChatGPT. Tudo o que é enviado aparece na tela antes, e dá para editar.
import { Viagem } from "./viagens";

export const COMPANHIAS: [string, string][] = [
  ["Sozinho", "Vou viajar sem acompanhante."],
  ["Casal", "Vamos em casal."],
  ["Com crianças", "Vou com crianças."],
  ["Com amigos", "Vou com um grupo de amigos."],
  ["Com idosos", "Vou com pessoas idosas."],
];

type Tema = { id: string; nome: string; pergunta: (v: Viagem) => string };
const mes = (v: Viagem) => (v.dataIda ? `em ${new Date(v.dataIda + "T12:00:00Z").toLocaleDateString("pt-BR", { month: "long", timeZone: "UTC" })}` : "em cada época do ano");
export const TEMAS: Tema[] = [
  { id: "conhecer", nome: "O que fazer lá", pergunta: () => "O que vale a pena conhecer nesses lugares? Escolha os 5 melhores e diga, para cada um, por que ir, quanto tempo leva e se é pago. Diga o que combina com o meu tempo livre, sem mudar o roteiro da excursão." },
  { id: "comer", nome: "Onde comer", pergunta: () => "Quais são os pratos típicos e onde provar? Sugira restaurantes e barracas simples, médios e especiais, com a faixa de preço por pessoa. Avise o que pode dar alergia, como camarão, amendoim e dendê." },
  { id: "clima", nome: "Clima e roupa", pergunta: (v) => `Como costuma ser o tempo ${mes(v)}: temperatura, chuva e mar? Diga que roupa e que calçado levar para cada parte do passeio.${v.dataIda ? " Se faltarem menos de 10 dias para a viagem, procure também a previsão do tempo." : " Diga quais são os melhores meses para ir."}` },
  { id: "dinheiro", nome: "Quanto levar", pergunta: (v) => `Quanto dinheiro devo separar por pessoa para gastar lá?${v.naoInclui ? ` O pacote não inclui: ${v.naoInclui.join("; ").toLowerCase()}.` : ""} Monte uma tabela com gasto econômico, médio e folgado, e diga onde costuma ser difícil pagar com cartão.` },
  { id: "historia", nome: "História do lugar", pergunta: () => "Conte a história desses lugares de um jeito fácil, em até 10 frases. Depois, dê 5 curiosidades que eu possa contar no ônibus e sugira um filme, um livro ou uma música da região." },
  { id: "preparo", nome: "Como me preparar", pergunta: (v) => `${v.dataIda ? "Monte uma lista do que preciso resolver antes da viagem: 30 dias antes, 7 dias antes e na véspera." : "Monte uma lista do que já posso ir preparando para essa viagem."} Inclua documentos, saúde, dinheiro e celular, e os cuidados que o destino pede.` },
];

export function montaPergunta(v: Viagem, tema: string, companhia: string): string {
  const t = TEMAS.find((x) => x.id === tema)!, c = COMPANHIAS.find(([n]) => n === companhia);
  const lugares = (v.pontos ?? []).map((p) => p.nome).join(", ");
  return [
    `Vou fazer uma viagem em grupo, de ônibus, saindo de Salvador (BA), para: ${v.titulo} (${v.estado}).`,
    v.dataTexto ? `Data: ${v.dataTexto.toLowerCase()}.` : "A data ainda não foi marcada.",
    lugares ? `Lugares que quero conhecer: ${lugares}.` : undefined,
    v.roteiro && `Roteiro da excursão: ${v.roteiro.map((d) => `${d.dia.toLowerCase()}, ${d.titulo}`).join("; ")}.`,
    c && c[1],
    "",
    t.pergunta(v),
    "",
    "Responda em português simples. Pesquise na internet e mostre os links de onde tirou as informações. Se não achar um preço ou horário confirmado, diga isso em vez de chutar.",
  ].filter((x) => typeof x === "string").join("\n");
}
export const linkChatGPT = (texto: string) => `https://chatgpt.com/?hints=search&q=${encodeURIComponent(texto)}`;
