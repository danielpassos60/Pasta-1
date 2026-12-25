import { INTERESSES, VIAGENS } from "@/lib/viagens";
import { Foto } from "./Foto";

// Para quem ainda não sabe o destino, mas sabe o que quer viver. Leva à lista já filtrada.
export function Interesses() {
  return (
    <div className="gostos">
      <h2>O que você quer viver?</h2>
      <div className="gostos__in">
        {INTERESSES.map((g) => {
          const n = VIAGENS.filter((v) => g.slugs.includes(v.slug)).length;
          return (
            <a key={g.id} className="gosto" href={`/viagens/?gosto=${g.id}#lista`}>
              <Foto src={g.foto} alt="" sizes="(max-width: 720px) 50vw, 290px" />
              <span><b>{g.nome}</b><small>{g.frase}</small><i>{n} destinos</i></span>
            </a>
          );
        })}
      </div>
    </div>
  );
}
