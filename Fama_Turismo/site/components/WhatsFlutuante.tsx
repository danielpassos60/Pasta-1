"use client";
import { useEffect, useState } from "react";
import { CONTATO, GUIA_NO_SITE, waSac, waGuia } from "@/lib/contato";
import { Malinha } from "./Malinha";
import { Icone } from "./Icones";

export function WhatsFlutuante() {
  const [aberto, setAberto] = useState(false);
  const [viagem, setViagem] = useState(""); // na página de uma viagem, a mensagem já vai com o nome dela
  // No celular o botão só aparece depois do primeiro movimento de rolagem: no topo ele cobria o botão da viagem.
  const [topo, setTopo] = useState(true);
  useEffect(() => { const f = () => setTopo(window.scrollY < 160); f(); window.addEventListener("scroll", f, { passive: true }); return () => window.removeEventListener("scroll", f); }, []);
  const alternar = () => { setViagem(document.querySelector<HTMLElement>("[data-viagem]")?.dataset.viagem ?? ""); setAberto(!aberto); };
  return (
    <div className={`wf ${aberto ? "wf--aberto" : ""} ${topo ? "wf--topo" : ""}`} role="region" aria-label="Atendimento pelo WhatsApp">
      <div className="wf__menu" id="wf-menu" inert={!aberto}>
        <div className="wf__ola"><Malinha pose="celular" tam={64} /><p>{viagem ? `Sobre a viagem ${viagem}` : GUIA_NO_SITE ? "Com quem você quer falar?" : "Fale com a Fama"}</p></div>
        <a href={waSac(viagem ? `Olá! Tenho interesse na viagem *${viagem}* e quero falar sobre a reserva.` : "Olá! Quero fazer uma reserva com a Fama Turismo.")} target="_blank" rel="noopener">
          <Icone nome="whatsapp" a="#142A43" b="#E77B59" size={30} />
          <span><b>SAC · reservas e compras</b><small>{CONTATO.sac.exibir}</small></span>
        </a>
        {GUIA_NO_SITE && <a href={waGuia(viagem ? `Olá! Tenho uma dúvida sobre a viagem *${viagem}*.` : "Olá! Tenho uma dúvida sobre uma viagem da Fama Turismo.")} target="_blank" rel="noopener">
          <Icone nome="guia" a="#142A43" b="#E77B59" size={30} />
          <span><b>Guia · dúvidas sobre as viagens</b><small>{CONTATO.guia.exibir}</small></span>
        </a>}
      </div>
      <button className="wf__btn" aria-label="Falar no WhatsApp" aria-expanded={aberto} aria-controls="wf-menu" onClick={alternar}>
        <svg viewBox="0 0 32 32" width="30" height="30" fill="#fff"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-3.9-.5-5.6-1.5l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.7 5 2.1.9 3 1 4 .8.6-.1 1.9-.8 2.2-1.5.3-.8.3-1.4.2-1.5l-.6-.4z"/></svg>
      </button>
    </div>
  );
}
