// Fonte única dos dados das viagens. Para mudar preço, data ou foto, edite aqui.
// Fotos: fotos reais dos destinos do Pexels (licença livre, uso comercial permitido; créditos em CREDITOS_FOTOS.md).
// Onde está `ilustrativas: true` a foto não é do lugar exato. Troque pelas fotos reais da Fama
// colocando os arquivos em public/fotos/ e atualizando o campo `fotos`.

import { DOC_CRIANCA, DOC_LEVE } from "./documentos";

export type Opcao = { nome: string; preco: number; detalhe?: string; pessoas?: number }; // pessoas: quantas vão nesse preço (padrão 1)
export type DiaRoteiro = { dia: string; titulo: string; texto: string };

export type Viagem = {
  slug: string;
  status: "disponivel" | "em-breve";
  tipo: string; // Bate-volta, Excursão
  titulo: string;
  curto: string; // título curto para cards e mapa
  estado: string;
  destaque: string; // frase de efeito
  descricao: string[];
  selo?: string;
  fotos: string[];
  ilustrativas?: boolean;
  // somente para disponíveis
  dataIda?: string; // ISO
  dataVolta?: string; // ISO
  dataTexto?: string;
  saida?: string;
  embarque?: string;
  transporte?: string;
  precoDesde?: number;
  precoRotulo?: string;
  opcoes?: Opcao[];
  reserva?: string;
  sinal?: number; // valor por pessoa para garantir a vaga, só quando a agência confirmar
  vagas?: number; // lugares que restam de verdade. Vazio = o site não mostra nada
  inscricoesAte?: string; // ISO, último dia para reservar. Vazio = o site não mostra nada
  inclui?: string[];
  naoInclui?: string[];
  roteiro?: DiaRoteiro[];
  pontos?: { nome: string; texto: string }[];
  gastronomia?: { nome: string; texto: string }[];
  informacoes?: string[];
  icones?: string[]; // ícones de incluso mostrados no card
};

