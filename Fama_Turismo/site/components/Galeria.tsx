"use client";
import { useEffect, useState } from "react";
import { legenda } from "@/lib/legendas";
import { Foto } from "./Foto";

export function Galeria({ fotos, titulo }: { fotos: string[]; titulo: string }) {
  const [z, setZ] = useState<number | null>(null);
  useEffect(() => {
    if (z === null) return;
    const f = (e: KeyboardEvent) => {
      if (e.key === "Escape") setZ(null);
      if (e.key === "ArrowRight") setZ((z + 1) % fotos.length);
      if (e.key === "ArrowLeft") setZ((z - 1 + fotos.length) % fotos.length);
    };
    window.addEventListener("keydown", f);
    return () => window.removeEventListener("keydown", f);
  }, [z, fotos.length]);
  return (
    <>
      <div className={`galeria galeria--${Math.min(fotos.length, 4)}`}>
        {fotos.slice(0, 4).map((f, k) => (
          <button key={f} onClick={() => setZ(k)} aria-label={`Ampliar foto ${k + 1}: ${legenda(f)}`}>
            <Foto src={f} alt={`${titulo}, foto ${k + 1}`} sizes={k === 0 ? "(max-width: 720px) 100vw, 660px" : "(max-width: 720px) 100vw, 330px"} />
            <span className="legenda">{legenda(f)}</span>
          </button>
        ))}
      </div>
      {z !== null && (
        <div className="lb" onClick={() => setZ(null)} role="dialog" aria-modal="true" aria-label="Foto ampliada">
          <Foto src={fotos[z]} alt={legenda(fotos[z])} sizes="100vw" />
          <button className="lb__x" aria-label="Fechar" autoFocus>×</button>
          {fotos.length > 1 && <div className="lb__nav">
            <button aria-label="Foto anterior" onClick={(e) => { e.stopPropagation(); setZ((z - 1 + fotos.length) % fotos.length); }}>‹</button>
            <span>{legenda(fotos[z])}</span>
            <button aria-label="Próxima foto" onClick={(e) => { e.stopPropagation(); setZ((z + 1) % fotos.length); }}>›</button>
          </div>}
        </div>
      )}
    </>
  );
}
