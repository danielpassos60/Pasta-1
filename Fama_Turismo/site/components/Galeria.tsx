"use client";
import { useState } from "react";

export function Galeria({ fotos, titulo, ilustrativas }: { fotos: string[]; titulo: string; ilustrativas?: boolean }) {
  const [z, setZ] = useState<number | null>(null);
  return (
    <>
      <div className={`galeria galeria--${Math.min(fotos.length, 4)}`}>
        {fotos.slice(0, 4).map((f, k) => (
          <button key={f} onClick={() => setZ(k)} aria-label={`Ampliar foto ${k + 1}`}><img src={f} alt={`${titulo}, foto ${k + 1}`} /></button>
        ))}
        {ilustrativas && <span className="galeria__ilu">Fotos ilustrativas</span>}
      </div>
      {z !== null && (
        <div className="lb" onClick={() => setZ(null)} role="dialog" aria-label="Foto ampliada">
          <img src={fotos[z]} alt="" />
          <button className="lb__x" aria-label="Fechar">×</button>
        </div>
      )}
    </>
  );
}
