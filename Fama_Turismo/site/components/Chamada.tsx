import { FALAR_COM_GUIA, waSac, waGuia } from "@/lib/contato";
import { Icone } from "./Icones";
import { Malinha } from "./Malinha";
import { Rastro } from "./Rastro";

export function Chamada() {
  return (
    <section className="cta">
      <Rastro cor="#fff" className="cta__rastro" />
      <div className="wrap cta__in">
        <Malinha pose="comemora" tam={210} className="cta__malinha" />
        <div>
          <h2>Bora viajar?</h2>
          <p>Fale com a gente e garanta sua vaga.</p>
        </div>
        <div className="cta__btns">
          <a className="btn btn--marinho btn--lg" href={waSac("Olá! Quero reservar uma viagem com a Fama Turismo.")} target="_blank" rel="noopener"><Icone nome="whatsapp" a="#fff" b="#fff" size={22} />Reservar com o SAC</a>
          <a className="btn btn--branco btn--lg" href={waGuia("Olá! Tenho uma dúvida sobre as viagens.")} target="_blank" rel="noopener">{FALAR_COM_GUIA}</a>
        </div>
      </div>
    </section>
  );
}
