"use client";
import { useState } from "react";
import { VIAGENS } from "@/lib/viagens";
import { rastrear } from "@/lib/rastreio";
import { comOrigem } from "@/lib/origem";
import { GUIA_NO_SITE, waSac, waGuia } from "@/lib/contato";

// Monta a mensagem e abre o WhatsApp certo: compra vai para o SAC, dúvida vai para o guia. Nada é guardado no site.
export function FormContato() {
  const [assunto, setAssunto] = useState<"compra" | "duvida">("compra");
  const enviar = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const d = new FormData(e.currentTarget), g = (k: string) => String(d.get(k) ?? "").trim();
    const t = `Olá! Meu nome é ${g("nome")}.${g("viagem") ? `\nViagem: *${g("viagem")}*` : ""}\n${g("mensagem")}`;
    rastrear("contato", { canal: assunto === "compra" ? "sac" : "guia" });
    window.open((assunto === "compra" ? waSac : waGuia)(comOrigem(t)), "_blank", "noopener");
  };
  return (
    <form className="form" onSubmit={enviar}>
      <fieldset className="form__opcoes">
        <legend>Você quer</legend>
        <label><input type="radio" name="assunto" checked={assunto === "compra"} onChange={() => setAssunto("compra")} /><span>Comprar ou reservar</span></label>
        <label><input type="radio" name="assunto" checked={assunto === "duvida"} onChange={() => setAssunto("duvida")} /><span>Tirar uma dúvida</span></label>
      </fieldset>
      <label className="campo">Seu nome<input name="nome" autoComplete="name" required /></label>
      <label className="campo">Viagem<select name="viagem" defaultValue=""><option value="">Ainda não sei</option>{VIAGENS.map((v) => <option key={v.slug}>{v.titulo}</option>)}</select></label>
      <label className="campo">Mensagem<textarea name="mensagem" rows={4} required /></label>
      <button className="btn btn--coral btn--lg">Abrir no WhatsApp do {assunto === "compra" || !GUIA_NO_SITE ? "SAC" : "guia"}</button>
    </form>
  );
}
