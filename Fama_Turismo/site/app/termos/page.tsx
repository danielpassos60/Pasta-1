import type { Metadata } from "next";
import { CONTATO, waSac } from "@/lib/contato";
import { DOC_CRIANCA, DOC_LEVE } from "@/lib/documentos";

export const metadata: Metadata = {
  title: "Termos de uso",
  description: "Regras para usar o site da Fama Turismo, reservar uma viagem, desistir da compra e viajar com menores.",
  alternates: { canonical: "/termos/" },
};

export default function Termos() {
  return (
    <article className="wrap wrap--estreito prosa prosa--pag">
      <h1>Termos de uso</h1>
      <p>Estas são as regras para usar o site e reservar viagens com a Fama Turismo. Atualizado em 26 de dezembro de 2026.</p>
      <h2>Quem somos</h2>
      <p>{CONTATO.razao}, CNPJ {CONTATO.cnpj}. Atendimento pelo WhatsApp {CONTATO.sac.exibir} e pelo e‑mail <a href={`mailto:${CONTATO.email}`}>{CONTATO.email}</a>.</p>
      <h2>Sua conta</h2>
      <p>Para criar conta é preciso ter 18 anos ou mais e informar dados verdadeiros. A senha é pessoal: não passe para ninguém. Se achar que alguém entrou na sua conta, troque a senha e avise o SAC.</p>
      <h2>Reserva e pagamento</h2>
      <p>O preço, a data, o roteiro e o que está incluso ficam na página de cada viagem. O pedido feito pelo site abre uma conversa com o SAC. A vaga só é garantida depois que o pagamento é confirmado.</p>
      <p>Hoje o pagamento é por Pix, sempre para o CNPJ {CONTATO.cnpj}. Antes de pagar, confira se o nome que aparece é o da Fama Turismo.</p>
      <h2 id="desistencia">Desistência</h2>
      <p>Quem compra pela internet ou pelo WhatsApp pode desistir em até 7 dias corridos depois da compra e receber de volta tudo o que pagou, como garante o artigo 49 do Código de Defesa do Consumidor. Depois desse prazo, valem as condições de cancelamento informadas pelo SAC na confirmação da reserva.</p>
      <p>Para desistir, <a href={waSac("Olá! Quero desistir de uma reserva.")} target="_blank" rel="noopener">escreva para o SAC</a> com seu nome completo e a viagem.</p>
      <h2>Mudanças na viagem</h2>
      <p>Se a Fama precisar mudar a data, o roteiro ou cancelar a viagem, avisamos pelo WhatsApp que você cadastrou. Os seus direitos seguem o Código de Defesa do Consumidor, inclusive a devolução do valor pago quando a viagem é cancelada por nós.</p>
      <h2>No dia do embarque</h2>
      <p>{DOC_LEVE} {DOC_CRIANCA}</p>
      <p>Chegue no horário combinado com o coordenador. Quem chega depois da saída do ônibus pode perder a viagem.</p>
      <h2>Crianças e adolescentes</h2>
      <p>Menores de 16 anos viajam com o pai, a mãe, o responsável legal ou um parente adulto próximo, como avós, irmãos e tios, com documento que prove o parentesco. Com outro adulto, é preciso levar autorização escrita dos pais ou do responsável, com firma reconhecida em cartório, e cópia dos documentos deles. Fale com o SAC antes de reservar.</p>
      <h2>Fotos e textos do site</h2>
      <p>A marca, os textos e as artes são da Fama Turismo e não podem ser usados sem autorização. Fotos com o aviso de ilustrativa não mostram o lugar exato da viagem.</p>
      <h2>Privacidade</h2>
      <p>Como cuidamos dos seus dados está na <a href="/privacidade/">Política de privacidade</a>.</p>
      <h2>Mudanças nestes termos</h2>
      <p>Podemos atualizar esta página. A data no começo mostra a última mudança. Para a sua reserva, valem os termos do dia da compra.</p>
    </article>
  );
}
