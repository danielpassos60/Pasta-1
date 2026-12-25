"use client";
import { useEffect, useRef, useState } from "react";
import { Viagem, brl } from "@/lib/viagens";
import { Icone } from "./Icones";
import { legenda } from "@/lib/legendas";
import { Foto } from "./Foto";
import { Contagem } from "./Contagem";
import { Cabeca } from "./Cabeca";

// Sem nenhuma viagem à venda, a página inicial continua de pé e convida para a próxima data.
export const SemViagens = () => <Cabeca foto="/fotos/trancoso-aerea.jpg" legenda="Trancoso, Porto Seguro" atual="Fama Turismo" titulo="Novas datas em breve" texto="Estamos fechando as próximas viagens saindo de Salvador. Escolha um destino e peça para ser avisado primeiro." />;

export function Carrossel({ viagens: todas }: { viagens: Viagem[] }) {
  const [viagens, setViagens] = useState(todas);
  useEffect(() => { const hoje = new Date().toLocaleDateString("en-CA", { timeZone: "America/Bahia" }); if (todas.some((v) => v.dataIda! < hoje)) { setViagens(todas.filter((v) => v.dataIda! >= hoje)); setI(0); } }, [todas]);
  const [i, setI] = useState(0);
  const [pausa, setPausa] = useState(false);
  const parou = useRef(false); // quem escolheu uma viagem, ou pediu menos movimento no aparelho, não vê a foto trocar sozinha
  const ir = (k: number) => { parou.current = true; setI(k); };
  const n = viagens.length;
  // Só a 1ª foto carrega com prioridade; as outras entram depois que a página abriu (LCP mais rápido).
  const [demais, setDemais] = useState(false);
  useEffect(() => {
    const f = () => setDemais(true);
    if (document.readyState === "complete") { const t = setTimeout(f, 300); return () => clearTimeout(t); }
    window.addEventListener("load", f, { once: true });
    return () => window.removeEventListener("load", f);
  }, []);
  useEffect(() => {
    if (pausa || parou.current || n < 2 || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const t = setTimeout(() => setI((x) => (x + 1) % n), 6500);
    return () => clearTimeout(t);
  }, [i, pausa, n]);
  if (!n) return <SemViagens />;
  return (
    <section className="topo hero" onMouseEnter={() => setPausa(true)} onMouseLeave={() => setPausa(false)} onFocus={() => setPausa(true)} onBlur={() => setPausa(false)} aria-label="Próximas viagens" aria-roledescription="carrossel">
      {viagens.map((v, k) => (
        <div key={v.slug} className={`hero__slide ${k === i ? "on" : ""}`} aria-hidden={k !== i}>
          {(k === 0 || demais || k === i) && <Foto src={v.fotos[0]} alt="" className="hero__img" prioridade={k === 0} />}
          <div className="hero__grad" />
          <div className="wrap hero__in">
            <div className="hero__txt">
              <span className="hero__kick">{v.tipo} · {v.estado}</span>
              {k === 0 ? <h1 className="hero__h">{v.titulo}</h1> : <h2 className="hero__h">{v.titulo}</h2>}
              <p>{v.destaque}</p>
            </div>
            <div className="bilhete">
              <div className="bilhete__corpo">
                <div className="bilhete__rota"><b>Salvador</b><i /><b>{v.curto}</b></div>
                <span><Icone nome="data" size={24} />{v.dataTexto}</span>
                <span><Icone nome="embarque" size={24} />Saindo de Salvador</span>
              </div>
              <div className="bilhete__canhoto">
                <div className="hero__preco"><small>{v.precoRotulo}</small><span>R$ <b>{brl(v.precoDesde!)}</b></span></div>
                <Contagem data={v.dataIda!} />
                <a className="btn btn--coral btn--lg btn--full" href={`/viagens/${v.slug}/`} tabIndex={k === i ? 0 : -1}>Ver viagem e reservar</a>
              </div>
            </div>
          </div>
        </div>
      ))}
      <div className="hero__nav wrap">
        <button aria-label="Anterior" onClick={() => ir((i - 1 + n) % n)}>‹</button>
        {viagens.map((v, k) => (
          <button key={v.slug} className={`hero__dot ${k === i ? "on" : ""}`} aria-label={v.curto} onClick={() => ir(k)}>
            {demais && <Foto src={v.fotos[0]} alt="" sizes="96px" />}
            <span>{v.curto}</span>
          </button>
        ))}
        <button aria-label="Próxima" onClick={() => ir((i + 1) % n)}>›</button>
      </div>
      <span className="legenda">{legenda(viagens[i].fotos[0])}</span>
    </section>
  );
}
