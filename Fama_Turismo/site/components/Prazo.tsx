"use client";
import { useEffect, useState } from "react";

// O site é publicado de tempos em tempos, mas a data da viagem passa sozinha.
// Aqui o aparelho do visitante confere: depois da saída, ninguém mais consegue pedir reserva daquela viagem.
export function useJaFoi(data?: string) {
  const [foi, setFoi] = useState(false);
  useEffect(() => { if (data) setFoi(new Date().toLocaleDateString("en-CA", { timeZone: "America/Bahia" }) > data); }, [data]);
  return foi;
}
export function AteSair({ data, children }: { data?: string; children: React.ReactNode }) {
  return useJaFoi(data) ? null : <>{children}</>;
}
