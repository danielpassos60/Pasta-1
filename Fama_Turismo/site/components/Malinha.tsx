import medidas from "@/lib/malinha.json";

// A mascote da Fama. As imagens saem de src/mascote (mascote.py + site.py).
export type Pose = keyof typeof medidas;
export function Malinha({ pose, fala, tam = 260, className = "", prioridade = false, alt = "" }: { pose: Pose; fala?: React.ReactNode; tam?: number; className?: string; prioridade?: boolean; alt?: string }) {
  const m = medidas[pose], img = (arq: string, c?: string, a = "") => (
    <img className={c} src={`/malinha/${arq}-640.webp`} srcSet={`/malinha/${arq}-320.webp ${m.w2}w, /malinha/${arq}-640.webp ${m.w}w`} sizes={`${tam}px`} width={m.w} height={m.h} alt={a} loading={prioridade ? "eager" : "lazy"} decoding="async" />
  );
  return (
    <div className={`malinha ${className}`}>
      {fala && <p className="malinha__fala">{fala}</p>}
      <div className="malinha__corpo" style={{ width: tam }}>
        {img(pose, undefined, alt)}
        {m.pisca && img(`${pose}_fecha`, "malinha__pisca")}
      </div>
    </div>
  );
}
