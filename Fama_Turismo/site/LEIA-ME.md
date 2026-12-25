# Site Fama Turismo

Next.js 15 exportado como site estático (pasta `out/`). Pronto para Netlify (`netlify.toml`).

- `npm install` e `npm run dev` para editar; `npm run build` gera `out/`.
- Viagens, preços, roteiros e fotos: `lib/viagens.ts`. Basta editar e publicar de novo.
- Contatos, WhatsApp e depoimentos: `lib/contato.ts` (`DEPOIMENTOS_AUTORIZADOS` liga a seção).
- Campos opcionais de cada viagem em `lib/viagens.ts`. Só aparecem no site quando preenchidos com dado real: `vagas` (lugares que restam), `inscricoesAte` (último dia para reservar) e `sinal` (valor por pessoa para garantir a vaga).
- Viagem que já saiu deixa de ser vendida sozinha (`disponiveis()` na publicação e `components/Prazo.tsx` no aparelho de quem visita).
- Cadastur: preencha `cadastur` em `lib/contato.ts` e o número aparece no rodapé e na reserva.
- O site atende só pelo SAC. Para mostrar o número do guia de novo, troque `GUIA_NO_SITE` para `true` em `lib/contato.ts`.
- Links para divulgar: `/viagens/?gosto=praia` (ou `natureza`, `historia`, `parque`). Com `?de=insta`, `?de=tiktok` ou `?de=panfleto` no fim, a mensagem do WhatsApp chega dizendo de onde a pessoa veio.
- Feriados: `lib/feriados.ts`, página `/feriados-2027/`.
- Imagens do link no WhatsApp: `node ferramentas/og.mjs` depois de mudar uma viagem.
- Fotos em `public/fotos/` (as atuais são ilustrativas; trocar pelas fotos reais dos destinos).
- Perguntas prontas para o ChatGPT: textos em `lib/perguntas.ts`, tela em `components/Perguntar.tsx`. Usam os dados de `lib/viagens.ts`.
- Globo: `components/Globo.tsx`, com dados em `public/img/globo.json` (gerados por `ferramentas/globo.mjs`) e coordenadas em `lib/mapa.ts`.
- Mapa do Brasil: `lib/mapa.ts` (Natural Earth, domínio público).

Próximas fases: login e cadastro, painel administrativo, pagamento Mercado Pago (aguardando conta).
