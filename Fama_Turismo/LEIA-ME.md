# Fama Turismo — Apresentação comercial de rebranding e crescimento digital
Daniel Passos — Estúdio Digital | Sites e Posicionamento

## Entregáveis
- `Apresentacao_Fama_Turismo.pptx` — 67 slides 16:9, textos editáveis (mockups e fotos como imagem).
- `Apresentacao_Fama_Turismo.pdf` — versão exportada para envio.
- `Referencias_Visuais_Fama_Turismo/` — prints dos concorrentes analisados e créditos das fotografias.
- `Assets/` — fotos, mockups em alta (PNG), estudos de símbolo (SVG) e fontes.

## Para editar o PPTX
Instale as fontes de `Assets/fontes/` antes de abrir (Instrument Serif, Inter Tight, DM Serif Display,
Manrope, Plus Jakarta Sans, Inter, Cormorant Garamond, Montserrat). Sem elas, o PowerPoint troca por fontes padrão.

## Observações
- Os estudos de símbolo são caminhos de exploração. O logotipo final não foi criado.
- Os mockups usam "FAMA TURISMO" como identificação provisória e servem apenas como ilustração.
- Fotografias: Unsplash (Licença Unsplash), ver `Referencias_Visuais_Fama_Turismo/fotografias/CREDITOS.txt`.
- Os valores são os do portfólio Daniel Passos. Domínio, hospedagem, ferramentas pagas e mídia não estão incluídos.
- Nenhum dado de faturamento, seguidores ou resultado dos concorrentes foi inventado: a análise é qualitativa.

## Regerar
`src/mockups.py` gera os HTML, `node src/render.js src/build/jobs.json` renderiza os mockups e `python3 src/build_pptx.py` monta o PPTX.
