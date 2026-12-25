import { Carrossel, SemViagens } from "@/components/Carrossel";
import { ld, jsonLdFaq } from "@/lib/seo";
import { Passagem } from "@/components/Passagem";
import { Destino } from "@/components/Destino";
import { Chamada } from "@/components/Chamada";
import { MalaDesenho } from "@/components/MalaDesenho";
import { Malinha } from "@/components/Malinha";
import { Rastro } from "@/components/Rastro";
import { Foto } from "@/components/Foto";
import { Interesses } from "@/components/Interesses";
import { Continuar } from "@/components/UltimaViagem";
import { Mapa } from "@/components/Mapa";
import { Icone } from "@/components/Icones";
import { VIAGENS, disponiveis, emBreve } from "@/lib/viagens";
import { CONTATO, DEPOIMENTOS, DEPOIMENTOS_AUTORIZADOS } from "@/lib/contato";
import { DIFERENCIAIS, PASSOS, FAQ } from "@/lib/conteudo";
import { GUIAS } from "@/lib/guias";

export default function Home() {
  const disp = disponiveis(), breve = emBreve();
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdFaq(FAQ))} />
      {disp.length ? <Carrossel viagens={disp} /> : <SemViagens />}

      <section className="faixa">
        <div className="wrap faixa__in">
          {[["onibus", "Ônibus com ar-condicionado"], ["guia", "Guia local"], ["coordenador", "Coordenador no grupo"], ["pulseira", "Pulseira de identificação"]].map(([i, t]) => (
            <span key={i}><Icone nome={i} a="#fff" b="#E77B59" size={30} />{t}</span>
          ))}
        </div>
      </section>

      <section className="secao" id="viagens">
        <div className="wrap">
          <Continuar />
          <div className="titulo">
            <span className="kicker">Vendas abertas</span>
            <h2>Próximas viagens</h2>
            <p>Escolha seu próximo destino. Todas as viagens saem de Salvador.</p>
          </div>
          <div className="passagens">{disp.map((v) => <Passagem key={v.slug} v={v} />)}</div>
          <a className="seta" href="/viagens/">Ver a agenda completa</a>
          <Interesses />
        </div>
      </section>

      <section className="ola">
        <div className="wrap ola__in">
          <Malinha pose="praia" tam={340} alt="Malinha, a mascote da Fama Turismo, de chapéu de palha e óculos escuros" />
          <div>
            <h2>Oi, eu sou a Malinha</h2>
            <p>Sou a mascote da Fama e viajo junto com você. Aqui no site eu ajudo a escolher o destino, arrumar a mala e tirar dúvidas.</p>
            <div className="cta__btns"><a className="btn btn--marinho btn--lg" href="/monte-sua-mala/">Arrumar a mala</a><a className="btn btn--branco btn--lg" href="/duvidas/">Tirar uma dúvida</a></div>
          </div>
        </div>
      </section>

      <section className="secao secao--nevoa" id="mapa">
        <div className="wrap">
          <div className="titulo">
            <span className="kicker">Para onde vamos</span>
            <h2>Saindo de Salvador para o Brasil</h2>
            <p>Gire o globo e toque nos pontos, ou escolha um destino na lista.</p>
          </div>
          <Mapa viagens={VIAGENS} />
        </div>
      </section>

      <section className="secao" id="em-breve">
        <div className="wrap">
          <div className="titulo">
            <span className="kicker">Em breve</span>
            <h2>Os próximos destinos da Fama</h2>
            <p>Datas e preços saem em breve. Clique em "Quero ser avisado" e fique sabendo primeiro.</p>
          </div>
          <div className="mosaico">{breve.map((v) => <Destino key={v.slug} v={v} />)}</div>
        </div>
      </section>

      <section className="porque">
        <div className="porque__foto"><Foto src="/fotos/amigos-estrada.jpg" alt="Grupo de amigos na estrada" sizes="(max-width: 1020px) 100vw, 46vw" /><span className="legenda">Foto ilustrativa</span></div>
        <div className="porque__txt">
          <span className="kicker">Por que viajar com a Fama</span>
          <h2>{CONTATO.lema}</h2>
          <div className="dif">
            {DIFERENCIAIS.map(([i, t, d]) => (
              <div key={t} className="dif__item"><Icone nome={i} a="#fff" b="#E77B59" size={40} /><div><h3>{t}</h3><p>{d}</p></div></div>
            ))}
          </div>
        </div>
      </section>

      <section className="secao" id="como-funciona">
        <div className="wrap">
          <div className="titulo"><span className="kicker">Simples assim</span><h2>Como reservar</h2></div>
          <div className="passos__cx">
            <Rastro className="passos__rastro" />
            <ol className="passos">
              {PASSOS.map(([t, d], k) => <li key={t}><span className="passos__n">{k + 1}</span><h3>{t}</h3><p>{d}</p></li>)}
            </ol>
          </div>
          <a className="seta" href="/como-funciona/">Ver cada etapa da viagem</a>
        </div>
      </section>

      <section className="convite">
        <div className="wrap convite__in">
          <div>
            <h2>Já pensou no que vai levar?</h2>
            <p>Escolha a viagem, marque o que já separou e mande a lista para o seu WhatsApp. A mala enche junto com você.</p>
            <a className="btn btn--marinho btn--lg" href="/monte-sua-mala/">Montar minha mala</a>
          </div>
          <MalaDesenho pct={58} />
        </div>
      </section>

      <section className="secao" id="guias">
        <div className="wrap">
          <div className="titulo"><h2>Leia antes de ir</h2><p>Guias com roteiro, dicas e respostas sobre cada destino.</p></div>
          <div className="leituras">
            {GUIAS.map((g) => <a key={g.slug} href={`/guias/${g.slug}/`}><Foto src={g.foto} alt="" sizes="(max-width: 720px) 100vw, 380px" /><h3>{g.titulo}</h3><p>{g.resumo}</p></a>)}
          </div>
        </div>
      </section>

      {DEPOIMENTOS_AUTORIZADOS && (
        <section className="secao secao--nevoa" id="depoimentos">
          <div className="wrap">
            <div className="titulo"><span className="kicker">Quem viajou recomenda</span><h2>Depoimentos</h2></div>
            <div className="dep">
              {DEPOIMENTOS.map((d) => <figure key={d.nome}><blockquote>{d.texto}</blockquote><figcaption>{d.nome}</figcaption></figure>)}
            </div>
          </div>
        </section>
      )}

      <section className="secao secao--nevoa" id="duvidas">
        <div className="wrap faq__cx">
          <div className="titulo"><span className="kicker">Dúvidas</span><h2>Perguntas frequentes</h2><a className="seta" href="/duvidas/">Ver todas as dúvidas</a></div>
          <div className="faq">
            {FAQ.map(([p, r]) => <details key={p}><summary>{p}</summary><p>{r}</p></details>)}
          </div>
        </div>
      </section>

      <Chamada />
    </>
  );
}
