"use client";
import { useState } from "react";
import { Viagem, brl } from "@/lib/viagens";
import { CONTATO, waSac, waGuia } from "@/lib/contato";
import { Icone } from "./Icones";

export function Reserva({ v }: { v: Viagem }) {
  const ops = v.opcoes ?? [];
  const [qtd, setQtd] = useState<number[]>(ops.map((_, k) => (k === 0 ? 1 : 0)));
  const total = ops.reduce((s, o, k) => s + o.preco * qtd[k], 0);
  const mudar = (k: number, d: number) => setQtd((q) => q.map((x, j) => (j === k ? Math.max(0, Math.min(20, x + d)) : x)));
  const itens = ops.map((o, k) => (qtd[k] ? `${qtd[k]}x ${o.nome} (R$ ${brl(o.preco)})` : "")).filter(Boolean).join(", ");
  const msg = `Olá! Quero reservar a viagem *${v.titulo}* (${v.dataTexto}).\n${itens}\nTotal: R$ ${brl(total)}.\nPode me passar as instruções?`;
  return (
    <aside className="reserva" id="reservar">
      <div className="reserva__topo">
        <small>A partir de</small>
        <div className="preco preco--g"><sup>R$</sup><b>{brl(v.precoDesde!)}</b><sup>,00</sup></div>
        <span>{v.precoRotulo}</span>
      </div>
      <div className="reserva__linhas">
        <div><Icone nome="data" size={22} /><span><b>{v.dataTexto}</b>{v.saida && <small>{v.saida}</small>}</span></div>
        <div><Icone nome="embarque" size={22} /><span><b>Embarque</b><small>{v.embarque}</small></span></div>
        <div><Icone nome="onibus" size={22} /><span><b>Transporte</b><small>{v.transporte}</small></span></div>
      </div>
      <div className="reserva__ops">
        {ops.map((o, k) => (
          <div key={o.nome} className="op">
            <span><b>{o.nome}</b><small>R$ {brl(o.preco)}{o.detalhe ? ` · ${o.detalhe}` : ""}</small></span>
            <div className="qtd">
              <button onClick={() => mudar(k, -1)} aria-label={`Menos ${o.nome}`}>−</button>
              <output aria-live="polite">{qtd[k]}</output>
              <button onClick={() => mudar(k, 1)} aria-label={`Mais ${o.nome}`}>+</button>
            </div>
          </div>
        ))}
      </div>
      <div className="reserva__total"><span>Total</span><b>R$ {brl(total)},00</b></div>
      {v.reserva && <p className="reserva__nota">{v.reserva}</p>}
      <a className={`btn btn--coral btn--lg btn--full ${total ? "" : "btn--off"}`} data-reserva={v.titulo} data-valor={total} href={total ? waSac(msg) : undefined} target="_blank" rel="noopener">
        <Icone nome="whatsapp" a="#fff" b="#fff" size={22} />Reservar pelo WhatsApp
      </a>
      <a className="btn btn--linha btn--full" href={waGuia(`Olá! Tenho uma dúvida sobre a viagem *${v.titulo}* (${v.dataTexto}).`)} target="_blank" rel="noopener">
        Tirar dúvidas com o guia
      </a>
      <p className="reserva__pix">Pagamento por Pix para o CNPJ <b>{CONTATO.cnpj}</b>. O SAC confirma sua vaga e envia o comprovante. Pagamento online com cartão em breve.</p>
    </aside>
  );
}
