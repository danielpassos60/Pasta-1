import type { Metadata } from "next";
import { GUIAS } from "@/lib/guias";
import { Foto } from "@/components/Foto";

export const metadata: Metadata = {
  title: "Guias de viagem saindo de Salvador",
  description: "Guias dos destinos das excursões da Fama Turismo saindo de Salvador: Cânions do Xingó, Praia do Saco, Porto Seguro e Arraial d'Ajuda.",
  alternates: { canonical: "/guias/" },
};

export default function Guias() {
  return (
    <section className="secao">
      <div className="wrap">
        <div className="titulo"><span className="kicker">Guias de viagem</span><h1>Para onde ir saindo de Salvador</h1><p>Dicas, roteiros e respostas para as dúvidas mais comuns sobre cada destino.</p></div>
        <div className="grade">
          {GUIAS.map((g) => (
            <a key={g.slug} className="card" href={`/guias/${g.slug}/`}>
              <div className="card__foto"><Foto src={g.foto} alt={g.titulo} sizes="(max-width: 720px) 100vw, 400px" /></div>
              <div className="card__corpo"><h2 className="card__h">{g.titulo}</h2><p>{g.resumo}</p></div>
            </a>
          ))}
        </div>
      </div>
    </section>
  );
}
