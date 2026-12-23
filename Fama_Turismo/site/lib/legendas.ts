// Lugar exato mostrado em cada foto real. O que não está aqui aparece como "Foto ilustrativa".
const LEGENDAS: Record<string, string> = {
  "rio-sao-francisco": "Rio São Francisco", "canion-paulo-afonso": "Cânion do São Francisco, Paulo Afonso",
  "trancoso-aerea": "Trancoso, Porto Seguro", "arraial-dajuda-praia": "Arraial d'Ajuda", "arraial-dajuda-barco": "Arraial d'Ajuda", "porto-seguro-praia": "Porto Seguro",
  "prado-cumuruxatiba": "Cumuruxatiba, Prado", "natal-ponta-negra": "Ponta Negra, Natal", pipa: "Praia da Pipa",
  "recife-marco-zero": "Recife Antigo", "recife-casario": "Recife", "fortaleza-orla": "Orla de Fortaleza",
  "arraial-do-cabo": "Arraial do Cabo", buzios: "Búzios", "vitoria-aerea": "Vitória", "chapada-vale-do-pati": "Chapada Diamantina", "chapada-morro": "Chapada Diamantina",
  "maceio-pajucara": "Pajuçara, Maceió", "maceio-jangadas": "Maceió", "salvador-farol-da-barra": "Farol da Barra, Salvador", "salvador-pelourinho": "Pelourinho, Salvador", "salvador-itapua": "Farol de Itapuã, Salvador",
};
export const legenda = (foto: string) => LEGENDAS[foto.replace(/^\/fotos\//, "").replace(/\.jpg$/, "")] ?? "Foto ilustrativa";
