// Feriados de 2027 para quem mora em Salvador. Datas nacionais, da Bahia e do município, conferidas em dezembro de 2026.
export type Feriado = { data: string; nome: string; vale: string; dica?: string };
export const FERIADOS: Feriado[] = [
  { data: "2027-02-09", nome: "Carnaval", vale: "ponto facultativo", dica: "Em Salvador a festa começa na quinta, dia 4." },
  { data: "2027-03-26", nome: "Sexta-feira Santa", vale: "feriado nacional", dica: "A Páscoa é no domingo, dia 28." },
  { data: "2027-04-21", nome: "Tiradentes", vale: "feriado nacional" },
  { data: "2027-05-01", nome: "Dia do Trabalho", vale: "feriado nacional" },
  { data: "2027-05-27", nome: "Corpus Christi", vale: "confirme a folga na sua empresa" },
  { data: "2027-06-24", nome: "São João", vale: "feriado em Salvador" },
  { data: "2027-07-02", nome: "Independência da Bahia", vale: "feriado na Bahia" },
  { data: "2027-09-07", nome: "Independência do Brasil", vale: "feriado nacional" },
  { data: "2027-10-12", nome: "Nossa Senhora Aparecida", vale: "feriado nacional", dica: "Também é o Dia das Crianças." },
  { data: "2027-11-02", nome: "Finados", vale: "feriado nacional" },
  { data: "2027-11-15", nome: "Proclamação da República", vale: "feriado nacional" },
  { data: "2027-11-20", nome: "Dia da Consciência Negra", vale: "feriado nacional" },
  { data: "2027-12-08", nome: "Nossa Senhora da Conceição da Praia", vale: "feriado em Salvador" },
  { data: "2027-12-25", nome: "Natal", vale: "feriado nacional" },
];
export const MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"];
const SEMANA = ["domingo", "segunda", "terça", "quarta", "quinta", "sexta", "sábado"];
const FOLGA = ["Cai no domingo.", "Três dias, de sábado a segunda.", "Quatro dias, para quem folga na segunda.", "Cai no meio da semana.", "Quatro dias, para quem folga na sexta.", "Três dias, de sexta a domingo.", "Cai no fim de semana."];
export function sobre(f: Feriado) {
  const d = new Date(f.data + "T12:00:00Z").getUTCDay();
  return { semana: SEMANA[d], folga: FOLGA[d], emenda: [1, 2, 4, 5].includes(d) };
}
