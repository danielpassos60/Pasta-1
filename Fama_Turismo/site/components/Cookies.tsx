"use client";
import { useEffect, useState } from "react";
import { CHAVE, REABRIR, TEM_RASTREIO, desligar, escolha, ligar, rastrear } from "@/lib/rastreio";
import { TOKEN_DO_EMAIL } from "@/lib/conta";
import { CONTATO } from "@/lib/contato";

export function Cookies() {
  const [aberto, setAberto] = useState(false);
  useEffect(() => {
    if (!TEM_RASTREIO) return;
    const e = escolha();
    // Nada é medido na área do cliente (o link do WhatsApp leva o nome dele) nem em link de senha ou confirmação.
    const secreto = /^\/(conta|convite)/.test(location.pathname) || TOKEN_DO_EMAIL.test(location.hash);
    if (e === "sim" && !secreto) ligar();
    else if (!e && !secreto) setAberto(true);
    const abre = () => setAberto(true);
    const clique = (ev: MouseEvent) => {
      const a = (ev.target as Element | null)?.closest?.("a");
      if (!a?.href.startsWith("https://wa.me/")) return;
      if (a.dataset.reserva) rastrear("reserva", { viagem: a.dataset.reserva, valor: Number(a.dataset.valor) || undefined });
      else rastrear("contato", { canal: a.href.startsWith("https://wa.me/?") ? "convite" : !a.href.includes(CONTATO.sac.numero) ? "guia" : "sac" });
    };
    window.addEventListener(REABRIR, abre);
    document.addEventListener("click", clique);
    return () => { window.removeEventListener(REABRIR, abre); document.removeEventListener("click", clique); };
  }, []);
  if (!aberto) return null;
  const responder = (r: "sim" | "nao") => {
    try { localStorage.setItem(CHAVE, r); } catch {}
    setAberto(false);
    if (r === "sim") ligar(); else desligar();
  };
  return (
    <section className="cookies" aria-label="Aviso de cookies">
      <p><b>Podemos medir sua visita?</b> Usamos cookies para saber quais viagens interessam mais e quais anúncios funcionam. O site funciona igual se você recusar. <a href="/privacidade/#cookies">Saiba mais</a></p>
      <div><button className="btn btn--linha btn--sm" onClick={() => responder("nao")}>Recusar</button><button className="btn btn--marinho btn--sm" onClick={() => responder("sim")}>Aceitar</button></div>
    </section>
  );
}

export function LinkCookies() {
  if (!TEM_RASTREIO) return null;
  return <button className="link-cookies" onClick={() => window.dispatchEvent(new Event(REABRIR))}>Escolher cookies</button>;
}

export function ViuViagem({ viagem, valor }: { viagem: string; valor?: number }) {
  useEffect(() => { rastrear("ver_viagem", { viagem, valor }); }, [viagem, valor]);
  return null;
}
