// Itens da página "Monte sua mala". Cada viagem soma a lista básica com os itens dela.
export type Grupo = { nome: string; itens: string[] };

const BASE: Grupo[] = [
  { nome: "Documentos", itens: ["Documento ORIGINAL com foto (RG, CNH ou outro)", "Comprovante da reserva", "RG ou certidão de nascimento ORIGINAL das crianças"] },
  { nome: "Para o ônibus", itens: ["Casaco leve, por causa do ar-condicionado", "Travesseiro de pescoço", "Carregador e fone", "Garrafa de água", "Lanche"] },
  { nome: "Saúde e higiene", itens: ["Remédios de uso contínuo", "Protetor solar", "Repelente", "Escova e pasta de dente"] },
];

const EXTRA: Record<string, Grupo> = {
  "praia-do-saco-lagoa-dos-tambaquis": { nome: "Praia e lagoa", itens: ["Roupa de banho", "Toalha", "Chapéu ou boné", "Óculos de sol", "Chinelo", "Muda de roupa para a volta", "Sacola para roupa molhada"] },
  "canions-do-xingo-piranhas": { nome: "Rio e sertão", itens: ["Roupa de banho", "Toalha", "Tênis confortável para a Rota do Cangaço", "Boné ou chapéu", "Capinha à prova d'água para o celular", "Roupas leves para 3 dias", "Pijama"] },
  "porto-seguro-arraial-dajuda": { nome: "Praia e noite", itens: ["Roupa de banho", "Toalha", "Chinelo", "Roupa para a Passarela do Álcool", "Tênis para o Centro Histórico", "Roupas leves para 4 dias", "Pijama"] },
};

export const malaDaViagem = (slug: string): Grupo[] => [EXTRA[slug], ...BASE].filter(Boolean);
