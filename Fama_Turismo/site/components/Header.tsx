"use client";
import Link from "next/link";
import { useEffect, useState } from "react";
import { Logo } from "./Logo";
import { CONTATO, waSac, waGuia } from "@/lib/contato";
import { Icone } from "./Icones";

const NAV = [
  ["Viagens", "/#viagens"],
  ["Em breve", "/#em-breve"],
  ["Destinos", "/#mapa"],
  ["Como funciona", "/#como-funciona"],
  ["Dúvidas", "/#duvidas"],
  ["Contato", "/#contato"],
];

export function Header() {
  const [aberto, setAberto] = useState(false);
  const [rolou, setRolou] = useState(false);
  useEffect(() => {
    const f = () => setRolou(window.scrollY > 10);
    f(); window.addEventListener("scroll", f, { passive: true });
    return () => window.removeEventListener("scroll", f);
  }, []);
  return (
    <>
      <div className="topbar">
        <div className="wrap topbar__in">
          <span className="topbar__lema">{CONTATO.lema}</span>
          <div className="topbar__links">
            <a href={waSac("Olá! Vim pelo site da Fama Turismo.")} target="_blank" rel="noopener"><Icone nome="whatsapp" a="#fff" b="#E77B59" size={16} />SAC {CONTATO.sac.exibir}</a>
            <a href={waGuia("Olá! Tenho uma dúvida sobre uma viagem.")} target="_blank" rel="noopener"><Icone nome="guia" a="#fff" b="#E77B59" size={16} />Guia {CONTATO.guia.exibir}</a>
            <a href={`mailto:${CONTATO.email}`} className="hide-sm"><Icone nome="email" a="#fff" b="#E77B59" size={16} />{CONTATO.email}</a>
          </div>
        </div>
      </div>
      <header className={`header ${rolou ? "header--rolou" : ""}`}>
        <div className="wrap header__in">
          <Link href="/" aria-label="Fama Turismo, página inicial"><Logo altura={52} /></Link>
          <nav className={`nav ${aberto ? "nav--aberto" : ""}`} onClick={() => setAberto(false)}>
            {NAV.map(([t, h]) => <a key={h} href={h}>{t}</a>)}
            <a className="btn btn--coral nav__cta" href={waSac("Olá! Quero saber das próximas viagens da Fama Turismo.")} target="_blank" rel="noopener">
              <Icone nome="whatsapp" a="#fff" b="#fff" size={20} />Fale conosco
            </a>
          </nav>
          <button className="burger" aria-label="Abrir menu" aria-expanded={aberto} onClick={() => setAberto(!aberto)}>
            <span /><span /><span />
          </button>
        </div>
      </header>
    </>
  );
}
