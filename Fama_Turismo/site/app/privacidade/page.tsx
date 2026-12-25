import type { Metadata } from "next";
import { TEM_RASTREIO, GA4, META } from "@/lib/rastreio";
import { CONTATO } from "@/lib/contato";

export const metadata: Metadata = {
  title: "Política de privacidade",
  description: "Quais dados a Fama Turismo guarda no site, para que servem e como pedir a exclusão.",
  alternates: { canonical: "/privacidade/" },
};

export default function Privacidade() {
  return (
    <article className="wrap wrap--estreito prosa prosa--pag">
      <h1>Política de privacidade</h1>
      <p>Esta página explica quais dados o site da Fama Turismo guarda e o que fazemos com eles.</p>
      <h2>Se você só visita o site</h2>
      <p>Não pedimos cadastro. A lista da página Monte sua mala e a última viagem que você abriu ficam salvas apenas no seu aparelho.</p>
      <h2>Se você cria uma conta</h2>
      <p>Guardamos seu nome, e-mail, WhatsApp e data de nascimento. Os três primeiros identificam você no atendimento. A data de nascimento confirma que você é maior de 18 anos e ajuda a montar a lista de passageiros. A senha é protegida: ninguém da Fama consegue ver. As contas ficam no serviço de login da Netlify, empresa que hospeda o site, e um cookie mantém você conectado.</p>
      <h2>Se você fala com a gente pelo WhatsApp</h2>
      <p>O formulário de contato só monta a mensagem e abre o WhatsApp. O texto não fica guardado no site. Se você chegou por uma rede social ou por um buscador, o nome dele aparece no fim da mensagem, e você pode apagar antes de enviar.</p>
      <h2>Se você usa o Pergunte ao ChatGPT</h2>
      <p>A pergunta é montada no seu aparelho e não fica guardada no site. Ela só é enviada quando você toca em Abrir no ChatGPT. A partir daí, vale a política de privacidade da OpenAI, dona do serviço.</p>
      {TEM_RASTREIO && <>
        <h2 id="cookies">Se você aceita os cookies de medição</h2>
        <p>Usamos {[GA4 && "o Google Analytics", META && "o Meta Pixel (Facebook e Instagram)"].filter(Boolean).join(" e ")} para saber quais páginas e viagens são mais vistas, quantas pessoas pedem reserva ou criam conta e quais anúncios trazem visitas. Essas empresas recebem dados técnicos, como o tipo de aparelho, o endereço de internet e as páginas visitadas. Não enviamos seu nome, e-mail, telefone nem data de nascimento.</p>
        <p>Isso só acontece depois que você toca em Aceitar. Para mudar de ideia, toque em Escolher cookies, no fim de qualquer página, e depois em Recusar.</p>
      </>}
      <h2>Seus direitos</h2>
      <p>Pela Lei Geral de Proteção de Dados (LGPD), você pode pedir para ver, corrigir ou apagar seus dados. Escreva para <a href={`mailto:${CONTATO.email}`}>{CONTATO.email}</a>.</p>
      <h2>Responsável pelos dados</h2>
      <p>{CONTATO.razao}, CNPJ {CONTATO.cnpj}.</p>
    </article>
  );
}
