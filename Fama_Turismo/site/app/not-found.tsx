import type { Metadata } from "next";
import { Malinha } from "@/components/Malinha";

export const metadata: Metadata = { title: "Página não encontrada", robots: { index: false } };

export default function NaoEncontrada() {
  return (
    <section className="mala__pag perdida">
      <div className="wrap perdida__in">
        <Malinha pose="dorme" tam={300} prioridade />
        <div className="mala__topo">
          <h1>Esta página saiu de viagem</h1>
          <p>O endereço mudou ou foi digitado errado. A Malinha cochilou esperando.</p>
          <div className="cta__btns"><a className="btn btn--coral btn--lg" href="/viagens/">Ver as viagens</a><a className="btn btn--linha btn--lg" href="/">Ir para o início</a></div>
        </div>
      </div>
    </section>
  );
}
