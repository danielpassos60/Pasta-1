// O dia da publicação decide quais viagens ainda estão à venda (ver lib/viagens.ts).
const DIA_DA_PUBLICACAO = process.env.DIA_DA_PUBLICACAO || new Date().toLocaleDateString("en-CA", { timeZone: "America/Bahia" });

/** @type {import('next').NextConfig} */
export default { output: "export", trailingSlash: true, images: { unoptimized: true }, env: { DIA_DA_PUBLICACAO } };
