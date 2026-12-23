import type { Metadata } from "next";
import { Mala } from "@/components/Mala";
import { disponiveis } from "@/lib/viagens";

export const metadata: Metadata = {
  title: "Monte sua mala: lista do que levar na viagem",
  description: "Escolha sua viagem, marque o que já separou e envie a lista para o seu WhatsApp. O que levar para o Xingó, Porto Seguro e Praia do Saco.",
  alternates: { canonical: "/monte-sua-mala/" },
};

export default function MonteSuaMala() {
  return (
    <section className="mala__pag">
      <div className="wrap">
        <div className="mala__topo"><h1>Monte sua mala</h1><p>Escolha a viagem e marque o que já separou. A mala enche junto.</p></div>
        <Mala viagens={disponiveis()} />
      </div>
    </section>
  );
}
