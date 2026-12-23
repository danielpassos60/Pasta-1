"use client";
import { useEffect, useState } from "react";
import { Viagem, brl } from "@/lib/viagens";
import { Icone } from "./Icones";
import { legenda } from "@/lib/legendas";
import { Foto } from "./Foto";
import { Contagem } from "./Contagem";

export function Carrossel({ viagens }: { viagens: Viagem[] }) {
  const [i, setI] = useState(0);
  const [pausa, setPausa] = useState(false);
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
    if (pausa) return;
    const t = setTimeout(() => setI((x) => (x + 1) % n), 6500);
    return () => clearTimeout(t);
  }, [i, pausa, n]);
  return (
    <section className="topo hero" onMouseEnter={() => setPausa(true)} onMouseLeave={() => setPausa(false)} aria-roledescription="carrossel">
      {viagens.map((v, k) => (
        <div key={v.slug} className={`hero__slide ${k === i ? "on" : ""}`} aria-hidden={k !== i}>
          {(k === 0 || demais || k === i) && <Foto src={v.fotos[0]} alt="" className="hero__img" prioridade={k === 0} />}
          <div className="hero__grad" />
          <div className="wrap hero__in">
            <div className="hero__txt">
              <span className="hero__kick">{v.tipo} · {v.estado}</span>
              <h1>{v.titulo}</h1>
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
        <button aria-label="Anterior" onClick={() => setI((i - 1 + n) % n)}>‹</button>
        {viagens.map((v, k) => (
          <button key={v.slug} className={`hero__dot ${k === i ? "on" : ""}`} aria-label={v.curto} onClick={() => setI(k)}>
            {demais && <Foto src={v.fotos[0]} alt="" sizes="96px" />}
            <span>{v.curto}</span>
          </button>
        ))}
        <button aria-label="Próxima" onClick={() => setI((i + 1) % n)}>›</button>
      </div>
      <span className="legenda">{legenda(viagens[i].fotos[0])}</span>
    </section>
  );
}
