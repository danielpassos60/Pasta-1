# Manual de Prescrições Odontológicas

- `MANUAL_DE_PRESCRICOES_ODONTOLOGICAS.pdf`: PDF final, versão simples (A4, 9 páginas, fontes incorporadas).
- `detalhado/`: versão anterior, mais completa (com notas técnicas), e o gerador dela.
- `dados.js`: dados profissionais, medicamentos, posologias e notas. **Edite aqui.**
- `gerar_pdf.js`: gerador (HTML/CSS → PDF via Playwright/Chromium). Ele também confere se algum conteúdo passa da margem.
- `fontes/`: Inter e JetBrains Mono (licença SIL OFL).
- `REFERENCIAS.md`: fontes consultadas.

## Gerar novamente
```bash
npm install playwright   # se ainda não houver
node gerar_pdf.js
```
Preencha `profissional` em `dados.js` para imprimir nome, CRO, endereço e telefone já preenchidos.