export const VIAGENS: Viagem[] = [
  {
    slug: "praia-do-saco-lagoa-dos-tambaquis",
    status: "disponivel",
    tipo: "Bate-volta",
    titulo: "Praia do Saco + Lagoa dos Tambaquis",
    curto: "Praia do Saco",
    estado: "SE",
    destaque: "Um dia inteiro de mar calmo, coqueiral e lagoa no litoral sul de Sergipe.",
    descricao: [
      "A Praia do Saco fica no litoral sul de Sergipe, perto da divisa com a Bahia. O mar é calmo, a faixa de areia é larga e o visual é de coqueiral e dunas.",
      "No mesmo dia visitamos a Lagoa dos Tambaquis, ótima para relaxar. É um bate-volta: saímos de Salvador às 5h da manhã e começamos a volta às 17h.",
    ],
    selo: "Vagas limitadas",
    fotos: ["/fotos/litoral-coqueiral.jpg", "/fotos/coqueiral-aereo.jpg", "/fotos/praia.jpg", "/fotos/por_do_sol.jpg"],
    ilustrativas: true,
    dataIda: "2027-02-21",
    dataVolta: "2027-02-21",
    dataTexto: "Domingo, 21 de fevereiro de 2027",
    saida: "Saída às 5h da manhã",
    embarque: "Terminal Rodoviário de Salvador",
    transporte: "Ônibus executivo com ar-condicionado",
    precoDesde: 175,
    precoRotulo: "individual",
    opcoes: [
      { nome: "Individual", preco: 175, detalhe: "1 pessoa" },
      { nome: "Casadinha", preco: 300, detalhe: "2 pessoas", pessoas: 2 },
    ],
    inclui: [
      "Transfer para a Praia do Saco",
      "Transfer para a Lagoa dos Tambaquis",
      "Ônibus executivo com ar-condicionado",
      "Guia local",
      "Coordenador de grupo",
      "Pulseira de identificação",
    ],
    naoInclui: ["Day use em ponto de apoio", "Passeio de buggy", "Alimentação e bebidas", "Despesas pessoais"],
    roteiro: [
      { dia: "5h", titulo: "Embarque em Salvador", texto: "Saída às 5h da manhã do Terminal Rodoviário de Salvador. Confirme com o coordenador do grupo a que horas chegar." },
      { dia: "Manhã", titulo: "Praia do Saco", texto: "Chegada e passeio de buggy (não incluso)." },
      { dia: "Tarde", titulo: "Lagoa dos Tambaquis", texto: "Transfer até a lagoa para curtir o fim de tarde." },
      { dia: "17h", titulo: "Retorno", texto: "Volta para Salvador." },
    ],
    pontos: [
      { nome: "Praia do Saco", texto: "Mar calmo, areia larga e coqueiral, no litoral sul de Sergipe." },
      { nome: "Lagoa dos Tambaquis", texto: "Lagoa para relaxar depois da praia." },
    ],
    gastronomia: [
      { nome: "Barracas de praia", texto: "Peixe frito, moqueca e caranguejo, típicos do litoral sergipano." },
      { nome: "Sabores de Sergipe", texto: "Experimente a queijadinha e o amendoim cozido vendidos na região." },
    ],
    informacoes: [
      DOC_LEVE,
      DOC_CRIANCA,
      "Pagamento por Pix para o CNPJ 68.582.992/0001-46 (Fama Turismo).",
      "Leve protetor solar, roupa de banho, toalha e uma muda de roupa para a volta.",
    ],
    icones: ["onibus", "ar_condicionado", "translado", "guia", "pulseira"],
  },
  {
    slug: "canions-do-xingo-piranhas",
    status: "disponivel",
    tipo: "Excursão",
    titulo: "Cânions do Xingó + Piranhas",
    curto: "Cânions do Xingó",
    estado: "AL",
    destaque: "Paredões de pedra sobre o Rio São Francisco e a cidade histórica de Piranhas, na Rota do Cangaço.",
    descricao: [
      "Os Cânions do Xingó são um dos cenários mais bonitos do Nordeste: paredões de pedra e água verde-esmeralda no Rio São Francisco.",
      "A viagem inclui hospedagem com café da manhã na cidade histórica de Piranhas, às margens do rio, e transfer para os passeios: a Rota do Cangaço, que conta a história de Lampião e Maria Bonita, e os Cânions do Xingó.",
    ],
    selo: "Reserve já",
    fotos: ["/fotos/rio-sao-francisco.jpg", "/fotos/canion-paulo-afonso.jpg"],
    dataIda: "2027-03-11",
    dataVolta: "2027-03-14",
    dataTexto: "11 a 14 de março de 2027",
    saida: "Concentração às 23h do dia 11/03",
    embarque: "Rodoviária de Salvador",
    transporte: "Ônibus semi-leito",
    precoDesde: 650,
    precoRotulo: "preço único",
    opcoes: [
      { nome: "Adulto", preco: 650 },
      { nome: "Criança até 6 anos", preco: 50 },
    ],
    reserva: "Reserve com R$ 50 por pessoa",
    sinal: 50,
    inclui: [
      "Transfer para os Cânions do Xingó",
      "Transfer para a Rota do Cangaço",
      "Ônibus semi-leito",
      "Hospedagem em pousada",
      "Café da manhã nos dias 13 e 14",
      "Água, suco e um brinde",
      "Guia local",
      "Coordenador de grupo",
      "Pulseira de identificação",
    ],
    naoInclui: ["Passeio de catamarã e ingressos não citados", "Almoço e jantar", "Despesas pessoais"],
    roteiro: [
      { dia: "11/03", titulo: "Embarque", texto: "Concentração às 23h na Rodoviária de Salvador e viagem noturna." },
      { dia: "12/03", titulo: "Cânions do Xingó", texto: "Chegada e visita aos Cânions do Xingó, no Rio São Francisco." },
      { dia: "13/03", titulo: "Piranhas e Rota do Cangaço", texto: "Café da manhã, centro histórico de Piranhas e Rota do Cangaço." },
      { dia: "14/03", titulo: "Retorno", texto: "Café da manhã e volta para Salvador." },
    ],
    pontos: [
      { nome: "Cânions do Xingó", texto: "Paredões de rocha e águas esverdeadas do Rio São Francisco." },
      { nome: "Centro histórico de Piranhas", texto: "Casario colorido às margens do rio, tombado pelo patrimônio histórico." },
      { nome: "Rota do Cangaço", texto: "Trilha até a Grota de Angico, onde terminou a história de Lampião." },
    ],
    gastronomia: [
      { nome: "Peixe do São Francisco", texto: "Surubim e tilápia preparados na beira do rio." },
      { nome: "Comida sertaneja", texto: "Carne de sol, macaxeira e queijo coalho." },
    ],
    informacoes: [
      DOC_LEVE,
      DOC_CRIANCA,
      "Crianças até 6 anos pagam R$ 50.",
      "Use tênis confortável para a Rota do Cangaço e leve boné e protetor solar.",
    ],
    icones: ["onibus", "hospedagem", "cafe", "guia", "coordenador"],
  },
  {
    slug: "porto-seguro-arraial-dajuda",
    status: "disponivel",
    tipo: "Excursão",
    titulo: "Porto Seguro + Eco Parque de Arraial d'Ajuda",
    curto: "Porto Seguro",
    estado: "BA",
    destaque: "Praias, centro histórico, Arraial d'Ajuda e as noites da Passarela do Álcool.",
    descricao: [
      "Quatro dias em Porto Seguro, onde o Brasil começou: praias de água morna, o centro histórico na Cidade Alta e a famosa Passarela do Álcool à noite.",
      "Inclui dia no Eco Parque de Arraial d'Ajuda e visita à igreja de Nossa Senhora d'Ajuda, com uma das vistas mais bonitas do litoral.",
    ],
    selo: "Lançamento",
    fotos: ["/fotos/trancoso-aerea.jpg", "/fotos/arraial-dajuda-praia.jpg", "/fotos/arraial-dajuda-barco.jpg", "/fotos/porto-seguro-praia.jpg"],
    dataIda: "2027-04-29",
    dataVolta: "2027-05-02",
    dataTexto: "29 de abril a 2 de maio de 2027",
    embarque: "Salvador (local confirmado na reserva)",
    transporte: "Ônibus de luxo double deck",
    precoDesde: 799,
    precoRotulo: "por pessoa",
    opcoes: [{ nome: "Por pessoa", preco: 799 }],
    inclui: [
      "Hotel com café da manhã",
      "Ônibus de luxo double deck",
      "Guia local",
      "Coordenador de grupo",
      "Pulseira de identificação",
    ],
    naoInclui: ["Ingresso do Eco Parque", "Travessia de balsa", "Transporte local", "Almoço e jantar", "Despesas pessoais"],
    roteiro: [
      { dia: "29/04", titulo: "Embarque", texto: "Saída de Salvador rumo a Porto Seguro." },
      { dia: "30/04", titulo: "Eco Parque e Arraial d'Ajuda", texto: "Dia no Eco Parque de Arraial d'Ajuda (ingresso não incluso) e visita à igreja de Arraial." },
      { dia: "01/05", titulo: "Centro Histórico e Coroa Vermelha", texto: "Passeio pelo Centro Histórico de Porto Seguro e por Coroa Vermelha." },
      { dia: "02/05", titulo: "Manhã livre e retorno", texto: "Manhã livre e volta para Salvador depois do almoço." },
    ],
    pontos: [
      { nome: "Passarela do Álcool", texto: "Noites livres para curtir o point mais famoso de Porto Seguro." },
      { nome: "Centro Histórico", texto: "Cidade Alta, com o marco do descobrimento e igrejas do século XVI." },
      { nome: "Coroa Vermelha", texto: "Local da primeira missa do Brasil e do artesanato indígena pataxó." },
      { nome: "Arraial d'Ajuda", texto: "Igreja de Nossa Senhora d'Ajuda, ruas charmosas e o Eco Parque." },
    ],
    gastronomia: [
      { nome: "Frutos do mar", texto: "Moqueca baiana, camarão e peixe grelhado nas barracas de praia." },
      { nome: "Passarela do Álcool", texto: "Capeta, a bebida típica, e barraquinhas de comida a noite toda." },
    ],
    informacoes: [
      DOC_LEVE,
      DOC_CRIANCA,
      "As noites são livres para aproveitar a Passarela do Álcool.",
      "O ingresso do Eco Parque, a travessia de balsa e o transporte local são pagos à parte.",
    ],
    icones: ["onibus", "hospedagem", "cafe", "guia", "coordenador"],
  },
  // ---------------- EM BREVE ----------------
  { slug: "prado-alcobaca", status: "em-breve", tipo: "Excursão", titulo: "Prado e Alcobaça", curto: "Prado e Alcobaça", estado: "BA", destaque: "Falésias, praias tranquilas e a porta de entrada para Abrolhos.", descricao: ["No extremo sul da Bahia, Prado e Alcobaça têm praias de falésias coloridas, mar calmo e clima de cidade pequena."], fotos: ["/fotos/prado-cumuruxatiba.jpg"], pontos: [{ nome: "Cumuruxatiba", texto: "Vila de pescadores em Prado, com mar calmo e pôr do sol na areia." }, { nome: "Praia do Tororão", texto: "Falésias coloridas e uma queda d'água que chega perto do mar." }, { nome: "Barra do Cahy", texto: "Encontro de rio e mar, lembrado como um dos primeiros pontos avistados pelos portugueses em 1500." }, { nome: "Alcobaça", texto: "Cidade tranquila, de praias largas e casario antigo." }] },
  { slug: "natal", status: "em-breve", tipo: "Excursão", titulo: "Natal", curto: "Natal", estado: "RN", destaque: "Dunas, Ponta Negra e o Morro do Careca.", descricao: ["A Cidade do Sol tem dunas de Genipabu, a praia de Ponta Negra com o Morro do Careca e lagoas de água cristalina."], fotos: ["/fotos/natal-ponta-negra.jpg", "/fotos/pipa.jpg"], pontos: [{ nome: "Morro do Careca", texto: "A duna cartão-postal, no canto da praia de Ponta Negra." }, { nome: "Dunas de Genipabu", texto: "Dunas e lagoa ao norte de Natal, famosas pelos passeios de buggy." }, { nome: "Forte dos Reis Magos", texto: "Fortaleza em forma de estrela, na foz do Rio Potengi." }, { nome: "Praia da Pipa", texto: "Falésias, enseadas e uma vila animada, no litoral sul do estado." }] },
  { slug: "recife-carneiros-porto-de-galinhas", status: "em-breve", tipo: "Excursão", titulo: "Recife, Praia dos Carneiros e Porto de Galinhas", curto: "Recife e Porto de Galinhas", estado: "PE", destaque: "Piscinas naturais, a igrejinha dos Carneiros e o frevo de Recife.", descricao: ["Piscinas naturais de Porto de Galinhas, a igrejinha à beira-mar da Praia dos Carneiros e a cultura de Recife e Olinda."], fotos: ["/fotos/recife-marco-zero.jpg", "/fotos/recife-casario.jpg"], pontos: [{ nome: "Recife Antigo", texto: "O Marco Zero e os prédios coloridos à beira do rio." }, { nome: "Olinda", texto: "Ladeiras, igrejas e ateliês no centro histórico, Patrimônio Mundial." }, { nome: "Porto de Galinhas", texto: "Piscinas naturais que aparecem na maré baixa, com passeio de jangada." }, { nome: "Praia dos Carneiros", texto: "Coqueiral e a igrejinha de São Benedito, na beira da areia." }] },
  { slug: "caldas-novas", status: "em-breve", tipo: "Excursão", titulo: "Caldas Novas", curto: "Caldas Novas", estado: "GO", destaque: "Águas quentes naturais e parques aquáticos.", descricao: ["Parques aquáticos e piscinas de águas quentes naturais para toda a família."], fotos: ["/fotos/cachoeira.jpg"], ilustrativas: true, pontos: [{ nome: "Parques de águas quentes", texto: "Piscinas naturalmente aquecidas, toboáguas e áreas para crianças." }, { nome: "Serra de Caldas", texto: "Parque estadual com trilhas, mirantes e cachoeiras do Cerrado." }, { nome: "Lago Corumbá", texto: "Passeios de barco e fim de tarde na água." }] },
  { slug: "beach-park", status: "em-breve", tipo: "Excursão", titulo: "Beach Park", curto: "Beach Park", estado: "CE", destaque: "Um dos parques aquáticos mais famosos do Brasil, em Fortaleza.", descricao: ["Toboáguas radicais, piscinas de ondas e a praia do Porto das Dunas, em Aquiraz, pertinho de Fortaleza."], fotos: ["/fotos/fortaleza-orla.jpg"], ilustrativas: true, pontos: [{ nome: "Parque aquático", texto: "Toboáguas radicais, piscina de ondas e áreas para crianças." }, { nome: "Praia do Porto das Dunas", texto: "A praia em frente ao parque, em Aquiraz." }, { nome: "Fortaleza", texto: "A Beira-Mar, a feira de artesanato e o pôr do sol na orla." }] },
  { slug: "aracaju-hotel-fazenda-boa-luz", status: "em-breve", tipo: "Excursão", titulo: "Aracaju + Hotel Fazenda Boa Luz", curto: "Aracaju", estado: "SE", destaque: "Orla de Atalaia e dias de descanso no Hotel Fazenda Boa Luz.", descricao: ["A orla de Atalaia, a Passarela do Caranguejo e a tranquilidade do Hotel Fazenda Boa Luz."], fotos: ["/fotos/passarela.jpg"], ilustrativas: true, pontos: [{ nome: "Orla de Atalaia", texto: "Calçadão largo, lagos, quadras e os arcos da orla." }, { nome: "Passarela do Caranguejo", texto: "A rua dos restaurantes de caranguejo e frutos do mar." }, { nome: "Hotel Fazenda Boa Luz", texto: "Dias de campo e descanso em Laranjeiras, perto de Aracaju." }] },
  { slug: "cabo-frio-arraial-do-cabo-buzios", status: "em-breve", tipo: "Excursão", titulo: "Cabo Frio, Arraial do Cabo e Búzios", curto: "Região dos Lagos", estado: "RJ", destaque: "O Caribe brasileiro na Região dos Lagos.", descricao: ["Água azul-turquesa em Arraial do Cabo, as dunas de Cabo Frio e o charme da Rua das Pedras em Búzios."], fotos: ["/fotos/buzios.jpg", "/fotos/arraial-do-cabo.jpg"], pontos: [{ nome: "Arraial do Cabo", texto: "Prainhas do Pontal do Atalaia e água azul-turquesa." }, { nome: "Cabo Frio", texto: "Praia do Forte, dunas brancas e o Forte São Mateus." }, { nome: "Búzios", texto: "Praias pequenas, a Orla Bardot e as noites da Rua das Pedras." }] },
  { slug: "vitoria-vila-velha", status: "em-breve", tipo: "Excursão", titulo: "Vitória e Vila Velha", curto: "Vitória e Vila Velha", estado: "ES", destaque: "Convento da Penha, praias e a moqueca capixaba.", descricao: ["O Convento da Penha, a Praia da Costa, a fábrica de chocolates Garoto e a moqueca capixaba."], fotos: ["/fotos/vitoria-aerea.jpg"], pontos: [{ nome: "Convento da Penha", texto: "No alto do morro em Vila Velha, com vista para toda a baía." }, { nome: "Praia da Costa", texto: "A praia urbana mais famosa de Vila Velha." }, { nome: "Fábrica da Garoto", texto: "A casa do chocolate capixaba, com loja e museu." }, { nome: "Moqueca capixaba", texto: "Feita na panela de barro, sem dendê nem leite de coco." }] },
  { slug: "chapada-diamantina", status: "em-breve", tipo: "Excursão", titulo: "Chapada Diamantina", curto: "Chapada Diamantina", estado: "BA", destaque: "Cachoeiras, grutas e o pôr do sol no Morro do Pai Inácio.", descricao: ["Trilhas, a Cachoeira da Fumaça, poços de água azul e o pôr do sol no Morro do Pai Inácio."], fotos: ["/fotos/chapada-vale-do-pati.jpg", "/fotos/chapada-morro.jpg"], pontos: [{ nome: "Morro do Pai Inácio", texto: "O pôr do sol mais famoso da Chapada." }, { nome: "Cachoeira da Fumaça", texto: "Uma das mais altas do Brasil, vista de cima depois da trilha." }, { nome: "Poços Azul e Encantado", texto: "Água transparente dentro de grutas, com raios de sol em parte do ano." }, { nome: "Lençóis", texto: "Ruas de pedra e casario do tempo do garimpo." }] },
  { slug: "maceio", status: "em-breve", tipo: "Excursão", titulo: "Maceió", curto: "Maceió", estado: "AL", destaque: "Piscinas naturais de Pajuçara e mar verde-esmeralda.", descricao: ["Piscinas naturais de Pajuçara, a Praia do Francês e as águas verdes da capital alagoana."], fotos: ["/fotos/maceio-pajucara.jpg", "/fotos/maceio-jangadas.jpg"], pontos: [{ nome: "Piscinas de Pajuçara", texto: "Jangadas levam às piscinas naturais na maré baixa." }, { nome: "Praia do Francês", texto: "Um lado de mar calmo, outro de ondas para surfe." }, { nome: "Praia do Gunga", texto: "Coqueiral entre a lagoa e o mar, com mirante na chegada." }, { nome: "Pontal da Barra", texto: "Bairro de rendeiras, ideal para comprar o filé alagoano." }] },
];

