import type { Metadata } from "next";
import { Cabeca } from "@/components/Cabeca";
import { ListaViagens } from "@/components/ListaViagens";
import { Agenda } from "@/components/Agenda";
import { Chamada } from "@/components/Chamada";
import { VIAGENS, disponiveis } from "@/lib/viagens";

export const metadata: Metadata = {
  title: "Viagens saindo de Salvador: agenda, datas e preços",
  description: "Todas as excursões e bate-voltas da Fama Turismo saindo de Salvador, com datas, preços, tipo de ônibus e o que está incluso.",
  alternates: { canonical: "/viagens/" },
};

export default function Viagens() {
  return (
    <>
      <Cabeca foto="/fotos/maceio-pajucara.jpg" legenda="Pajuçara, Maceió" atual="Viagens" titulo="Escolha sua próxima viagem" texto="Todas saem de Salvador, com guia local e coordenador no grupo." />
      <section className="secao secao--curta"><div className="wrap"><h2 className="sub sub--topo">Agenda 2027</h2><Agenda viagens={disponiveis()} /></div></section>
      <section className="secao secao--colada"><div className="wrap"><ListaViagens viagens={VIAGENS} /></div></section>
      <Chamada />
    </>
  );
}
