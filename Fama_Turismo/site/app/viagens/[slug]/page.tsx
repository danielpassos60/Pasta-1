import { notFound } from "next/navigation";
import type { Metadata } from "next";
import { VIAGENS, porSlug, disponiveis, emBreve, venda } from "@/lib/viagens";
import { legenda } from "@/lib/legendas";
import { Galeria } from "@/components/Galeria";
import { Cabeca } from "@/components/Cabeca";
import { Contagem } from "@/components/Contagem";
import { Destino } from "@/components/Destino";
import { ViuViagem } from "@/components/Cookies";
import { Reserva } from "@/components/Reserva";
import { BarraReserva } from "@/components/BarraReserva";
import { Resumo, Atalhos } from "@/components/Resumo";
import { UltimaVisita } from "@/components/UltimaViagem";
import { CardViagem } from "@/components/CardViagem";
import { Icone } from "@/components/Icones";
import { FALAR_COM_GUIA, waSac, waGuia } from "@/lib/contato";
import { og, ld, jsonLdViagem, jsonLdFaq, jsonLdMigalha, faqViagem } from "@/lib/seo";
import { guiaDaViagem } from "@/lib/guias";

export const dynamicParams = false;
export function generateStaticParams() { return VIAGENS.map((v) => ({ slug: v.slug })); }

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const v = porSlug((await params).slug);
  if (!v) return {};
  const desc = venda(v) ? `${v.tipo} saindo de Salvador · ${v.dataTexto} · a partir de R$ ${v.precoDesde}. ${v.destaque}` : `${v.tipo} para ${v.curto} saindo de Salvador (em breve). ${v.destaque}`;
  return { title: `${v.tipo} ${v.titulo} saindo de Salvador`, description: desc, alternates: { canonical: `/viagens/${v.slug}/` }, ...og(`/og/${v.slug}.jpg`, `/viagens/${v.slug}/`) };
}

