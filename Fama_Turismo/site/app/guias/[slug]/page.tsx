import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { GUIAS, guiaPorSlug } from "@/lib/guias";
import { porSlug, brl, venda } from "@/lib/viagens";
import { legenda } from "@/lib/legendas";
import { Foto } from "@/components/Foto";
import { CardViagem } from "@/components/CardViagem";
import { SITE, og, ld, jsonLdFaq, jsonLdMigalha } from "@/lib/seo";

export const dynamicParams = false;
export function generateStaticParams() { return GUIAS.map((g) => ({ slug: g.slug })); }

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const g = guiaPorSlug((await params).slug);
  if (!g) return {};
  return { title: g.titulo, description: g.resumo, alternates: { canonical: `/guias/${g.slug}/` }, ...og(`/og/guia-${g.slug}.jpg`, `/guias/${g.slug}/`) };
}

export default async function PaginaGuia({ params }: { params: Promise<{ slug: string }> }) {
  const g = guiaPorSlug((await params).slug);
  if (!g) notFound();
  const v = porSlug(g.viagem)!;
  const artigo = {
    "@context": "https://schema.org", "@type": "Article", headline: g.titulo, description: g.resumo,
    image: `${SITE}${g.foto}`, dateModified: g.atualizado, inLanguage: "pt-BR",
    author: { "@id": `${SITE}/#agencia` }, publisher: { "@id": `${SITE}/#agencia` },
    mainEntityOfPage: `${SITE}/guias/${g.slug}/`, about: { "@id": `${SITE}/viagens/${v.slug}/#viagem` },
  };
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(artigo)} />
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdFaq(g.faq))} />
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdMigalha([["Início", "/"], ["Guias", "/guias/"], [g.titulo, `/guias/${g.slug}/`]]))} />
      <article className="wrap wrap--estreito guia">
        <nav className="migalha" aria-label="Você está em"><a href="/">Início</a> / <a href="/guias/">Guias</a> / <span>{v.curto}</span></nav>
        <span className="kicker">Guia de viagem · {v.estado}</span>
        <h1 className="via__h1">{g.titulo}</h1>
        <p className="via__dest">{g.resumo}</p>
        <div className="guia__foto"><Foto src={g.foto} alt={v.titulo} prioridade sizes="(max-width: 860px) 100vw, 820px" /><span className="legenda">{legenda(g.foto)}</span></div>
        {g.secoes.map((s) => (
          <section key={s.titulo}>
            <h2>{s.titulo}</h2>
            {s.paragrafos.map((p) => <p key={p}>{p}</p>)}
          </section>
        ))}
        {venda(v) && (
          <aside className="guia__cta">
            <div>
              <span className="kicker">Próxima saída de Salvador</span>
              <h2>{v.titulo}</h2>
              <p>{v.dataTexto} · a partir de <b>R$ {brl(v.precoDesde!)}</b> {v.precoRotulo}</p>
            </div>
            <a className="btn btn--coral btn--lg" href={`/viagens/${v.slug}/`}>Ver viagem e reservar</a>
          </aside>
        )}
        <section>
          <h2>Perguntas frequentes</h2>
          <div className="faq">{g.faq.map(([p, r]) => <details key={p}><summary>{p}</summary><p>{r}</p></details>)}</div>
        </section>
        <p className="guia__data">Atualizado em {new Date(g.atualizado + "T12:00:00").toLocaleDateString("pt-BR")}.</p>
      </article>
      {venda(v) && <section className="secao secao--nevoa">
        <div className="wrap"><div className="grade grade--1"><CardViagem v={v} /></div></div>
      </section>}
    </>
  );
}
