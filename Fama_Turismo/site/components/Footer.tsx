import { CONTATO, GUIA_NO_SITE, waSac, waGuia } from "@/lib/contato";
import { disponiveis } from "@/lib/viagens";
import { LinkCookies } from "./Cookies";
import { Logo } from "./Logo";
import { Icone } from "./Icones";

export function Footer() {
  return (
    <footer className="footer" id="contato">
      <div className="wrap footer__grid">
        <div>
          <Logo negativo altura={48} />
          <p className="footer__lema">{CONTATO.lema}.</p>
          <p className="footer__small">Excursões e bate-voltas saindo de Salvador, com ônibus, guia local e coordenador em todas as viagens.</p>
        </div>
        <div>
          <h2>Viagens</h2>
          {disponiveis().map((v) => <a key={v.slug} href={`/viagens/${v.slug}/`}>{v.titulo}</a>)}
          <a href="/viagens/">Todas as viagens</a>
          <a href="/#em-breve">Próximos destinos</a>
          <a href="/destinos/">Destinos no mapa</a>
        </div>
        <div>
          <h2>A Fama</h2>
          <a href="/sobre/">Sobre a agência</a>
          <a href="/como-funciona/">Como funciona</a>
          <a href="/monte-sua-mala/">Monte sua mala</a>
          <a href="/guias/">Guias de viagem</a>
          <a href="/feriados-2027/">Feriados de 2027</a>
          <a href="/duvidas/">Dúvidas frequentes</a>
          <a href="/pergunte-ao-chatgpt/">Pergunte ao ChatGPT</a>
          <a href="/entrar/">Entrar ou criar conta</a>
          <a href="/termos/">Termos de uso</a>
          <a href="/privacidade/">Política de privacidade</a>
          <LinkCookies />
        </div>
        <div>
          <h2>Atendimento</h2>
          <a href={waSac("Olá! Vim pelo site da Fama Turismo.")} target="_blank" rel="noopener"><Icone nome="whatsapp" a="#fff" b="#E77B59" size={18} />SAC {CONTATO.sac.exibir}</a>
          {GUIA_NO_SITE && <a href={waGuia("Olá! Tenho uma dúvida sobre uma viagem.")} target="_blank" rel="noopener"><Icone nome="guia" a="#fff" b="#E77B59" size={18} />Guia {CONTATO.guia.exibir}</a>}
          <a href={`mailto:${CONTATO.email}`}><Icone nome="email" a="#fff" b="#E77B59" size={18} />{CONTATO.email}</a>
          <a href={CONTATO.instagram.url} target="_blank" rel="noopener"><Icone nome="instagram" a="#fff" b="#E77B59" size={18} />{CONTATO.instagram.usuario}</a>
          <span className="footer__small">Embarques em Salvador, Bahia</span>
        </div>
      </div>
      <div className="wrap footer__base">
        <span>{CONTATO.razao} · CNPJ {CONTATO.cnpj}{CONTATO.cadastur && ` · Cadastur ${CONTATO.cadastur}`}</span>
        <span>Desenvolvido por <b>Daniel Passos · Estúdio Digital</b></span>
      </div>
    </footer>
  );
}
