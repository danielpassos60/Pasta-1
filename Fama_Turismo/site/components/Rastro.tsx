// O rastro do avião da marca (04_Grafismos/rastro): curva pontilhada + avião do logo.
export const AVIAO = "M29 0C29 -2.8 26.5 -3.6 23 -3.6H8L-7 -23H-13.5L-4 -3.6H-18L-23.5 -11H-28.5L-25.5 0L-28.5 11H-23.5L-18 3.6H-4L-13.5 23H-7L8 3.6H23C26.5 3.6 29 2.8 29 0Z";

export function Rastro({ cor = "#E77B59", className }: { cor?: string; className?: string }) {
  return (
    <svg className={className} viewBox="0 0 600 160" aria-hidden="true">
      <path d="M10 140C180 140 270 56 450 56S528 40 530 40" fill="none" stroke={cor} strokeWidth="7" strokeLinecap="round" strokeDasharray="0.1 18.2" />
      <path d={AVIAO} fill={cor} transform="translate(562 36) rotate(-14)" />
    </svg>
  );
}
