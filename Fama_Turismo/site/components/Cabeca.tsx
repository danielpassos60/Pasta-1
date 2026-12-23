import { Foto } from "./Foto";
import { Rastro } from "./Rastro";

// Topo com foto das páginas internas. O menu fica transparente por cima (ver .topo em globals.css).
export function Cabeca({ foto, titulo, texto, legenda, atual, pai, children }: { foto: string; titulo: string; texto: string; legenda?: string; atual: string; pai?: [string, string]; children?: React.ReactNode }) {
  return (
    <section className="topo cabeca">
      <Foto src={foto} alt="" prioridade className="cabeca__img" />
      <div className="cabeca__grad" />
      <div className="wrap cabeca__in">
        <nav className="migalha" aria-label="Você está em"><a href="/">Início</a> / {pai && <><a href={pai[1]}>{pai[0]}</a> / </>}<span>{atual}</span></nav>
        <h1>{titulo}</h1>
        <p>{texto}</p>
        {children}
      </div>
      <Rastro cor="#fff" className="cabeca__rastro" />
      {legenda && <span className="legenda">{legenda}</span>}
    </section>
  );
}
