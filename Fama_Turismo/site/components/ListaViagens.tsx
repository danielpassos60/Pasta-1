"use client";
import { useEffect, useState } from "react";
import { INTERESSES, Viagem, venda } from "@/lib/viagens";
import { waSac } from "@/lib/contato";
import { Passagem } from "./Passagem";
import { Destino } from "./Destino";

const FILTROS: [string, (v: Viagem) => boolean][] = [
  ["Todas", () => true],
  ["Vendas abertas", venda],
  ["Bate-volta", (v) => v.tipo === "Bate-volta"],
  ["Bahia", (v) => v.estado === "BA"],
  ["Nordeste", (v) => ["BA", "SE", "AL", "PE", "RN", "CE"].includes(v.estado)],
  ["Outras regiões", (v) => ["GO", "RJ", "ES"].includes(v.estado)],
];

export function ListaViagens({ viagens }: { viagens: Viagem[] }) {
  const [f, setF] = useState(0);
  const [gosto, setGosto] = useState("");
  // O filtro fica no endereço (?gosto=praia): dá para mandar o link para um amigo ou pôr na bio do Instagram.
  useEffect(() => { const g = new URLSearchParams(location.search).get("gosto"); if (g && INTERESSES.some((x) => x.id === g)) setGosto(g); }, []);
  const escolher = (g: string) => {
    setGosto(g);
    const u = new URL(location.href); if (g) u.searchParams.set("gosto", g); else u.searchParams.delete("gosto");
    history.replaceState(null, "", u);
  };
  const doGosto = INTERESSES.find((x) => x.id === gosto);
  const lista = viagens.filter((v) => FILTROS[f][1](v) && (!doGosto || doGosto.slugs.includes(v.slug)));
  const abertas = lista.filter(venda), breve = lista.filter((v) => !venda(v));
  return (
    <div id="lista" className="lista-viagens">
      <div className="filtro">
        <b id="f-gosto">O que você quer viver?</b>
        <div className="filtros" role="group" aria-labelledby="f-gosto">
          <button aria-pressed={!gosto} onClick={() => escolher("")}>Tudo</button>
          {INTERESSES.map((g) => <button key={g.id} aria-pressed={g.id === gosto} onClick={() => escolher(g.id)}>{g.nome}</button>)}
        </div>
      </div>
      <div className="filtro">
        <b id="f-tipo">Tipo e região</b>
        <div className="filtros" role="group" aria-labelledby="f-tipo">
          {FILTROS.map(([n], k) => <button key={n} aria-pressed={k === f} onClick={() => setF(k)}>{n}</button>)}
        </div>
      </div>
      <p className="filtros__n" aria-live="polite">{lista.length} {lista.length === 1 ? "viagem" : "viagens"}</p>
      {abertas.length > 0 && <div className="passagens">{abertas.map((v) => <Passagem key={v.slug} v={v} />)}</div>}
      {breve.length > 0 && <><h2 className="sub">Em breve, com data e preço a confirmar</h2><div className="mosaico mosaico--igual">{breve.map((v) => <Destino key={v.slug} v={v} />)}</div></>}
      {lista.length === 0 && (
        <div className="aviso">
          <h2>Ainda não temos essa combinação</h2>
          <p>Conte para o SAC o que você procura. Os pedidos ajudam a escolher os próximos destinos da Fama.</p>
          <div className="cta__btns">
            <a className="btn btn--coral" href={waSac("Olá! Não achei no site a viagem que eu queria. Procuro: ")} target="_blank" rel="noopener">Contar o que procuro</a>
            <button className="btn btn--linha" onClick={() => { setF(0); escolher(""); }}>Ver todas as viagens</button>
          </div>
        </div>
      )}
    </div>
  );
}
