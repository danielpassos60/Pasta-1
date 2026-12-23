import type { Metadata } from "next";
import { Cabeca } from "@/components/Cabeca";
import { Foto } from "@/components/Foto";
import { Icone } from "@/components/Icones";
import { Chamada } from "@/components/Chamada";
import { Malinha } from "@/components/Malinha";
import { CONTATO, waSac } from "@/lib/contato";
import { DIFERENCIAIS } from "@/lib/conteudo";

export const metadata: Metadata = {
  title: "Como funciona: da reserva à volta para casa",
  description: "Veja o passo a passo de uma viagem com a Fama Turismo: reserva pelo WhatsApp, pagamento por Pix, embarque em Salvador, pulseira, guia e coordenador.",
  alternates: { canonical: "/como-funciona/" },
};

const ETAPAS = [
  { quando: "Antes", foto: "/fotos/mapa.jpg", passos: [
    ["Escolha a viagem", "Na página de cada viagem estão a data, o preço, o roteiro e o que está incluso."],
    ["Fale com o SAC", `Escolha quantas pessoas vão e toque em reservar. O pedido chega pronto no WhatsApp ${CONTATO.sac.exibir}.`],
    ["Pague por Pix", `O pagamento é feito para o CNPJ ${CONTATO.cnpj}, em nome da Fama Turismo. O SAC confirma sua vaga e envia o comprovante.`],
    ["Arrume a mala", "Use a lista da página Monte sua mala e marque o que já separou."],
  ] },
  { quando: "Durante", foto: "/fotos/rio-sao-francisco.jpg", passos: [
    ["Chegue ao embarque", "O local e o horário estão na página da viagem e são confirmados pelo coordenador."],
    ["Receba a pulseira", "Ela identifica o grupo e facilita as paradas e os passeios."],
    ["Aproveite com o guia", "O guia local mostra o destino e o coordenador cuida do grupo."],
  ] },
  { quando: "Na volta", foto: "/fotos/salvador-farol-da-barra.jpg", passos: [
    ["Volte com o grupo", "O mesmo coordenador acompanha você até o desembarque em Salvador."],
    ["Escolha a próxima", "Entre na lista de um destino em breve e saiba primeiro quando a venda abrir."],
  ] },
];

export default function ComoFunciona() {
  let n = 0;
  return (
    <>
      <Cabeca foto="/fotos/aviao.jpg" atual="Como funciona" titulo="A experiência começa antes do embarque" texto="Da primeira mensagem até a volta para Salvador, veja o que acontece em cada etapa." />
      {ETAPAS.map((e, k) => (
        <section key={e.quando} className={`etapa ${k % 2 ? "etapa--inv secao--nevoa" : ""}`}>
          <div className="etapa__foto"><Foto src={e.foto} alt="" sizes="(max-width: 900px) 100vw, 50vw" /></div>
          <div className="etapa__txt">
            <h2>{e.quando}</h2>
            <ol className="trilha">{e.passos.map(([t, d]) => <li key={t}><span>{++n}</span><h3>{t}</h3><p>{d}</p></li>)}</ol>
          </div>
        </section>
      ))}
      <section className="secao secao--marinho">
        <div className="wrap">
          <div className="com-malinha com-malinha--base"><div className="titulo titulo--claro"><h2>Em toda viagem da Fama</h2></div><Malinha pose="motorista" tam={210} fala="Todo mundo a bordo?" /></div>
          <div className="dif">{DIFERENCIAIS.map(([i, t, d]) => <div key={t} className="dif__item"><Icone nome={i} a="#fff" b="#E77B59" size={44} /><div><h3>{t}</h3><p>{d}</p></div></div>)}</div>
          <a className="btn btn--coral btn--lg dif__btn" href={waSac("Olá! Quero reservar uma viagem com a Fama Turismo.")} target="_blank" rel="noopener">Reservar com o SAC</a>
        </div>
      </section>
      <Chamada />
    </>
  );
}
