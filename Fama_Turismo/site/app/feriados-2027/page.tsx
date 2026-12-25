import type { Metadata } from "next";
import { Cabeca } from "@/components/Cabeca";
import { Chamada } from "@/components/Chamada";
import { Icone } from "@/components/Icones";
import { AteSair } from "@/components/Prazo";
import { FERIADOS, MESES, sobre } from "@/lib/feriados";
import { disponiveis, brl } from "@/lib/viagens";
import { waSac } from "@/lib/contato";
import { ld, og, jsonLdMigalha } from "@/lib/seo";

export const metadata: Metadata = {
  title: "Feriados de 2027 para viajar saindo de Salvador",
  description: "Calendário de feriados de 2027 em Salvador, com os que dão para emendar e as viagens da Fama Turismo marcadas em cada data.",
  alternates: { canonical: "/feriados-2027/" },
  ...og("/og/feriados-2027.jpg", "/feriados-2027/"),
};

export default function Feriados() {
  const viagens = disponiveis(), emendas = FERIADOS.filter((f) => sobre(f).emenda).length;
  const naData = (d: string) => viagens.find((v) => v.dataIda! <= d && v.dataVolta! >= d);
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdMigalha([["Início", "/"], ["Guias de viagem", "/guias/"], ["Feriados de 2027", "/feriados-2027/"]]))} />
      <Cabeca foto="/fotos/porto-seguro-praia.jpg" legenda="Porto Seguro" atual="Feriados de 2027" pai={["Guias de viagem", "/guias/"]} titulo="Feriados de 2027 para viajar" texto={`De Salvador, ${emendas} feriados do ano dão para emendar com o fim de semana. Veja as datas e escolha a sua.`} />
      <section className="secao">
        <div className="wrap wrap--estreito">
          <ol className="fer">
            {FERIADOS.map((f) => {
              const s = sobre(f), v = naData(f.data), [, m, d] = f.data.split("-").map(Number);
              return (
                <AteSair key={f.data} data={f.data}><li className={v ? "fer--viagem" : s.emenda ? "fer--emenda" : ""}>
                  <time dateTime={f.data}><b>{d}</b>{MESES[m - 1]}</time>
                  <div>
                    <h2>{f.nome}</h2>
                    <p>{s.semana.replace(/^./, (c) => c.toUpperCase())}, {f.vale}. {s.folga}{f.dica && ` ${f.dica}`}</p>
                    {v
                      ? <a className="fer__viagem" href={`/viagens/${v.slug}/`}><Icone nome="onibus" size={26} /><span><b>{v.titulo}</b>{v.dataTexto}, a partir de R${"\u00a0"}{brl(v.precoDesde!)}</span></a>
                      : <a className="fer__pedir" href={waSac(`Olá! Quero viajar no feriado *${f.nome}* (${String(d).padStart(2, "0")}/${String(m).padStart(2, "0")}/2027). A Fama vai ter viagem nessa data?`)} target="_blank" rel="noopener">Quero viajar nessa data</a>}
                  </div>
                </li></AteSair>
              );
            })}
          </ol>
          <p className="fer__nota">Ponto facultativo e feriado municipal dependem da empresa em que você trabalha. Confirme a folga antes de reservar.</p>
        </div>
      </section>
      <section className="secao secao--nevoa">
        <div className="wrap wrap--estreito fer__fim">
          <h2 className="sub sub--topo">Também temos viagem fora do feriado</h2>
          <p>O destino costuma ficar mais tranquilo e você não gasta folga em um bate-volta de domingo.</p>
          <a className="btn btn--marinho btn--lg" href="/viagens/">Ver a agenda de 2027</a>
        </div>
      </section>
      <Chamada />
    </>
  );
}
