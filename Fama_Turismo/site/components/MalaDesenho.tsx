import { AVIAO } from "./Rastro";

// A mala do logo, em tamanho grande: enche de coral conforme a lista avança.
export function MalaDesenho({ pct }: { pct: number }) {
  const h = 2.72 * pct;
  return (
    <svg className="mala__svg" viewBox="0 0 320 420" role="img" aria-label={`Mala ${pct}% pronta`}>
      <defs><clipPath id="corpo-mala"><rect x="38" y="104" width="244" height="272" rx="34" /></clipPath></defs>
      <ellipse cx="160" cy="406" rx="128" ry="9" fill="#142A43" opacity=".14" />
      <path d="M112 104V38a16 16 0 0 1 16-16h64a16 16 0 0 1 16 16v66" fill="none" stroke="#142A43" strokeWidth="15" />
      <rect x="66" y="368" width="34" height="34" rx="12" fill="#142A43" /><rect x="220" y="368" width="34" height="34" rx="12" fill="#142A43" />
      <rect x="30" y="96" width="260" height="288" rx="42" fill="#142A43" />
      <g clipPath="url(#corpo-mala)">
        <rect x="38" y="104" width="244" height="272" fill="#1F3B5C" />
        <rect className="mala__nivel" x="38" y="104" width="244" height="272" fill="#E77B59" style={{ transform: `translateY(${272 - h}px)` }} />
        <path d="M94 104V376M226 104V376" stroke="#142A43" strokeWidth="7" opacity=".5" />
      </g>
      <path d="M60 330C100 330 122 262 172 254" fill="none" stroke="#fff" strokeWidth="6" strokeLinecap="round" strokeDasharray=".1 15" />
      <path d={AVIAO} fill="#fff" transform="translate(206 230) rotate(-28) scale(1.5)" />
    </svg>
  );
}
