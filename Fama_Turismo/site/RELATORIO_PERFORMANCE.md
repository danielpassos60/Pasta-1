# Relatório de performance do site (23/12/2026)

Ponto de restauração: commit `143ecc6`, a versão antes da otimização. Para voltar: `git checkout 143ecc6 -- Fama_Turismo/site`.

## Medições (Lighthouse 12, servidor com compressão e cache iguais aos do Netlify)

| Página | Performance | LCP | Peso total | Acessibilidade |
|---|---|---|---|---|
| Home, celular | 98 → 97 (variação normal) | 2,2 s → 2,4 s | 1.461 KB → 490 KB | 90 → 96 |
| Viagem Xingó, celular | **76 → 97** | **6,3 s → 2,5 s** | 1.450 KB → 356 KB | 91 → 96 |
| Home, computador | 100 → 100 | 0,6 s → 0,6 s | 4.117 KB → 1.082 KB | 90 → 96 |

Na home do celular, nota e LCP ficaram praticamente iguais: a diferença está dentro da variação normal entre medições. O ganho ali é de peso (cerca de 3 vezes menos).

CLS = 0 em todas as páginas (nenhum salto de layout). SEO e boas práticas = 100.

## O que foi feito
1. Fotos em WebP, em 3 tamanhos (480/960/1600). O navegador baixa só o tamanho certo para a tela; o JPG fica de reserva (`components/Foto.tsx`).
2. A 1ª foto do carrossel carrega com prioridade; as outras entram depois que a página abriu. Na galeria, a 1ª foto tem prioridade e as demais carregam sob demanda.
3. width/height em todas as imagens e no logo, para não haver salto de layout.
4. O contorno do mapa do Brasil saiu do JavaScript para um arquivo SVG separado (21 KB, com cache). O JS da home caiu de 141 kB para 107 kB.
5. Cache longo para JS, CSS, fontes, fotos e logos (`netlify.toml`), mais cabeçalhos de segurança.
6. Acessibilidade:
   - o menu do WhatsApp agora informa ao leitor de tela se está aberto ou fechado (`aria-expanded`/`inert`);
   - a ordem dos títulos do rodapé foi corrigida;
   - o mapa ganhou `role="group"`;
   - a foto ampliada fecha com Esc.

Nada foi removido: textos, cores, seções, animações, botões e links continuam iguais.

## Testes automáticos (48/48 ok, computador e celular)
Testados:
- carrossel (próximo e anterior), fotos carregadas;
- mapa (lista e pino);
- FAQ;
- WhatsApp do SAC e do guia;
- menu do celular;
- todos os links internos;
- calculadora de reserva (soma e desativa no zero) e mensagem do WhatsApp;
- foto ampliada (abre e fecha);
- página "em breve";
- sem rolagem lateral, sem erros no console e sem 404.

## Pendências
- Contraste: o coral da marca (#E77B59) com texto branco ou sobre branco tem contraste 2,8:1 (o recomendado é 4,5:1). Não mudei para não alterar a identidade. Se quiserem, dá para usar um coral mais escuro só nos textos pequenos.
- As fotos ainda são ilustrativas. As fotos reais entram pelo mesmo componente e já ganham as otimizações.
