"use client";
import { useState } from "react";
import { Viagem, brl } from "@/lib/viagens";
import { CONTATO, GUIA_NO_SITE, waSac, waGuia, waAmigos } from "@/lib/contato";
import { RODOVIARIA } from "@/lib/conteudo";
import { SITE_CURTO, agendaICS } from "@/lib/agenda";
import { Icone } from "./Icones";
import { useJaFoi } from "./Prazo";

export function Reserva({ v }: { v: Viagem }) {
  const ops = v.opcoes ?? [];
  const [qtd, setQtd] = useState<number[]>(ops.map((_, k) => (k === 0 ? 1 : 0)));
  const jaFoi = useJaFoi(v.dataIda);
  const total = ops.reduce((s, o, k) => s + o.preco * qtd[k], 0);
  const pessoas = ops.reduce((s, o, k) => s + (o.pessoas ?? 1) * qtd[k], 0);
  const sinal = v.sinal ? pessoas * v.sinal : 0;
  const mudar = (k: number, d: number) => setQtd((q) => q.map((x, j) => (j === k ? Math.max(0, Math.min(20, x + d)) : x)));
  // Quem escolhe 2 individuais paga mais que uma Casadinha: o site avisa e troca.
  const par = ops.findIndex((o) => (o.pessoas ?? 1) > 1), porPar = par > 0 ? ops[par].pessoas! : 0;
  const trocas = porPar ? Math.floor(qtd[0] / porPar) : 0, economia = trocas * (porPar * ops[0].preco - (ops[par]?.preco ?? 0));
  const trocar = () => setQtd((q) => q.map((x, j) => (j === 0 ? x - trocas * porPar : j === par ? x + trocas : x)));

  const itens = ops.map((o, k) => (qtd[k] ? `${qtd[k]}x ${o.nome} (R$ ${brl(o.preco)})` : "")).filter(Boolean).join(", ");
  const msg = `Olá! Quero reservar a viagem *${v.titulo}* (${v.dataTexto}).\n${itens}\nTotal: R$ ${brl(total)}.${sinal ? `\nSinal para garantir a vaga: R$ ${brl(sinal)}.` : ""}\nPode me passar as instruções?`;
  const convite = `Olha essa viagem da Fama Turismo:\n*${v.titulo}*\n${v.dataTexto}, a partir de R$ ${brl(v.precoDesde!)}\n${SITE_CURTO}/viagens/${v.slug}/?de=turma\nBora?`;

  if (jaFoi) return (
    <aside className="reserva" id="reservar">
      <div className="reserva__topo"><b className="reserva__fim">Esta viagem já aconteceu</b><span>Peça para ser avisado quando sair a próxima data.</span></div>
      <a className="btn btn--coral btn--lg btn--full" href={waSac(`Olá! Quero ser avisado da próxima data da viagem *${v.titulo}*.`)} target="_blank" rel="noopener"><Icone nome="whatsapp" size={22} b="#142A43" />Quero ser avisado</a>
      <a className="btn btn--linha btn--full" href="/viagens/">Ver viagens abertas</a>
    </aside>
  );
  return (
    <aside className="reserva" id="reservar" aria-label="Preço e reserva">
      <div className="reserva__topo">
        <small>A partir de</small>
        <div className="preco preco--g"><sup>R$</sup><b>{brl(v.precoDesde!)}</b><sup>,00</sup></div>
        <span>{v.precoRotulo}</span>
        {v.vagas ? <span className="reserva__vagas">{v.vagas === 1 ? "Resta 1 lugar" : `Restam ${v.vagas} lugares`}</span> : null}
        {v.inscricoesAte && <span className="reserva__vagas">Reservas até {v.inscricoesAte.split("-").reverse().join("/")}</span>}
      </div>
      <div className="reserva__linhas">
        <div><Icone nome="data" size={22} /><span><b>{v.dataTexto}</b>{v.saida && <small>{v.saida}</small>}</span></div>
        <div><Icone nome="embarque" size={22} /><span><b>Embarque</b><small>{v.embarque}</small>{RODOVIARIA.serve(v.embarque) && <small className="reserva__mapa">{RODOVIARIA.aviso} <a href={RODOVIARIA.mapa} target="_blank" rel="noopener">Ver no mapa</a></small>}</span></div>
        <div><Icone nome="onibus" size={22} /><span><b>Transporte</b><small>{v.transporte}</small></span></div>
      </div>
      <div className="reserva__ops">
        {ops.map((o, k) => (
          <div key={o.nome} className="op">
            <span><b>{o.nome}</b><small>R$ {brl(o.preco)}{o.detalhe ? ` · ${o.detalhe}` : ""}{(o.pessoas ?? 1) > 1 ? ` (R$\u00a0${brl(o.preco / o.pessoas!)} cada)` : ""}</small></span>
            <div className="qtd">
              <button onClick={() => mudar(k, -1)} aria-label={`Menos ${o.nome}`}>−</button>
              <output aria-live="polite">{qtd[k]}</output>
              <button onClick={() => mudar(k, 1)} aria-label={`Mais ${o.nome}`}>+</button>
            </div>
          </div>
        ))}
      </div>
      {economia > 0 && <button className="reserva__troca" onClick={trocar}><b>Troque por {ops[par].nome} e economize R$ {brl(economia)}</b><span>O mesmo passeio, para {trocas * porPar} pessoas.</span></button>}
      <div className="reserva__total"><span>Total{pessoas > 1 ? ` para ${pessoas} pessoas` : ""}</span><b>R$ {brl(total)},00</b></div>
      {sinal > 0
        ? <div className="reserva__sinal"><span>Para garantir a vaga agora</span><b>R$ {brl(sinal)}</b></div>
        : v.reserva && !v.sinal && <p className="reserva__nota">{v.reserva}</p>}
      <a className={`btn btn--coral btn--lg btn--full ${total ? "" : "btn--off"}`} data-reserva={v.titulo} data-valor={total} href={total ? waSac(msg) : undefined} target="_blank" rel="noopener">
        <Icone nome="whatsapp" b="#142A43" size={22} />Reservar pelo WhatsApp
      </a>
      <a className="btn btn--linha btn--full" href={waGuia(`Olá! Tenho uma dúvida sobre a viagem *${v.titulo}* (${v.dataTexto}).`)} target="_blank" rel="noopener">
        {GUIA_NO_SITE ? "Tirar dúvidas com o guia" : "Tirar uma dúvida"}
      </a>
      <div className="reserva__extras">
        <a href={waAmigos(convite)} target="_blank" rel="noopener"><Icone nome="turma" size={22} />Chamar a turma</a>
        <a href={agendaICS(v)} download={`fama-${v.slug}.ics`}><Icone nome="data" size={22} />Pôr na agenda</a>
      </div>
      <ul className="reserva__garantias">
        <li>Pagamento por Pix para o CNPJ <b>{CONTATO.cnpj}</b>. O SAC confirma sua vaga e envia o comprovante.</li>
        <li>Desistiu em até 7 dias da compra? Você recebe tudo de volta. <a href="/termos/#desistencia">Ver as regras</a></li>
        <li>Pagamento online com cartão em breve.</li>
        {CONTATO.cadastur && <li>Agência registrada no Ministério do Turismo: Cadastur {CONTATO.cadastur}.</li>}
      </ul>
    </aside>
  );
}
