"use client";
import { useState } from "react";
import { Viagem } from "@/lib/viagens";
import { Passagem } from "./Passagem";
import { Destino } from "./Destino";

const FILTROS: [string, (v: Viagem) => boolean][] = [
  ["Todas", () => true],
  ["Vendas abertas", (v) => v.status === "disponivel"],
  ["Bate-volta", (v) => v.tipo === "Bate-volta"],
  ["Bahia", (v) => v.estado === "BA"],
  ["Nordeste", (v) => ["BA", "SE", "AL", "PE", "RN", "CE"].includes(v.estado)],
  ["Outras regiões", (v) => ["GO", "RJ", "ES"].includes(v.estado)],
];

export function ListaViagens({ viagens }: { viagens: Viagem[] }) {
  const [f, setF] = useState(0);
  const lista = viagens.filter(FILTROS[f][1]);
  const abertas = lista.filter((v) => v.status === "disponivel"), breve = lista.filter((v) => v.status !== "disponivel");
  return (
    <>
      <div className="filtros" role="group" aria-label="Filtrar viagens">
        {FILTROS.map(([n], k) => <button key={n} aria-pressed={k === f} onClick={() => setF(k)}>{n}</button>)}
      </div>
      <p className="filtros__n" aria-live="polite">{lista.length} {lista.length === 1 ? "viagem" : "viagens"}</p>
      {abertas.length > 0 && <div className="passagens">{abertas.map((v) => <Passagem key={v.slug} v={v} />)}</div>}
      {breve.length > 0 && <><h2 className="sub">Em breve, com data e preço a confirmar</h2><div className="mosaico mosaico--igual">{breve.map((v) => <Destino key={v.slug} v={v} />)}</div></>}
    </>
  );
}