export default async function PaginaViagem({ params }: { params: Promise<{ slug: string }> }) {
  const v = porSlug((await params).slug);
  if (!v) notFound();
  const outras = disponiveis().filter((x) => x.slug !== v.slug);
  const disp = venda(v);
  const breve = emBreve();
  const k = breve.findIndex((x) => x.slug === v.slug);
  const proximos = disp ? [] : [1, 2, 3].map((n) => breve[(k + n) % breve.length]);
  const faq = faqViagem(v);
  const guia = guiaDaViagem(v.slug);
  return (
    <>
      <ViuViagem viagem={v.titulo} valor={v.precoDesde} />
      <UltimaVisita v={{ slug: v.slug, titulo: v.titulo, data: disp ? v.dataTexto : undefined, ida: disp ? v.dataIda : undefined, foto: v.fotos[0] }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdViagem(v))} />
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdFaq(faq))} />
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdMigalha([["Início", "/"], disp ? ["Viagens", "/viagens/"] : ["Destinos", "/destinos/"], [v.titulo, `/viagens/${v.slug}/`]]))} />
      <Cabeca foto={v.fotos[0]} legenda={legenda(v.fotos[0])} atual={v.curto} pai={disp ? ["Viagens", "/viagens/"] : ["Destinos", "/destinos/"]} titulo={v.titulo} texto={v.destaque}>
        <div className="cabeca__info">
          <span>{v.tipo}, {v.estado}</span>
          {disp ? <><span>{v.dataTexto}</span><Contagem data={v.dataIda!} />{v.selo && <span className="on">{v.selo}</span>}</> : <span className="on">Em breve</span>}
        </div>
      </Cabeca>

      <div className="wrap" data-viagem={v.titulo}>
        {disp && <Resumo v={v} />}
        {disp && <Atalhos itens={[["O que inclui", "#inclui"], ["Roteiro", "#roteiro"], ["Preço e reserva", "#reservar"], ["O que conhecer", "#conhecer"], ["Dúvidas", "#duvidas"]]} />}
      </div>
      <div className={`wrap via ${disp ? "" : "via--solo"}`}>
        <div className="via__conteudo">
          <section>
            <h2>Sobre a viagem</h2>
            {v.descricao.map((p) => <p key={p}>{p}</p>)}
            {v.fotos.length > 1 && <Galeria fotos={v.fotos} titulo={v.titulo} />}
          </section>

          {disp ? (
            <>
              <section id="inclui">
                <h2>O que está incluso</h2>
                <ul className="lista lista--ok">{v.inclui!.map((i) => <li key={i}>{i}</li>)}</ul>
                {v.naoInclui && <><h3>Não incluso</h3><ul className="lista lista--nao">{v.naoInclui.map((i) => <li key={i}>{i}</li>)}</ul></>}
              </section>
              <section id="roteiro">
                <h2>Roteiro</h2>
                <ol className="roteiro">
                  {v.roteiro!.map((d) => <li key={d.dia + d.titulo}><span className="roteiro__dia">{d.dia}</span><div><h3>{d.titulo}</h3><p>{d.texto}</p></div></li>)}
                </ol>
              </section>
            </>
          ) : null}
        </div>
        {disp && <Reserva v={v} />}
        <div className="via__conteudo via__resto">
          {disp ? (
            <>
              <section id="conhecer">
                <h2>Pontos turísticos</h2>
                <div className="pontos">{v.pontos!.map((p) => <div key={p.nome}><Icone nome="embarque" size={26} /><h3>{p.nome}</h3><p>{p.texto}</p></div>)}</div>
              </section>
              <section>
                <h2>Onde comer</h2>
                <div className="pontos">{v.gastronomia!.map((p) => <div key={p.nome}><Icone nome="cafe" size={26} /><h3>{p.nome}</h3><p>{p.texto}</p></div>)}</div>
              </section>
              <section>
                <h2>Informações importantes</h2>
                <ul className="lista">{v.informacoes!.map((i) => <li key={i}>{i}</li>)}</ul>
                <a className="seta" href="/monte-sua-mala/">Monte sua mala para esta viagem</a>
              </section>
            </>
          ) : (
            <>
            <section>
              <h2>O que conhecer</h2>
              <div className="pontos">{v.pontos!.map((p) => <div key={p.nome}><Icone nome="embarque" size={26} /><h3>{p.nome}</h3><p>{p.texto}</p></div>)}</div>
            </section>
            <section className="aviso">
              <h2>Datas e preços em breve</h2>
              <p>Estamos preparando esta viagem. Deixe seu nome na lista e avisamos você primeiro quando abrirem as vendas.</p>
              <div className="cta__btns">
                <a className="btn btn--coral btn--lg" href={waSac(`Olá! Quero ser avisado quando abrir a viagem para *${v.titulo}*.`)} target="_blank" rel="noopener"><Icone nome="whatsapp" b="#142A43" size={22} />Quero ser avisado</a>
                <a className="btn btn--linha btn--lg" href={waGuia(`Olá! Tenho uma dúvida sobre a futura viagem para *${v.titulo}*.`)} target="_blank" rel="noopener">{FALAR_COM_GUIA}</a>
              </div>
            </section>
            </>
          )}

          <section id="duvidas">
            <h2>Perguntas frequentes</h2>
            <div className="faq">{faq.map(([p, r]) => <details key={p}><summary>{p}</summary><p>{r}</p></details>)}</div>
            <p className="via__guia">Quer pesquisar por conta própria? <a href={`/pergunte-ao-chatgpt/?viagem=${v.slug}`}>Monte sua pergunta para o ChatGPT</a></p>
            {guia && <p className="via__guia">Quer saber mais sobre o destino? <a href={`/guias/${guia.slug}/`}>Leia o guia: {guia.titulo}</a></p>}
          </section>
        </div>
      </div>

      {disp && <BarraReserva v={v} />}

      {proximos.length > 0 && (
        <section className="secao"><div className="wrap"><div className="titulo"><h2>Mais destinos em breve</h2></div><div className="mosaico mosaico--igual">{proximos.map((x) => <Destino key={x.slug} v={x} />)}</div></div></section>
      )}
      {outras.length > 0 && (
        <section className="secao secao--nevoa">
          <div className="wrap">
            <div className="titulo"><span className="kicker">Veja também</span><h2>Outras viagens</h2></div>
            <div className="grade">{outras.map((x) => <CardViagem key={x.slug} v={x} />)}
              <a className="outro" href="/destinos/"><b>Procura outro destino?</b><span>Veja o que vem por aí e peça para ser avisado quando a venda abrir.</span><i>Ver todos os destinos</i></a>
            </div>
          </div>
        </section>
      )}
    </>
  );
}
