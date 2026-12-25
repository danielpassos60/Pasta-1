import type { Viagem } from "./viagens";
import { RODOVIARIA } from "./conteudo";

export const SITE_CURTO = "https://famaturismooficial.com.br";
// Arquivo de agenda (.ics): abre no calendário do celular com a data da viagem.
export function agendaICS(v: Viagem) {
  const d = (s: string, mais = 0) => new Date(Date.parse(s) + mais * 864e5).toISOString().slice(0, 10).replace(/-/g, "");
  const limpo = (s: string) => s.replace(/([,;\\])/g, "\\$1");
  return "data:text/calendar;charset=utf-8," + encodeURIComponent(["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Fama Turismo//Viagens//PT", "BEGIN:VEVENT",
    `UID:${v.slug}-${v.dataIda}@famaturismooficial.com.br`, `DTSTAMP:${d(v.dataIda!)}T000000Z`, `DTSTART;VALUE=DATE:${d(v.dataIda!)}`, `DTEND;VALUE=DATE:${d(v.dataVolta!, 1)}`,
    `SUMMARY:${limpo(`Viagem Fama Turismo: ${v.titulo}`)}`, `LOCATION:${limpo(RODOVIARIA.serve(v.embarque) ? `${v.embarque}, Águas Claras` : v.embarque!)}`,
    `DESCRIPTION:${limpo(`${v.saida ? v.saida + ". " : ""}Confirme o local e o horário com o coordenador. ${SITE_CURTO}/viagens/${v.slug}/`)}`, "END:VEVENT", "END:VCALENDAR"].join("\r\n"));
}
