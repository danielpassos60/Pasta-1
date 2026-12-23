import type { Metadata } from "next";
import { Cabeca } from "@/components/Cabeca";
import { Chamada } from "@/components/Chamada";
import { Malinha } from "@/components/Malinha";
import { DUVIDAS } from "@/lib/conteudo";
import { ld, jsonLdFaq } from "@/lib/seo";

export const metadata: Metadata = {
  title: "Dúvidas frequentes sobre reservas e viagens",
  description: "Como reservar, formas de pagamento, embarque em Salvador, documentos, crianças e atendimento da Fama Turismo.",
  alternates: { canonical: "/duvidas/" },
};

export default function Duvidas() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdFaq(DUVIDAS.flatMap((d) => d.itens)))} />
      <Cabeca foto="/fotos/passarela.jpg" atual="Dúvidas" titulo="Dúvidas antes de viajar" texto="As perguntas que mais chegam para a gente, com respostas diretas." />
      <section className="secao">
        <div className="wrap temas">
          <Malinha pose="aponta" tam={210} className="malinha--lado" fala="Toque na pergunta para ver a resposta." />
          {DUVIDAS.map((d) => (
            <div key={d.tema} className="tema"><h2>{d.tema}</h2><div className="faq">{d.itens.map(([p, r]) => <details key={p}><summary>{p}</summary><p>{r}</p></details>)}</div></div>
          ))}
          <p className="via__guia">Sua dúvida é sobre o destino? <a href="/pergunte-ao-chatgpt/">Monte uma pergunta para o ChatGPT</a></p>
        </div>
      </section>
      <Chamada />
    </>
  );
}
