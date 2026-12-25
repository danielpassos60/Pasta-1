export const CONTATO = {
  sac: { label: "SAC · compras e reservas", numero: "5571981127676", exibir: "(71) 98112-7676" },
  guia: { label: "Guia · dúvidas sobre as viagens", numero: "5571991012641", exibir: "(71) 99101-2641" },
  email: "atendimento@agenciafamaturismo.com.br",
  site: "famaturismooficial.com.br",
  instagram: { usuario: "@famaturismo_", url: "https://www.instagram.com/famaturismo_/" },
  cadastur: "", // número do Cadastur (Ministério do Turismo). Aparece no rodapé, em Sobre e na reserva quando for preenchido.
  cnpj: "68.582.992/0001-46",
  razao: "Fama Turismo Negócios e Eventos Ltda",
  lema: "A experiência começa antes do embarque",
};
export const wa = (numero: string, texto: string) =>
  `https://wa.me/${numero}?text=${encodeURIComponent(texto)}`;
export const waSac = (t: string) => wa(CONTATO.sac.numero, t);
// Convite para mandar a viagem aos amigos: abre o WhatsApp para a pessoa escolher com quem falar.
export const waAmigos = (t: string) => `https://wa.me/?text=${encodeURIComponent(t)}`;
// Para atender só pelo SAC, troque para false: o número do guia sai do site inteiro e as dúvidas passam a ir para o SAC.
export const GUIA_NO_SITE: boolean = true;
export const waGuia = (t: string) => wa(GUIA_NO_SITE ? CONTATO.guia.numero : CONTATO.sac.numero, t);
export const FALAR_COM_GUIA = GUIA_NO_SITE ? "Falar com o guia" : "Tirar uma dúvida";

// Depoimentos: só aparecem no site quando autorizados pelos clientes.
export const DEPOIMENTOS_AUTORIZADOS = false;
export const DEPOIMENTOS = [
  { nome: "Beatriz Salles", texto: "Foi uma experiência incrível! Desde o primeiro contato até o final da viagem, tudo foi muito bem organizado. A equipe é atenciosa, os destinos são maravilhosos e cada detalhe faz a diferença. Com certeza viajarei novamente com a Fama Turismo!" },
  { nome: "Ricardo Menezes", texto: "Uma empresa que realmente se preocupa com seus clientes. Atendimento excelente, organização impecável e muita atenção em todos os momentos. Viajar com a Fama Turismo é ter a tranquilidade de aproveitar cada destino sem preocupações." },
  { nome: "Camila Vasconcelos", texto: "Mais do que conhecer lugares novos, foi viver momentos especiais! A receptividade, o cuidado e a dedicação de toda a equipe tornaram essa viagem inesquecível. Já estou esperando a próxima!" },
  { nome: "Felipe Andrade", texto: "Foi minha primeira viagem com a Fama Turismo e superou minhas expectativas. Tudo muito organizado, desde as informações até a experiência no destino. Uma empresa que transmite confiança e faz a gente querer viajar mais vezes!" },
  { nome: "Mariana Carvalho", texto: "A viagem começa muito antes de chegar ao destino, e a Fama Turismo sabe exatamente disso. Atendimento, organização e cuidado em cada detalhe. Uma experiência que vale a pena repetir!" },
];
