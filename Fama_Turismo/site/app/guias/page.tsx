import type { Metadata } from "next";
import { GUIAS } from "@/lib/guias";
import { Foto } from "@/components/Foto";
import { Cabeca } from "@/components/Cabeca";
import { Chamada } from "@/components/Chamada";

export const metadata: Metadata = {
  title: "Guias de viagem saindo de Salvador",
  description: "Guias dos destinos das excursões da Fama Turismo saindo de Salvador: Cânions do Xingó, Praia do Saco, Porto Seguro e Arraial d'Ajuda.",
  alternates: { canonical: "/guias/" },
};

export default function Guias() {
  return (
    <>
      <Cabeca foto="/fotos/trancoso-aerea.jpg" legenda="Trancoso, Porto Seguro" atual="Guias de viagem" titulo="Para onde ir saindo de Salvador" texto="Dicas, roteiros e respostas para as dúvidas mais comuns sobre cada destino." />
      <section className="secao">
        <div className="wrap leituras">
          {GUIAS.map((g) => <a key={g.slug} href={`/guias/${g.slug}/`}><Foto src={g.foto} alt="" sizes="(max-width: 720px) 100vw, 400px" /><h2>{g.titulo}</h2><p>{g.resumo}</p></a>)}
        </div>
      </section>
      <Chamada />
    </>
  );
}
