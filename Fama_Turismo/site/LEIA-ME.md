# Site Fama Turismo

Next.js 15 exportado como site estático (pasta `out/`). Pronto para Netlify (`netlify.toml`).

- `npm install` e `npm run dev` para editar; `npm run build` gera `out/`.
- Viagens, preços, roteiros e fotos: `lib/viagens.ts`. Basta editar e publicar de novo.
- Contatos, WhatsApp e depoimentos: `lib/contato.ts` (`DEPOIMENTOS_AUTORIZADOS` liga a seção).
- Fotos em `public/fotos/` (as atuais são ilustrativas; trocar pelas fotos reais dos destinos).
- Perguntas prontas para o ChatGPT: textos em `lib/perguntas.ts`, tela em `components/Perguntar.tsx`. Usam os dados de `lib/viagens.ts`.
- Globo: `components/Globo.tsx`, com dados em `public/img/globo.json` (gerados por `ferramentas/globo.mjs`) e coordenadas em `lib/mapa.ts`.
- Mapa do Brasil: `lib/mapa.ts` (Natural Earth, domínio público).

Próximas fases: login e cadastro, painel administrativo, pagamento Mercado Pago (aguardando conta).
