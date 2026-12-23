"use client";
import { useEffect, useRef, useState } from "react";
import { Viagem } from "@/lib/viagens";
import { COMPANHIAS, TEMAS, linkChatGPT, montaPergunta } from "@/lib/perguntas";

export function Perguntar({ viagens }: { viagens: Viagem[] }) {
  const [slug, setSlug] = useState(viagens[0].slug);
  const [tema, setTema] = useState(TEMAS[0].id);
  const [com, setCom] = useState("");
  const [editado, setEditado] = useState<string | null>(null);
  const [nota, setNota] = useState("");
  const campo = useRef<HTMLTextAreaElement>(null);
  useEffect(() => {
    const s = new URLSearchParams(window.location.search).get("viagem");
    if (s && viagens.some((v) => v.slug === s)) setSlug(s);
  }, [viagens]);
  const v = viagens.find((x) => x.slug === slug)!, texto = editado ?? montaPergunta(v, tema, com);
  const muda = (f: () => void) => { f(); setEditado(null); setNota(""); };
  const copiar = async () => {
    try { await navigator.clipboard.writeText(texto); setNota("Pergunta copiada. Agora é só colar no ChatGPT."); }
    catch { campo.current?.focus(); campo.current?.select(); setNota("Texto selecionado. Toque em Copiar no menu do aparelho."); }
  };
  return (
    <div className="perg">
      <div>
        <h2 id="p-viagem">Para onde você vai?</h2>
        <div className="filtros" role="group" aria-labelledby="p-viagem">{viagens.map((x) => <button type="button" key={x.slug} aria-pressed={x.slug === slug} onClick={() => muda(() => setSlug(x.slug))}>{x.curto}</button>)}</div>
        <h2 id="p-tema">O que você quer saber?</h2>
        <div className="filtros" role="group" aria-labelledby="p-tema">{TEMAS.map((t) => <button type="button" key={t.id} aria-pressed={t.id === tema} onClick={() => muda(() => setTema(t.id))}>{t.nome}</button>)}</div>
        <h2 id="p-com">Com quem você vai? <small>Se quiser contar</small></h2>
        <div className="filtros" role="group" aria-labelledby="p-com">{COMPANHIAS.map(([n]) => <button type="button" key={n} aria-pressed={n === com} onClick={() => muda(() => setCom(n === com ? "" : n))}>{n}</button>)}</div>
      </div>
      <div className="perg__cx">
        <label htmlFor="pergunta">Sua pergunta</label>
        <textarea id="pergunta" ref={campo} value={texto} rows={15} maxLength={3000} onChange={(e) => { setEditado(e.target.value); setNota(""); }} aria-describedby="p-dica" />
        <p id="p-dica">O ChatGPT abre com a pergunta escrita: é só tocar em enviar. Se não aparecer, copie e cole. Você pode mudar o texto antes. Não coloque CPF, senha nem dados de pagamento.</p>
        <div className="perg__acoes">
          <a className="btn btn--coral btn--lg" href={linkChatGPT(texto)} target="_blank" rel="noopener noreferrer">Abrir no ChatGPT</a>
          <button type="button" className="btn btn--linha btn--lg" onClick={copiar}>Copiar pergunta</button>
        </div>
        <p className="perg__ok" role="status">{nota}</p>
      </div>
    </div>
  );
}
