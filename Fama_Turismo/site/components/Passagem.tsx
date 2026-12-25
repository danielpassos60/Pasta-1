import { Viagem, brl } from "@/lib/viagens";
import { legenda } from "@/lib/legendas";
import { Foto } from "./Foto";
import { Icone, NOMES } from "./Icones";
import { Contagem } from "./Contagem";
import { AteSair } from "./Prazo";

// Viagem em formato de passagem: foto, dados do embarque e canhoto com o preço.
export function Passagem({ v }: { v: Viagem }) {
  return (
    <AteSair data={v.dataIda}><a className="passagem" href={`/viagens/${v.slug}/`}>
      <div className="passagem__foto">
        <Foto src={v.fotos[0]} alt={v.titulo} sizes="(max-width: 900px) 100vw, 420px" />
        {v.selo && <span className="selo">{v.selo}</span>}
        <span className="legenda">{legenda(v.fotos[0])}</span>
      </div>
      <div className="passagem__meio">
        <span className="passagem__rota">Salvador <i /> {v.curto}, {v.estado}</span>
        <h3>{v.titulo}</h3>
        <p>{v.destaque}</p>
        <dl>
          <div><dt>Data</dt><dd>{v.dataTexto}</dd></div>
          <div><dt>Tipo</dt><dd>{v.tipo}</dd></div>
          <div><dt>Ônibus</dt><dd>{v.transporte?.replace("Ônibus ", "").replace(" com ar-condicionado", "")}</dd></div>
        </dl>
        <div className="passagem__inc">{v.icones?.map((i) => <span key={i}><Icone nome={i} size={22} />{NOMES[i]}</span>)}</div>
      </div>
      <div className="passagem__canhoto">
        <Contagem data={v.dataIda!} />
        {v.vagas ? <span className="passagem__vagas">{v.vagas === 1 ? "Resta 1 lugar" : `Restam ${v.vagas} lugares`}</span> : null}
        <div className="preco preco--g"><small>{v.precoRotulo}</small><div><sup>R$</sup><b>{brl(v.precoDesde!)}</b></div></div>
        <span className="btn btn--coral">Ver viagem</span>
      </div>
    </a></AteSair>
  );
}
