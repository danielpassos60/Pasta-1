// Guias de destino: conteúdo que responde ao que as pessoas perguntam ao Google e às IAs
// ("como ir ao Xingó saindo de Salvador", "o que fazer em Porto Seguro"), terminando na viagem da Fama.
// Revise datas e informações práticas antes de cada temporada.

export type Guia = {
  slug: string;
  viagem: string; // slug da viagem em lib/viagens.ts
  titulo: string;
  resumo: string; // descrição para Google/IA (até ~160 caracteres)
  foto: string;
  atualizado: string; // ISO
  secoes: { titulo: string; paragrafos: string[] }[];
  faq: [string, string][];
};

export const GUIAS: Guia[] = [
  {
    slug: "canions-do-xingo-saindo-de-salvador",
    viagem: "canions-do-xingo-piranhas",
    titulo: "Cânions do Xingó saindo de Salvador: guia completo",
    resumo: "Como ir aos Cânions do Xingó e a Piranhas saindo de Salvador, o que fazer, quando ir, o que levar e quanto custa a excursão.",
    foto: "/fotos/rio-sao-francisco.jpg",
    atualizado: "2026-12-26",
    secoes: [
      {
        titulo: "Onde ficam os Cânions do Xingó",
        paragrafos: [
          "Os Cânions do Xingó ficam no Rio São Francisco, na divisa entre Alagoas e Sergipe. Os paredões de pedra e a água verde-esmeralda formam um dos cenários mais bonitos do Nordeste.",
          "Bem perto está Piranhas (AL), cidade histórica às margens do rio, com casario colorido tombado pelo patrimônio histórico nacional.",
        ],
      },
      {
        titulo: "Como ir saindo de Salvador",
        paragrafos: [
          "O jeito mais prático é em excursão de ônibus: a viagem é feita à noite, você chega descansado e não precisa se preocupar com estrada, hospedagem ou transfers.",
          "A Fama Turismo organiza a excursão Cânions do Xingó + Piranhas saindo da Rodoviária de Salvador, com ônibus semi-leito, pousada com café da manhã, guia local e coordenador de grupo.",
        ],
      },
      {
        titulo: "O que fazer no Xingó e em Piranhas",
        paragrafos: [
          "Passeio de barco ou catamarã pelos cânions, com paradas para banho no Rio São Francisco.",
          "Caminhar pelo centro histórico de Piranhas, ver o pôr do sol na beira do rio e provar o peixe do São Francisco.",
          "Fazer a Rota do Cangaço até a Grota de Angico, onde Lampião e Maria Bonita foram mortos em 1938.",
        ],
      },
      {
        titulo: "Quando ir e o que levar",
        paragrafos: [
          "A região é de clima semiárido: chove pouco e faz sol e calor quase o ano inteiro, então dá para ir em qualquer época.",
          "Leve protetor solar, boné, roupa de banho, tênis confortável para a trilha da Rota do Cangaço e documento original (RG, CNH ou identidade profissional).",
        ],
      },
    ],
    faq: [
      ["Dá para fazer o Xingó em bate-volta saindo de Salvador?", "Não é o ideal: a distância é grande. O melhor é uma excursão de alguns dias, com viagem noturna e hospedagem perto dos cânions, como a da Fama Turismo."],
      ["O passeio de catamarã está incluso na excursão da Fama?", "Não. A excursão inclui transfers para os Cânions do Xingó e para a Rota do Cangaço, hospedagem, café da manhã, guia e coordenador. O catamarã e ingressos são pagos à parte."],
      ["Criança paga?", "Na excursão da Fama Turismo para o Xingó, crianças até 6 anos pagam R$ 50."],
    ],
  },
  {
    slug: "praia-do-saco-sergipe-bate-volta-salvador",
    viagem: "praia-do-saco-lagoa-dos-tambaquis",
    titulo: "Praia do Saco (SE): bate-volta saindo de Salvador",
    resumo: "Guia da Praia do Saco, no litoral sul de Sergipe: como é a praia, o que fazer, o que levar e o bate-volta saindo de Salvador.",
    foto: "/fotos/litoral-coqueiral.jpg",
    atualizado: "2026-12-26",
    secoes: [
      {
        titulo: "Como é a Praia do Saco",
        paragrafos: [
          "A Praia do Saco fica no município de Estância, no litoral sul de Sergipe, perto da divisa com a Bahia. Tem mar calmo, faixa de areia larga, coqueiral e dunas.",
          "É uma praia tranquila, boa para famílias e para quem quer passar o dia na beira do mar, longe da agitação das praias urbanas.",
        ],
      },
      {
        titulo: "Bate-volta saindo de Salvador",
        paragrafos: [
          "Dá para conhecer a Praia do Saco em um dia: no bate-volta da Fama, o ônibus sai de Salvador às 5h da manhã e começa a volta às 17h.",
          "No bate-volta da Fama Turismo o dia inclui também a Lagoa dos Tambaquis, com ônibus executivo com ar-condicionado, guia local e coordenador de grupo.",
        ],
      },
      {
        titulo: "O que levar",
        paragrafos: [
          "Protetor solar, roupa de banho, toalha, chapéu ou boné, uma muda de roupa para a volta e documento original (RG, CNH ou identidade profissional).",
          "Nas barracas da praia há peixe frito, moqueca e caranguejo. Alimentação, day use em ponto de apoio e passeio de buggy não estão inclusos no bate-volta.",
        ],
      },
    ],
    faq: [
      ["A Praia do Saco é na Bahia ou em Sergipe?", "Em Sergipe, no município de Estância, bem perto da divisa com a Bahia."],
      ["Quanto custa o bate-volta para a Praia do Saco saindo de Salvador?", "Na Fama Turismo: R$ 175 individual ou R$ 300 a casadinha (2 pessoas)."],
      ["O mar é bom para crianças?", "A Praia do Saco é conhecida pelo mar calmo, mas crianças devem estar sempre acompanhadas de um adulto na água."],
    ],
  },
  {
    slug: "porto-seguro-excursao-saindo-de-salvador",
    viagem: "porto-seguro-arraial-dajuda",
    titulo: "Porto Seguro e Arraial d'Ajuda saindo de Salvador: guia da excursão",
    resumo: "O que fazer em Porto Seguro e Arraial d'Ajuda, quando ir, onde comer e como é a excursão de ônibus saindo de Salvador.",
    foto: "/fotos/trancoso-aerea.jpg",
    atualizado: "2026-12-26",
    secoes: [
      {
        titulo: "Por que ir a Porto Seguro",
        paragrafos: [
          "Porto Seguro, no sul da Bahia, é onde os portugueses chegaram em 1500. A cidade junta história, praias de água morna e uma vida noturna famosa.",
          "Do outro lado do Rio Buranhém, a poucos minutos de balsa, fica Arraial d'Ajuda, com ruas charmosas, falésias e praias bonitas. Mais ao sul está Trancoso.",
        ],
      },
      {
        titulo: "O que fazer",
        paragrafos: [
          "Centro Histórico (Cidade Alta): o marco do descobrimento, igrejas antigas e uma vista linda do mar.",
          "Coroa Vermelha: local da primeira missa no Brasil, com artesanato indígena pataxó.",
          "Arraial d'Ajuda: a igreja de Nossa Senhora d'Ajuda, as ruas do centrinho e o Eco Parque de Arraial d'Ajuda, parque aquático à beira-mar.",
          "Passarela do Álcool: o point das noites de Porto Seguro, com bares, artesanato e a bebida típica, o capeta.",
        ],
      },
      {
        titulo: "Quando ir",
        paragrafos: [
          "Faz calor o ano inteiro. Entre abril e julho chove com mais frequência, mas os dias de sol continuam comuns. Feriados prolongados, como o 1º de maio, são ótimos para uma viagem de quatro dias.",
        ],
      },
      {
        titulo: "Como é a excursão saindo de Salvador",
        paragrafos: [
          "A Fama Turismo leva você de Salvador a Porto Seguro em ônibus de luxo double deck, com hotel e café da manhã, guia local e coordenador de grupo. As noites ficam livres para aproveitar a Passarela do Álcool.",
        ],
      },
    ],
    faq: [
      ["O ingresso do Eco Parque está incluso?", "Não. Na excursão da Fama Turismo o ingresso do Eco Parque de Arraial d'Ajuda é comprado à parte."],
      ["Como chegar de Porto Seguro a Arraial d'Ajuda?", "De balsa, atravessando o Rio Buranhém. A travessia é curta e não está inclusa na excursão. A visita a Arraial d'Ajuda faz parte do roteiro da excursão da Fama Turismo."],
      ["Quanto custa a excursão para Porto Seguro saindo de Salvador?", "Na Fama Turismo, R$ 799 por pessoa, com hotel e café da manhã, ônibus double deck, guia e coordenador."],
    ],
  },
];

export const guiaPorSlug = (s: string) => GUIAS.find((g) => g.slug === s);
export const guiaDaViagem = (viagem: string) => GUIAS.find((g) => g.viagem === viagem);
