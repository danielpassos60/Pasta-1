import { Viagem } from "@/lib/viagens";
import { waSac } from "@/lib/contato";
import { legenda } from "@/lib/legendas";
import { Foto } from "./Foto";
import { Icone } from "./Icones";

// Destino em breve: a foto inteira leva à página do destino; o botão avisa o SAC.
export function Destino({ v, sizes = "(max-width: 720px) 100vw, 600px" }: { v: Viagem; sizes?: string }) {
  return (
    <article className="dest">
      <Foto src={v.fotos[0]} alt={v.titulo} sizes={sizes} />
      <div className="dest__txt">
        <h3><a href={`/viagens/${v.slug}/`}>{v.curto}</a> <small>{v.estado}</small></h3>
        <p>{v.destaque}</p>
        <a className="dest__aviso" href={waSac(`Olá! Quero ser avisado quando abrir a viagem para *${v.titulo}*.`)} target="_blank" rel="noopener"><Icone nome="whatsapp" a="#fff" b="#fff" size={18} />Quero ser avisado</a>
      </div>
      <span className="legenda">{legenda(v.fotos[0])}</span>
    </article>
  );
}
