"use client";
import { useEffect, useState } from "react";
import { Foto } from "./Foto";

type Visita = { slug: string; titulo: string; data?: string; ida?: string; foto: string };
const CHAVE = "fama-ultima";
// Guarda no aparelho qual viagem a pessoa abriu por último. Nada sai do navegador dela.
export function UltimaVisita({ v }: { v: Visita }) {
  const j = JSON.stringify(v);
  useEffect(() => { try { localStorage.setItem(CHAVE, j); } catch {} }, [j]);
  return null;
}
// Na volta ao site, um atalho para continuar de onde parou.
export function Continuar() {
  const [v, setV] = useState<Visita | null>(null);
  useEffect(() => {
    try {
      const x = JSON.parse(localStorage.getItem(CHAVE) || "null") as Visita | null;
      if (x?.slug && !(x.ida && x.ida < new Date().toLocaleDateString("en-CA", { timeZone: "America/Bahia" }))) setV(x);
    } catch {}
  }, []);
  if (!v) return null;
  return (
    <a className="continuar" href={`/viagens/${v.slug}/`}>
      <Foto src={v.foto} alt="" sizes="96px" />
      <span><small>Continue de onde parou</small><b>{v.titulo}</b>{v.data && <small>{v.data}</small>}</span>
      <i>Abrir</i>
    </a>
  );
}
