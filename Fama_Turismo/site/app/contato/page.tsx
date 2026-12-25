import type { Metadata } from "next";
import { Cabeca } from "@/components/Cabeca";
import { FormContato } from "@/components/FormContato";
import { Icone } from "@/components/Icones";
import { CONTATO, GUIA_NO_SITE, waSac, waGuia } from "@/lib/contato";

export const metadata: Metadata = {
  title: GUIA_NO_SITE ? "Contato: WhatsApp do SAC e do guia" : "Contato: WhatsApp do SAC",
  description: `Fale com a Fama Turismo: SAC ${CONTATO.sac.exibir} para reservas${GUIA_NO_SITE ? `, guia ${CONTATO.guia.exibir} para dúvidas` : " e dúvidas"} e e-mail ${CONTATO.email}.`,
  alternates: { canonical: "/contato/" },
};

export default function Contato() {
  return (
    <>
      <Cabeca foto="/fotos/salvador-itapua.jpg" legenda="Farol de Itapuã, Salvador" atual="Contato" titulo="Fale com a Fama" texto={GUIA_NO_SITE ? "Reservas com o SAC, dúvidas de roteiro com o guia. Sempre pelo WhatsApp." : "Reservas e dúvidas com o SAC, pelo WhatsApp."} />
      <section className="secao">
        <div className="wrap duplo duplo--contato">
          <div className="canais">
            <a href={waSac("Olá! Vim pelo site da Fama Turismo.")} target="_blank" rel="noopener"><Icone nome="whatsapp" size={40} /><span><b>SAC {CONTATO.sac.exibir}</b>Compras, reservas e pagamento</span></a>
            {GUIA_NO_SITE && <a href={waGuia("Olá! Tenho uma dúvida sobre uma viagem.")} target="_blank" rel="noopener"><Icone nome="guia" size={40} /><span><b>Guia {CONTATO.guia.exibir}</b>Dúvidas sobre roteiro e destino</span></a>}
            <a href={`mailto:${CONTATO.email}`}><Icone nome="email" size={40} /><span><b>{CONTATO.email.split("@")[0]}@<wbr />{CONTATO.email.split("@")[1]}</b>Documentos e outros assuntos</span></a>
            <a href={CONTATO.instagram.url} target="_blank" rel="noopener"><Icone nome="instagram" size={40} /><span><b>{CONTATO.instagram.usuario}</b>Novas datas, fotos e bastidores no Instagram</span></a>
          </div>
          <div><h2 className="sub sub--topo">Escreva sua mensagem</h2><FormContato /></div>
        </div>
      </section>
    </>
  );
}
