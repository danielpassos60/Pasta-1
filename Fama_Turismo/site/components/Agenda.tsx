import { Viagem } from "@/lib/viagens";
import { AteSair } from "./Prazo";

const MESES = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"];

// Linha do ano com as viagens já marcadas, no mês da saída.
export function Agenda({ viagens }: { viagens: Viagem[] }) {
  if (!viagens.length) return <p>As próximas datas saem em breve.</p>;
  const ano = viagens[0].dataIda!.slice(0, 4);
  return (
    <ol className="agenda" aria-label={`Agenda de ${ano}`}>
      {MESES.map((m, k) => {
        const doMes = viagens.filter((v) => v.dataIda!.startsWith(`${ano}-${String(k + 1).padStart(2, "0")}`));
        return (
          <li key={m} className={doMes.length ? "on" : ""}>
            <span>{m}</span>
            {doMes.map((v) => <AteSair key={v.slug} data={v.dataIda}><a href={`/viagens/${v.slug}/`}><b>{Number(v.dataIda!.slice(8))}</b>{v.curto}</a></AteSair>)}
          </li>
        );
      })}
    </ol>
  );
}
