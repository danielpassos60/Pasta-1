"use client";
import { useEffect } from "react";
import { anotarOrigem, marcarLink } from "@/lib/origem";

export function Origem() {
  useEffect(() => {
    anotarOrigem();
    const f = (e: MouseEvent) => { const a = (e.target as Element | null)?.closest?.("a"); if (a) marcarLink(a); };
    document.addEventListener("click", f, true);
    return () => document.removeEventListener("click", f, true);
  }, []);
  return null;
}
