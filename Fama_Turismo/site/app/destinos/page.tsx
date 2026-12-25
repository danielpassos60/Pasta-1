import type { Metadata } from "next";
import { Cabeca } from "@/components/Cabeca";
import { Mapa } from "@/components/Mapa";
import { Foto } from "@/components/Foto";
import { Chamada } from "@/components/Chamada";
import { VIAGENS, venda } from "@/lib/viagens";
import { legenda } from "@/lib/legendas";

export const metadata: Metadata = {
  title: "Destinos: o que conhecer em cada lugar",
  description: "Praias, cânions, serras e cidades históricas: veja o que conhecer em cada destino das viagens da Fama Turismo saindo de Salvador.",
  alternates: { canonical: "/destinos/" },
};

export default function Destinos() {
  return (
    <>
      <Cabeca foto="/fotos/chapada-vale-do-pati.jpg" legenda="Chapada Diamantina" atual="Destinos" titulo="Do sertão ao mar" texto={`${VIAGENS.length} viagens em ${new Set(VIAGENS.map((v) => v.estado)).size} estados, e o que não dá para perder em cada uma.`} />
      <section className="secao secao--nevoa"><div className="wrap"><h2 className="so-leitor">Destinos no mapa</h2><Mapa viagens={VIAGENS} /></div></section>
      <section className="secao">
        <div className="wrap roteiros">
          {VIAGENS.map((v) => (
            <article key={v.slug} className="rot">
              <a className="rot__foto" href={`/viagens/${v.slug}/`} tabIndex={-1} aria-hidden="true"><Foto src={v.fotos[0]} alt="" sizes="(max-width: 900px) 100vw, 580px" /><span className="legenda">{legenda(v.fotos[0])}</span></a>
              <div>
                <h2>{v.titulo} <small>{v.estado}</small></h2>
                <ul>{v.pontos!.slice(0, 4).map((p) => <li key={p.nome}><b>{p.nome}</b>{p.texto}</li>)}</ul>
                <a className="seta" href={`/viagens/${v.slug}/`}>{venda(v) ? `Ver a viagem: ${v.dataTexto!.toLowerCase()}` : "Ver destino"}</a>
              </div>
            </article>
          ))}
        </div>
      </section>
      <Chamada />
    </>
  );
}