// Viagem que já saiu deixa de ser vendida sozinha: aqui quando o site é publicado e, entre uma publicação e outra, em components/Prazo.tsx.
const HOJE = process.env.DIA_DA_PUBLICACAO!; // definido em next.config.mjs
export const disponiveis = () => VIAGENS.filter((v) => v.status === "disponivel" && v.dataIda! >= HOJE);
export const venda = (v: Viagem) => v.status === "disponivel" && v.dataIda! >= HOJE;
export const dias = (v: Viagem) => Math.round((Date.parse(v.dataVolta!) - Date.parse(v.dataIda!)) / 864e5) + 1;
export const emBreve = () => VIAGENS.filter((v) => v.status === "em-breve");
export const porSlug = (s: string) => VIAGENS.find((v) => v.slug === s);

// O que a pessoa quer viver. Cada destino está aqui por causa dos pontos turísticos da página dele.
export const INTERESSES: { id: string; nome: string; frase: string; foto: string; slugs: string[] }[] = [
  { id: "praia", nome: "Praia e sol", frase: "Mar calmo, coqueiral e piscinas naturais.", foto: "/fotos/arraial-do-cabo.jpg", slugs: ["praia-do-saco-lagoa-dos-tambaquis", "porto-seguro-arraial-dajuda", "prado-alcobaca", "natal", "recife-carneiros-porto-de-galinhas", "beach-park", "aracaju-hotel-fazenda-boa-luz", "cabo-frio-arraial-do-cabo-buzios", "vitoria-vila-velha", "maceio"] },
  { id: "natureza", nome: "Rio, serra e trilha", frase: "Cânions, cachoeiras e mirantes.", foto: "/fotos/chapada-morro.jpg", slugs: ["canions-do-xingo-piranhas", "chapada-diamantina", "caldas-novas"] },
  { id: "historia", nome: "História e cultura", frase: "Centros históricos, igrejas e casarios.", foto: "/fotos/recife-casario.jpg", slugs: ["canions-do-xingo-piranhas", "porto-seguro-arraial-dajuda", "recife-carneiros-porto-de-galinhas", "vitoria-vila-velha", "chapada-diamantina", "natal"] },
  { id: "parque", nome: "Parques e diversão", frase: "Toboáguas, águas quentes e dias em família.", foto: "/fotos/porto-seguro-praia.jpg", slugs: ["porto-seguro-arraial-dajuda", "beach-park", "caldas-novas"] },
];

// Chave usada no mapa
export const PONTO_DO_MAPA: Record<string, string> = {
  "praia-do-saco-lagoa-dos-tambaquis": "praia-do-saco",
  "canions-do-xingo-piranhas": "xingo",
  "porto-seguro-arraial-dajuda": "porto-seguro",
  "prado-alcobaca": "prado-alcobaca",
  natal: "natal",
  "recife-carneiros-porto-de-galinhas": "recife",
  "caldas-novas": "caldas-novas",
  "beach-park": "beach-park",
  "aracaju-hotel-fazenda-boa-luz": "aracaju",
  "cabo-frio-arraial-do-cabo-buzios": "cabo-frio",
  "vitoria-vila-velha": "vitoria",
  "chapada-diamantina": "chapada-diamantina",
  maceio: "maceio",
};

export const brl = (n: number) => n.toLocaleString("pt-BR", { minimumFractionDigits: 0 });
