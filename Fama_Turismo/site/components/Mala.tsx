"use client";
import { useEffect, useState } from "react";
import { Viagem } from "@/lib/viagens";
import { malaDaViagem } from "@/lib/mala";
import { Malinha } from "./Malinha";
import { MalaDesenho } from "./MalaDesenho";

const CHAVE = "fama-mala";
export function Mala({ viagens }: { viagens: Viagem[] }) {
  const [slug, setSlug] = useState(viagens[0].slug);
  const [feitos, setFeitos] = useState<string[]>([]);
  const [pronto, setPronto] = useState(false);
  useEffect(() => {
    try {
      const s = JSON.parse(localStorage.getItem(CHAVE) || "null");
      if (s && viagens.some((v) => v.slug === s.slug)) { setSlug(s.slug); setFeitos(s.feitos || []); }
    } catch {}
    setPronto(true);
  }, [viagens]);
  useEffect(() => { if (pronto) try { localStorage.setItem(CHAVE, JSON.stringify({ slug, feitos })); } catch {} }, [slug, feitos, pronto]);
  const grupos = malaDaViagem(slug), v = viagens.find((x) => x.slug === slug)!;
  const todos = grupos.flatMap((g) => g.itens), n = todos.filter((i) => feitos.includes(i)).length, pct = Math.round((n / todos.length) * 100);
  const marca = (i: string) => setFeitos((f) => (f.includes(i) ? f.filter((x) => x !== i) : [...f, i]));
  const lista = `Minha mala para *${v.titulo}* (${v.dataTexto})\n` + grupos.map((g) => `\n*${g.nome}*\n` + g.itens.map((i) => `${feitos.includes(i) ? "✅" : "⬜"} ${i}`).join("\n")).join("\n");
  return (
    <div className="mala">
      <div className="mala__lado">
        <MalaDesenho pct={pct} />
        {n === todos.length && <Malinha pose="comemora" tam={170} className="mala__festa" fala="Você conseguiu!" />}
        <p className="mala__status" aria-live="polite"><b>{n === todos.length ? "Mala pronta!" : `${n} de ${todos.length} itens`}</b>{n === todos.length ? "Agora é só embarcar." : "A lista fica salva neste aparelho."}</p>
        <div className="mala__acoes">
          <a className="btn btn--coral" href={`https://wa.me/?text=${encodeURIComponent(lista)}`} target="_blank" rel="noopener">Enviar para o meu WhatsApp</a>
          <button className="btn btn--linha" onClick={() => window.print()}>Imprimir</button>
          <button className="mala__zera" onClick={() => setFeitos([])}>Recomeçar a lista</button>
        </div>
      </div>
      <div>
        <div className="filtros" role="group" aria-label="Escolha a viagem">
          {viagens.map((x) => <button key={x.slug} aria-pressed={x.slug === slug} onClick={() => setSlug(x.slug)}>{x.curto}</button>)}
        </div>
        {grupos.map((g) => (
          <fieldset key={g.nome} className="mala__grupo">
            <legend>{g.nome}</legend>
            {g.itens.map((i) => <label key={i}><input type="checkbox" checked={feitos.includes(i)} onChange={() => marca(i)} /><span>{i}</span></label>)}
          </fieldset>
        ))}
      </div>
    </div>
  );
}
