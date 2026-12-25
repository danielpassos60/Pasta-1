import type { Metadata } from "next";
import { Perguntar } from "@/components/Perguntar";
import { CONTATO, GUIA_NO_SITE, waSac, waGuia } from "@/lib/contato";
import { Malinha } from "@/components/Malinha";
import { VIAGENS } from "@/lib/viagens";

export const metadata: Metadata = {
  title: "Pergunte ao ChatGPT sobre a sua viagem",
  description: "Escolha o destino e a dúvida. O site monta a pergunta pronta sobre passeios, comida, clima, gastos e história para você pesquisar no ChatGPT.",
  alternates: { canonical: "/pergunte-ao-chatgpt/" },
};

export default function PergunteAoChatGPT() {
  return (
    <section className="mala__pag">
      <div className="wrap">
        <div className="com-malinha"><div className="mala__topo perg__topo"><h1>Pergunte ao ChatGPT</h1><p>Escolha a viagem e a dúvida. A pergunta sai pronta, com os dados do seu passeio.</p></div><Malinha pose="pensa" tam={220} prioridade fala="O que você quer saber?" /></div>
        <Perguntar viagens={VIAGENS} />
        <div className="perg__aviso">
          <h2>Vale lembrar</h2>
          <p>O ChatGPT pode errar. Data, preço e vagas da viagem valem como estão no site da Fama. Na dúvida, <a href={waSac("Olá! Quero confirmar uma informação sobre uma viagem.")} target="_blank" rel="noopener">fale com o SAC</a>, {CONTATO.sac.exibir}{GUIA_NO_SITE && <>, ou <a href={waGuia("Olá! Tenho uma dúvida sobre uma viagem.")} target="_blank" rel="noopener">com o guia</a>, {CONTATO.guia.exibir}</>}.</p>
          <p>O ChatGPT é um serviço da OpenAI, sem ligação com a Fama Turismo. A pergunta só vai para lá quando você toca em Abrir no ChatGPT.</p>
        </div>
      </div>
    </section>
  );
}
