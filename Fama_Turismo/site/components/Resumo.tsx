import { Viagem, brl, dias } from "@/lib/viagens";
import { Icone } from "./Icones";

// O essencial da viagem logo abaixo da foto, para quem chega pelo celular decidir sem rolar a página toda.
export function Resumo({ v }: { v: Viagem }) {
  const n = dias(v), itens: [string, string, string][] = [
    ["relogio", "Duração", n === 1 ? "1 dia, ida e volta" : `${n} dias`],
    ["onibus", "Ônibus", v.transporte!.replace("Ônibus ", "").replace(" com ar-condicionado", "").replace(/^./, (c) => c.toUpperCase())],
    ["embarque", "Embarque", v.embarque!],
    ["seguro", v.sinal ? "Garanta a vaga" : "Preço", v.sinal ? `R$\u00a0${brl(v.sinal)} por pessoa` : `A partir de R$\u00a0${brl(v.precoDesde!)}`],
  ];
  return (
    <div className="resumo">
      <dl>{itens.map(([i, t, d]) => <div key={t}><Icone nome={i} size={26} /><dt>{t}</dt><dd>{d}</dd></div>)}</dl>
    </div>
  );
}
export function Atalhos({ itens }: { itens: [string, string][] }) {
  return <nav className="atalhos" aria-label="Partes desta página">{itens.map(([t, h]) => <a key={h} href={h}>{t}</a>)}</nav>;
}
