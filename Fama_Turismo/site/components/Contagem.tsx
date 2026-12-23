"use client";
import { useEffect, useState } from "react";

// "Faltam X dias": calculado no aparelho de quem visita, para nunca ficar velho. Some depois da saída.
export function Contagem({ data }: { data: string }) {
  const [d, setD] = useState<number | null>(null);
  useEffect(() => {
    const [a, m, dia] = data.split("-").map(Number), h = new Date();
    setD(Math.round((Date.UTC(a, m - 1, dia) - Date.UTC(h.getFullYear(), h.getMonth(), h.getDate())) / 864e5));
  }, [data]);
  return <span className="contagem">{d === null || d < 0 ? "" : d === 0 ? "É hoje" : d === 1 ? "Falta 1 dia" : `Faltam ${d} dias`}</span>;
}
