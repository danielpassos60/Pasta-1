"use client";
import { useEffect, useState } from "react";
import { Viagem, brl } from "@/lib/viagens";
import { useJaFoi } from "./Prazo";

// Barra do celular: some quando a caixa de reserva já está na tela, para não repetir o botão.
export function BarraReserva({ v }: { v: Viagem }) {
  const [some, setSome] = useState(false), jaFoi = useJaFoi(v.dataIda);
  useEffect(() => {
    const alvo = document.getElementById("reservar");
    if (!alvo) return;
    const o = new IntersectionObserver(([e]) => setSome(e.isIntersecting), { rootMargin: "0px 0px -25% 0px" });
    o.observe(alvo); return () => o.disconnect();
  }, []);
  if (jaFoi) return null;
  return (
    <div className={`barra-mob ${some ? "barra-mob--some" : ""}`} inert={some}>
      <span><small>a partir de</small><b>R$ {brl(v.precoDesde!)}</b></span>
      <a className="btn btn--coral" href="#reservar">Reservar</a>
    </div>
  );
}
