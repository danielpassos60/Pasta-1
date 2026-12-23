import { Carrossel } from "@/components/Carrossel";
import { ld, jsonLdFaq } from "@/lib/seo";
import { CardViagem, CardEmBreve } from "@/components/CardViagem";
import { Mapa } from "@/components/Mapa";
import { Icone } from "@/components/Icones";
import { VIAGENS, disponiveis, emBreve } from "@/lib/viagens";
import { CONTATO, DEPOIMENTOS, DEPOIMENTOS_AUTORIZADOS, waSac, waGuia } from "@/lib/contato";

const DIFERENCIAIS = [
  ["onibus", "Ônibus confortável", "Executivo, semi-leito ou double deck, sempre com ar-condicionado."],
  ["guia", "Guia local", "Quem conhece o destino mostra o melhor de cada lugar."],
  ["coordenador", "Coordenador no grupo", "Uma pessoa da Fama acompanha você do embarque à volta."],
  ["pulseira", "Pulseira de identificação", "Mais segurança e organização para todo o grupo."],
  ["embarque", "Saída de Salvador", "Embarque na Rodoviária de Salvador, sem complicação."],
  ["seguro", "Compra segura", "Pagamento para o CNPJ da empresa e atendimento pelo SAC."],
];

const PASSOS = [
  ["Escolha a viagem", "Veja datas, preços, roteiro e tudo o que está incluso."],
  ["Reserve pelo WhatsApp", "O SAC confirma a vaga e envia os dados do Pix para o CNPJ da Fama."],
  ["Embarque e aproveite", "No dia, é só chegar no ponto de embarque. O resto é com a gente."],
];

const FAQ = [
  ["Como faço para reservar?", "Escolha a viagem, clique em \"Reservar pelo WhatsApp\" e fale com o SAC. A vaga é confirmada depois do pagamento."],
  ["Quais as formas de pagamento?", "Hoje o pagamento é por Pix para o CNPJ 68.582.992/0001-46 (Fama Turismo). Em breve também com cartão pelo site."],
  ["De onde saem as viagens?", "As viagens saem de Salvador. O local e o horário exatos de embarque estão na página de cada viagem e são confirmados pelo coordenador."],
  ["Criança paga?", "Depende da viagem. No Xingó, por exemplo, crianças até 6 anos pagam R$ 50. As regras de cada viagem estão na página dela."],
  ["Posso tirar dúvidas antes de comprar?", `Claro! Fale com o guia pelo WhatsApp ${CONTATO.guia.exibir} para dúvidas sobre roteiro e destino.`],
  ["Quais documentos levar?", "Documento oficial com foto. Crianças precisam de certidão de nascimento ou RG."],
];

export default function Home() {
  const disp = disponiveis(), breve = emBreve();
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdFaq(FAQ as [string, string][]))} />
      <Carrossel viagens={disp} />

      <section className="faixa">
        <div className="wrap faixa__in">
          {[["onibus", "Ônibus com ar-condicionado"], ["guia", "Guia local"], ["coordenador", "Coordenador no grupo"], ["pulseira", "Pulseira de identificação"]].map(([i, t]) => (
            <span key={i}><Icone nome={i} a="#142A43" b="#E77B59" size={30} />{t}</span>
          ))}
        </div>
      </section>

      <section className="secao" id="viagens">
        <div className="wrap">
          <div className="titulo">
            <span className="kicker">Vendas abertas</span>
            <h2>Próximas viagens</h2>
            <p>Escolha seu próximo destino. Todas as viagens saem de Salvador.</p>
          </div>
          <div className="grade">{disp.map((v) => <CardViagem key={v.slug} v={v} />)}</div>
        </div>
      </section>

      <section className="secao secao--nevoa" id="mapa">
        <div className="wrap">
          <div className="titulo">
            <span className="kicker">Para onde vamos</span>
            <h2>Saindo de Salvador para o Brasil</h2>
            <p>Passe o mouse ou toque nos pontos para ver cada destino.</p>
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
          <div className="grade grade--eb">
            {breve.map((v) => <CardEmBreve key={v.slug} v={v} wa={waSac(`Olá! Quero ser avisado quando abrir a viagem para *${v.titulo}*.`)} />)}
          </div>
        </div>
      </section>

      <section className="secao secao--marinho">
        <div className="wrap">
          <div className="titulo titulo--claro">
            <span className="kicker">Por que viajar com a Fama</span>
            <h2>{CONTATO.lema}</h2>
          </div>
          <div className="dif">
            {DIFERENCIAIS.map(([i, t, d]) => (
              <div key={t} className="dif__item"><Icone nome={i} a="#fff" b="#E77B59" size={44} /><h3>{t}</h3><p>{d}</p></div>
            ))}
          </div>
        </div>
      </section>

      <section className="secao" id="como-funciona">
        <div className="wrap">
          <div className="titulo"><span className="kicker">Simples assim</span><h2>Como reservar</h2></div>
          <ol className="passos">
            {PASSOS.map(([t, d], k) => <li key={t}><span className="passos__n">{k + 1}</span><h3>{t}</h3><p>{d}</p></li>)}
          </ol>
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

      <section className="secao" id="duvidas">
        <div className="wrap wrap--estreito">
          <div className="titulo"><span className="kicker">Dúvidas</span><h2>Perguntas frequentes</h2></div>
          <div className="faq">
            {FAQ.map(([p, r]) => <details key={p}><summary>{p}</summary><p>{r}</p></details>)}
          </div>
        </div>
      </section>

      <section className="cta">
        <div className="wrap cta__in">
          <div>
            <h2>Bora viajar?</h2>
            <p>Fale com a gente e garanta sua vaga.</p>
          </div>
          <div className="cta__btns">
            <a className="btn btn--coral btn--lg" href={waSac("Olá! Quero reservar uma viagem com a Fama Turismo.")} target="_blank" rel="noopener"><Icone nome="whatsapp" a="#fff" b="#fff" size={22} />Reservar com o SAC</a>
            <a className="btn btn--branco btn--lg" href={waGuia("Olá! Tenho uma dúvida sobre as viagens.")} target="_blank" rel="noopener">Falar com o guia</a>
          </div>
        </div>
      </section>
    </>
  );
}
