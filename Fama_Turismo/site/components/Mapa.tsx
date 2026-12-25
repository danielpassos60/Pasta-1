"use client";
import { useState } from "react";
import dynamic from "next/dynamic";
import { PONTOS } from "@/lib/mapa";
import { Viagem, PONTO_DO_MAPA, brl, venda } from "@/lib/viagens";
import { legenda } from "@/lib/legendas";
import { Foto } from "./Foto";

// O globo só entra no JavaScript da página depois que ela abriu.
const Globo = dynamic(() => import("./Globo").then((m) => m.Globo), { ssr: false, loading: () => <div className="globo" /> });

// O contorno do Brasil (90 KB) é um arquivo SVG separado: fica em cache e não pesa no JavaScript nem no HTML.
export function Mapa({ viagens }: { viagens: Viagem[] }) {
  const [sel, setSel] = useState<string>(viagens[0].slug);
  const [modo, setModo] = useState<"globo" | "mapa">("globo");
  const [sx, sy] = PONTOS.salvador;
  const v = viagens.find((x) => x.slug === sel)!;
  const curva = (x: number, y: number) => {
    const mx = (sx + x) / 2, my = (sy + y) / 2, dx = x - sx, dy = y - sy;
    return `M${sx} ${sy} Q${mx - dy * 0.25} ${my + dx * 0.25} ${x} ${y}`;
  };
  return (
    <div className="mapa">
      <div className="mapa__viz">
      <div className="mapa__abas" role="group" aria-label="Forma de ver os destinos">
        <button type="button" aria-pressed={modo === "globo"} onClick={() => setModo("globo")}>Globo</button>
        <button type="button" aria-pressed={modo === "mapa"} onClick={() => setModo("mapa")}>Mapa</button>
      </div>
      {modo === "globo" ? <Globo viagens={viagens} sel={sel} aoEscolher={setSel} /> :
      <svg viewBox="0 0 600 640" className="mapa__svg" role="group" aria-label="Mapa do Brasil com os destinos da Fama Turismo saindo de Salvador">
        <image href="/img/mapa-brasil.svg" x="0" y="0" width="600" height="640" />
        {viagens.map((x) => {
          const p = PONTOS[PONTO_DO_MAPA[x.slug]]; if (!p) return null;
          return <path key={"l" + x.slug} d={curva(p[0], p[1])} className={`mapa__rota ${x.slug === sel ? "on" : ""} ${x.status}`} />;
        })}
        <g className="mapa__ssa"><circle cx={sx} cy={sy} r="9" /><text x={sx - 14} y={sy + 5} textAnchor="end">Salvador</text></g>
        {viagens.map((x) => {
          const p = PONTOS[PONTO_DO_MAPA[x.slug]]; if (!p) return null;
          return (
            <g key={x.slug} className={`mapa__pin ${x.status} ${x.slug === sel ? "on" : ""}`} transform={`translate(${p[0]} ${p[1]})`}
              onMouseEnter={() => setSel(x.slug)} onClick={() => setSel(x.slug)} tabIndex={0} role="button" aria-label={x.titulo}
              onFocus={() => setSel(x.slug)}>
              <circle r="16" className="mapa__halo" /><circle r="7" />
            </g>
          );
        })}
      </svg>}
      </div>
      <div className="mapa__card">
        <span className="mapa__foto"><Foto src={v.fotos[0]} alt={v.titulo} sizes="(max-width: 1020px) 100vw, 560px" /><span className="legenda">{legenda(v.fotos[0])}</span></span>
        <div>
          <span className={`tag ${v.status}`}>{venda(v) ? "Vendas abertas" : v.status === "disponivel" ? "Próxima data em breve" : "Em breve"}</span>
          <h3>{v.titulo} <small>{v.estado}</small></h3>
          <p>{v.destaque}</p>
          {venda(v)
            ? <a className="btn btn--coral" href={`/viagens/${v.slug}/`}>{v.dataTexto} · R$ {brl(v.precoDesde!)}</a>
            : <a className="btn btn--marinho" href={`/viagens/${v.slug}/`}>Ver destino</a>}
        </div>
        <ul className="mapa__lista">
          {viagens.map((x) => (
            <li key={x.slug}><button type="button" aria-pressed={x.slug === sel} className={`${x.slug === sel ? "on" : ""} ${x.status}`} onClick={() => setSel(x.slug)}>{x.curto}</button></li>
          ))}
        </ul>
      </div>
    </div>
  );
}
