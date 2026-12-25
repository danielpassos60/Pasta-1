import type { Metadata } from "next";
import { Cabeca } from "@/components/Cabeca";
import { Foto } from "@/components/Foto";
import { MalaDesenho } from "@/components/MalaDesenho";
import { Chamada } from "@/components/Chamada";
import { CONTATO } from "@/lib/contato";

export const metadata: Metadata = {
  title: "Sobre a Fama Turismo, agência de Salvador",
  description: "A Fama Turismo organiza excursões e bate-voltas de ônibus saindo de Salvador, com guia local e coordenador em todas as viagens.",
  alternates: { canonical: "/sobre/" },
};

export default function Sobre() {
  return (
    <>
      <Cabeca foto="/fotos/salvador-farol-da-barra.jpg" legenda="Farol da Barra, Salvador" atual="Sobre" titulo="Somos de Salvador e gostamos de estrada" texto="A Fama Turismo organiza excursões e bate-voltas para quem quer viajar em grupo e sem complicação." />
      <section className="secao">
        <div className="wrap duplo">
          <div className="prosa">
            <h2>O jeito Fama de viajar</h2>
            <p>Você escolhe o destino. A gente cuida do ônibus, do embarque, do guia e do grupo. Quando o passeio pede, a hospedagem e o café da manhã também entram no pacote.</p>
            <p>Um coordenador viaja com você do embarque à volta. No destino, quem mostra o caminho é um guia local.</p>
            <p>Antes da compra, você conversa com gente de verdade: o SAC cuida das reservas e o guia responde sobre o roteiro.</p>
          </div>
          <div className="duplo__foto"><Foto src="/fotos/salvador-pelourinho.jpg" alt="Largo do Pelourinho, em Salvador" sizes="(max-width: 900px) 100vw, 560px" /><span className="legenda">Pelourinho, Salvador</span></div>
        </div>
      </section>
      <section className="secao secao--nevoa">
        <div className="wrap duplo duplo--marca">
          <MalaDesenho pct={62} />
          <div className="prosa">
            <h2>Por que uma mala</h2>
            <p>Nossa marca é uma mala com um avião e um rastro pontilhado. Ela lembra o momento em que a viagem começa de verdade: quando você abre a mala e pensa no que vai levar.</p>
            <p>É o que diz o nosso lema: {CONTATO.lema.toLowerCase()}.</p>
            <a className="btn btn--marinho" href="/monte-sua-mala/">Montar minha mala</a>
          </div>
        </div>
      </section>
      <section className="secao">
        <div className="wrap wrap--estreito">
          <h2 className="sub sub--topo">Dados da empresa</h2>
          <dl className="dados">
            <div><dt>Razão social</dt><dd>{CONTATO.razao}</dd></div>
            <div><dt>CNPJ</dt><dd>{CONTATO.cnpj}</dd></div>
            {CONTATO.cadastur && <div><dt>Cadastur</dt><dd>{CONTATO.cadastur}</dd></div>}
            <div><dt>Embarques</dt><dd>Salvador, Bahia</dd></div>
            <div><dt>E-mail</dt><dd><a href={`mailto:${CONTATO.email}`}>{CONTATO.email}</a></dd></div>
          </dl>
        </div>
      </section>
      <Chamada />
    </>
  );
}
