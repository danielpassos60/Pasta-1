import { Viagem, brl } from "@/lib/viagens";
import { Icone, NOMES } from "./Icones";
import { Foto } from "./Foto";

const dataCurta = (v: Viagem) => {
  if (!v.dataIda) return "";
  const f = (s: string) => { const [, m, d] = s.split("-"); return `${d}/${m}`; };
  return v.dataIda === v.dataVolta ? f(v.dataIda) + "/" + v.dataIda.slice(0, 4) : `${f(v.dataIda)} a ${f(v.dataVolta!)}`;
};

export function CardViagem({ v }: { v: Viagem }) {
  return (
    <a className="card" href={`/viagens/${v.slug}`}>
      <div className="card__foto">
        <Foto src={v.fotos[0]} alt={v.titulo} sizes="(max-width: 720px) 100vw, 400px" />
        {v.selo && <span className="selo">{v.selo}</span>}
        <span className="card__tipo">{v.tipo} · {v.estado}</span>
      </div>
      <div className="card__corpo">
        <span className="fita"><Icone nome="data" a="#fff" b="#E77B59" size={18} />{dataCurta(v)}</span>
        <h3>{v.titulo}</h3>
        <p>{v.destaque}</p>
        <div className="card__inc">
          {v.icones?.map((i) => <span key={i} title={NOMES[i]}><Icone nome={i} size={26} /><small>{NOMES[i]}</small></span>)}
        </div>
        <div className="card__rodape">
          <div className="preco">
            <small>{v.precoRotulo}</small>
            <div><sup>R$</sup><b>{brl(v.precoDesde!)}</b><sup>,00</sup></div>
          </div>
          <span className="btn btn--marinho">Ver viagem</span>
        </div>
      </div>
    </a>
  );
}

export function CardEmBreve({ v, wa }: { v: Viagem; wa: string }) {
  return (
    <div className="eb">
      <Foto src={v.fotos[0]} alt={v.titulo} sizes="(max-width: 720px) 100vw, 300px" />
      <div className="eb__grad" />
      <div className="eb__txt">
        <span className="eb__estado">{v.estado}</span>
        <h3>{v.titulo}</h3>
        <p>{v.destaque}</p>
        <a className="btn btn--branco btn--sm" href={wa} target="_blank" rel="noopener">
          <Icone nome="whatsapp" a="#142A43" b="#E77B59" size={18} />Quero ser avisado
        </a>
      </div>
    </div>
  );
}
