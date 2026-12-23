"use client";
import { useEffect, useState } from "react";
import { Foto } from "./Foto";

export function Galeria({ fotos, titulo, ilustrativas }: { fotos: string[]; titulo: string; ilustrativas?: boolean }) {
  const [z, setZ] = useState<number | null>(null);
  useEffect(() => {
    if (z === null) return;
    const f = (e: KeyboardEvent) => { if (e.key === "Escape") setZ(null); };
    window.addEventListener("keydown", f);
    return () => window.removeEventListener("keydown", f);
  }, [z]);
  return (
    <>
      <div className={`galeria galeria--${Math.min(fotos.length, 4)}`}>
        {fotos.slice(0, 4).map((f, k) => (
          <button key={f} onClick={() => setZ(k)} aria-label={`Ampliar foto ${k + 1}`}><Foto src={f} alt={`${titulo}, foto ${k + 1}`} prioridade={k === 0} sizes={k === 0 ? "(max-width: 720px) 100vw, 660px" : "(max-width: 720px) 100vw, 330px"} /></button>
        ))}
        {ilustrativas && <span className="galeria__ilu">Fotos ilustrativas</span>}
      </div>
      {z !== null && (
        <div className="lb" onClick={() => setZ(null)} role="dialog" aria-label="Foto ampliada">
          <Foto src={fotos[z]} alt="" sizes="100vw" />
          <button className="lb__x" aria-label="Fechar">×</button>
        </div>
      )}
    </>
  );
}
