"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { Logo } from "./Logo";
import { CONTATO, GUIA_NO_SITE, waSac, waGuia } from "@/lib/contato";
import { logadoNesteAparelho, TOKEN_DO_EMAIL } from "@/lib/conta";
import { Icone } from "./Icones";

const NAV = [
  ["Viagens", "/viagens/"],
  ["Destinos", "/destinos/"],
  ["Como funciona", "/como-funciona/"],
  ["Monte sua mala", "/monte-sua-mala/"],
  ["Guias", "/guias/"],
  ["Dúvidas", "/duvidas/"],
  ["Contato", "/contato/"],
];

export function Header() {
  const [aberto, setAberto] = useState(false);
  const [rolou, setRolou] = useState(false);
  const [logado, setLogado] = useState(false);
  const rota = usePathname();
  useEffect(() => {
    // Links dos e-mails da conta caem na página inicial: levamos para a tela de login terminar o processo.
    if (TOKEN_DO_EMAIL.test(window.location.hash) && !window.location.pathname.startsWith("/entrar")) { window.location.replace("/entrar/" + window.location.hash); return; }
    setLogado(logadoNesteAparelho());
    const f = () => setRolou(window.scrollY > 40);
    f(); window.addEventListener("scroll", f, { passive: true });
    return () => window.removeEventListener("scroll", f);
  }, []);
  return (
    <>
      <div className="topbar" role="region" aria-label="Contatos">
        <div className="wrap topbar__in">
          <span className="topbar__lema">{CONTATO.lema}</span>
          <div className="topbar__links">
            <a href={waSac("Olá! Vim pelo site da Fama Turismo.")} target="_blank" rel="noopener"><Icone nome="whatsapp" a="#fff" b="#E77B59" size={16} />SAC {CONTATO.sac.exibir}</a>
            {GUIA_NO_SITE && <a href={waGuia("Olá! Tenho uma dúvida sobre uma viagem.")} target="_blank" rel="noopener"><Icone nome="guia" a="#fff" b="#E77B59" size={16} />Guia {CONTATO.guia.exibir}</a>}
            <a href={`mailto:${CONTATO.email}`} className="hide-sm"><Icone nome="email" a="#fff" b="#E77B59" size={16} />{CONTATO.email}</a>
            <a href={CONTATO.instagram.url} target="_blank" rel="noopener" aria-label={`Instagram ${CONTATO.instagram.usuario}`}><Icone nome="instagram" a="#fff" b="#E77B59" size={18} /></a>
          </div>
        </div>
      </div>
      <header className={`header ${rolou || aberto ? "header--solido" : ""}`}>
        <div className="wrap header__in">
          <Link href="/" aria-label="Fama Turismo, página inicial" className="header__logo"><Logo altura={52} /><Logo negativo altura={52} /></Link>
          <nav className={`nav ${aberto ? "nav--aberto" : ""}`} aria-label="Principal" onClick={() => setAberto(false)}>
            {NAV.map(([t, h]) => <a key={h} href={h} aria-current={rota?.startsWith(h) || rota === h.slice(0, -1) ? "page" : undefined}>{t}</a>)}
            <a className="nav__conta" href={logado ? "/conta/" : "/entrar/"}><Icone nome="coordenador" a="currentColor" b="currentColor" size={20} />{logado ? "Minha conta" : "Entrar"}</a>
            <a className="btn btn--coral nav__cta" href={waSac("Olá! Quero saber das próximas viagens da Fama Turismo.")} target="_blank" rel="noopener">
              <Icone nome="whatsapp" b="#142A43" size={20} />Fale conosco
            </a>
          </nav>
          <button className="burger" aria-label={aberto ? "Fechar menu" : "Abrir menu"} aria-expanded={aberto} onClick={() => setAberto(!aberto)}>
            <svg viewBox="0 0 26 26" width="26" height="26" fill="none" stroke="currentColor" strokeWidth="3" strokeLinecap="round" aria-hidden="true">{aberto ? <path d="M5 5l16 16M21 5L5 21" /> : <path d="M2.5 5h21M2.5 13h21M2.5 21h21" />}</svg>
          </button>
        </div>
      </header>
    </>
  );
}
