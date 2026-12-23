import FOTOS from "@/lib/fotos.json";

// Imagem responsiva: WebP em 3 tamanhos (480/960/1600) com JPG de reserva.
// O navegador baixa só o tamanho certo para a tela, e width/height evitam saltos de layout.
type Props = { src: string; alt: string; sizes?: string; prioridade?: boolean; className?: string };

export function Foto({ src, alt, sizes = "100vw", prioridade = false, className }: Props) {
  const nome = src.replace(/^\/fotos\//, "").replace(/\.jpg$/, "");
  const dim = (FOTOS as unknown as Record<string, [number, number]>)[nome];
  if (!dim) return <img src={src} alt={alt} className={className} loading={prioridade ? "eager" : "lazy"} decoding="async" />;
  const [w, h] = dim;
  const larguras = [480, 960, 1600].filter((x) => x === 480 || x <= w);
  return (
    <picture>
      <source type="image/webp" sizes={sizes} srcSet={larguras.map((x) => `/fotos/${nome}-${x}.webp ${x}w`).join(", ")} />
      <img src={src} alt={alt} width={w} height={h} className={className}
        loading={prioridade ? "eager" : "lazy"} decoding={prioridade ? "sync" : "async"}
        {...(prioridade ? { fetchPriority: "high" as const } : {})} />
    </picture>
  );
}
