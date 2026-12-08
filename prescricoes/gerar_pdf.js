/*
 * Gera MANUAL_DE_PRESCRICOES_ODONTOLOGICAS.pdf (versão simples) a partir de dados.js
 *   node gerar_pdf.js        (requer Node 18+ e Playwright/Chromium)
 */
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { profissional: P, avisos, modelos } = require('./dados');

const DIR = __dirname;
const SAIDA_PDF = path.join(DIR, 'MANUAL_DE_PRESCRICOES_ODONTOLOGICAS.pdf');
const SAIDA_HTML = path.join(DIR, 'manual.html');

const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const fmt = (s) => esc(s).replace('BANHAR A REGIÃO', '<b class="banhar">BANHAR A REGIÃO</b>').replace('SOMENTE', '<b>SOMENTE</b>');
const ff = (f, a, w) => `@font-face{font-family:'${f}';src:url('fontes/${a}');font-weight:${w}}`;

const CSS = `
${ff('Inter', 'Inter-Light.ttf', 300)}${ff('Inter', 'Inter-Regular.ttf', 400)}${ff('Inter', 'Inter-Medium.ttf', 500)}
${ff('Inter', 'Inter-SemiBold.ttf', 600)}${ff('Inter', 'Inter-Bold.ttf', 700)}
${ff('Display', 'InterDisplay-ExtraLight.ttf', 200)}${ff('Display', 'InterDisplay-Light.ttf', 300)}${ff('Mono', 'JetBrainsMono-Regular.ttf', 400)}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Inter';color:#30383C;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#FCFCFB}
.pg:last-child{page-break-after:auto}
.bolha{position:absolute;border-radius:50%;filter:blur(2mm)}
.b1{width:120mm;height:80mm;right:-45mm;top:-38mm;background:radial-gradient(closest-side,rgba(150,174,186,.40),rgba(150,174,186,0))}
.b2{width:110mm;height:110mm;left:-55mm;bottom:-50mm;background:radial-gradient(closest-side,rgba(150,174,186,.30),rgba(150,174,186,0))}
.m{position:absolute;left:20mm;right:20mm;top:16mm;bottom:14mm;display:flex;flex-direction:column}
.mono{font-family:'Mono';letter-spacing:.26em;text-transform:lowercase}
.modelo{position:absolute;right:0;top:0;font-size:7pt;color:#9AA8AF}
.nome{font-family:'Display';font-weight:300;font-size:23pt;color:#7F9BA8;letter-spacing:-.005em}
.nome.vazio{width:105mm;height:10mm;border-bottom:.3mm solid #C6D2D8;color:#B5C3CA;font-size:12pt;display:flex;align-items:flex-end;padding-bottom:1mm}
.prof{margin-top:1.6mm;font-size:8pt;color:#8E9A9F}
.aviso{margin-top:6mm;font-size:8pt;font-weight:600;letter-spacing:.03em;color:#8A6D47;background:#F7F2EA;border:.3mm solid #E4D6C0;border-radius:1.6mm;padding:1.8mm 3mm}
.pac{margin-top:9mm;font-size:11.5pt;line-height:1}
.pac .l{display:flex;align-items:flex-end;gap:2mm;margin-bottom:4.2mm}
.pac .l span{white-space:nowrap}
.pac .l i{flex:1;border-bottom:.25mm solid #C6D2D8;height:4.5mm}
.uso{margin-top:6mm;font-size:12pt;font-weight:600;color:#5F7B88}
.it{margin-top:4.2mm}
.ln{display:flex;align-items:baseline;font-size:12pt}
.ln .n{font-weight:600}
.ln .dots{flex:1;border-bottom:.45mm dotted #9FB0B8;margin:0 2mm;transform:translateY(-1mm)}
.ln .q{white-space:nowrap;font-weight:500}
.obs{font-size:9pt;color:#8A6D47;font-style:italic;margin-top:.6mm}
.tx{margin-top:1.4mm;font-size:11pt;line-height:1.45}
.banhar{color:#5F7B88}
.op{display:flex;align-items:baseline;gap:2mm;margin-top:1.6mm;font-size:11pt;line-height:1.4}
.op .cx{flex:none;width:3.4mm;height:3.4mm;border:.3mm solid #5F7B88;border-radius:.6mm;transform:translateY(.4mm)}
.op .tt{flex:1}
.op .r{font-weight:600}
.op .q{white-space:nowrap;font-weight:500}
.livre{margin-top:5mm}
.livre i{display:block;height:7.5mm;border-bottom:.25mm solid #C6D2D8}
.tram{margin-top:6mm;font-size:9pt;line-height:1.45;color:#7E5850;background:#F7EEEC;border:.3mm solid #E6D0CB;border-radius:1.6mm;padding:2mm 3mm}
.dica{margin-top:4mm;font-size:8.6pt;color:#8E9A9F;font-style:italic}
.ass{margin-top:auto;display:flex;flex-direction:column;align-items:center}
.data{align-self:flex-start;font-size:10.5pt;margin-bottom:14mm}
.ass .linha{width:85mm;border-top:.3mm solid #30383C;margin-bottom:1.6mm}
.ass .a{font-size:10pt;text-align:center;line-height:1.45}
.ass .a .s{color:#7A868B;font-size:9pt}
.rod{margin-top:8mm;text-align:right;font-size:8.6pt;line-height:1.6;color:#9AAFB9}
/* capa */
.capa .m{left:24mm;right:24mm;top:24mm;bottom:18mm}
.capa h1{margin-top:70mm;font-family:'Display';font-weight:200;font-size:30pt;line-height:1.14;letter-spacing:.05em;color:#7F9BA8}
.capa h1 span{color:#A19B95}
.capa .sub{margin-top:5mm;font-size:11.5pt;font-weight:300;color:#6E7B81}
.capa .ix{margin-top:auto;font-size:10pt}
.capa .ix div{display:flex;padding:2mm 0;border-top:.25mm solid #E0E6E9}
.capa .ix b{font-family:'Mono';font-weight:400;color:#8FA6B1;width:12mm}
.capa .id{margin-top:10mm;font-size:10pt;color:#6E7B81;display:flex;gap:10mm}
.capa .id span{display:flex;gap:2mm;align-items:flex-end}
.capa .id i{display:inline-block;width:60mm;border-bottom:.25mm solid #C6D2D8;height:4mm}
`;

const linha = (rot, val) => `<div class="l"><span>${esc(rot)}</span>${val ? `<span>${esc(val)}</span>` : '<i></i>'}</div>`;
const preenche = (v, w = 40) => (v ? esc(v) : '_'.repeat(w / 2));

function item(it, i) {
  const cab = `<div class="ln"><span class="n">${i}. ${esc(it.nome)}</span><span class="dots"></span><span class="q">${esc(it.qtd || '')}</span></div>`;
  if (it.opcoes) {
    return `<div class="it"><div class="ln"><span class="n">${i}. ${esc(it.nome)}</span></div>${it.obs ? `<div class="obs">(${esc(it.obs)})</div>` : ''}
      ${it.opcoes.map((o) => `<div class="op"><span class="cx"></span><span class="tt"><span class="r">${esc(o.r)}:</span> ${esc(o.t)}</span><span class="q">${esc(o.q)}</span></div>`).join('')}</div>`;
  }
  return `<div class="it">${cab}${it.obs ? `<div class="obs">(${esc(it.obs)})</div>` : ''}<div class="tx">${fmt(it.texto)}</div></div>`;
}

function pagina(m) {
  let n = 0;
  const oral = m.oral ? `<div class="uso">Uso oral</div>${m.oral.map((it) => item(it, ++n)).join('')}` : '';
  const livres = m.livres ? `<div class="uso">Uso oral</div>${Array.from({ length: m.livres }, () => `<div class="livre"><div class="ln"><span class="n">${++n}.</span><span class="dots"></span><span class="q">____ unidades</span></div><i></i></div>`).join('')}` : '';
  const local = `<div class="uso">Uso local</div>${m.local.map((it) => item(it, ++n)).join('')}`;
  const orient = m.linhasOrientacao ? `<div class="uso">Orientações</div><div class="livre" style="margin-top:0">${'<i></i>'.repeat(m.linhasOrientacao)}</div>` : '';
  const sexo = m.aviso === 'antimicrobiano';
  return `<section class="pg"><div class="bolha b1"></div><div class="bolha b2"></div><div class="m">
    <div class="modelo mono">modelo ${m.id} · ${esc(m.titulo.toLowerCase())}</div>
    ${P.nome ? `<div class="nome">${esc(P.nome)}</div>` : '<div class="nome vazio">Nome do cirurgião-dentista</div>'}
    <div class="prof mono">cirurgião-dentista · cro/uf ${P.cro ? esc(P.cro) : '______________'}</div>
    ${m.aviso ? `<div class="aviso">${esc(avisos[m.aviso])}</div>` : ''}
    <div class="pac">${linha('Paciente:', '')}${linha('Endereço:', '')}
      <div class="l"><span>Idade:</span><i style="flex:.35"></i>${sexo ? '<span>&nbsp;Sexo:</span><i style="flex:.35"></i>' : ''}<span style="flex:1"></span></div></div>
    ${m.dica ? `<div class="dica" style="margin-top:0">${esc(m.dica)}</div>` : ''}
    ${oral}${livres}${local}${orient}
    ${m.tramadol ? `<div class="tram">${fmt(m.tramadol)}</div>` : ''}
    ${m.rodapeDica ? `<div class="dica">${esc(m.rodapeDica)}</div>` : ''}
    <div class="ass">
      <div class="data">${P.cidade ? esc(P.cidade) : '____________________'}, ____/____/________</div>
      <div class="linha"></div>
      <div class="a">${P.nome ? esc(P.nome) : 'Assinatura e carimbo'}<br><span class="s">Cirurgião-Dentista · CRO/UF ${P.cro ? esc(P.cro) : '__________'}</span></div>
    </div>
    <div class="rod">Contato: ${preenche(P.telefone, 36)}<br>${preenche(P.endereco, 56)}</div>
  </div></section>`;
}

function capa() {
  return `<section class="pg capa"><div class="bolha b1"></div><div class="bolha b2"></div><div class="m">
    <div class="mono" style="font-size:7.5pt;color:#9AA8AF">receituários · cirurgia oral</div>
    <h1>MANUAL DE<br>PRESCRIÇÕES<br><span>ODONTOLÓGICAS</span></h1>
    <div class="sub">Modelos de receituários para a rotina clínica e procedimentos cirúrgicos</div>
    <div class="id"><span>Cirurgião-dentista: ${P.nome ? esc(P.nome) : '<i></i>'}</span><span>CRO/UF: ${P.cro ? esc(P.cro) : '<i style="width:30mm"></i>'}</span></div>
    <div class="ix">${modelos.map((m) => `<div><b>${m.id}</b>${esc(m.titulo)}${m.aviso ? ' <span style="color:#A98E68;font-size:8.5pt">&nbsp;· 2 vias</span>' : ''}</div>`).join('')}</div>
  </div></section>`;
}

const html = `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Manual de Prescrições Odontológicas</title><style>${CSS}</style></head><body>${capa()}${modelos.map(pagina).join('')}</body></html>`;

(async () => {
  fs.writeFileSync(SAIDA_HTML, html);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + SAIDA_HTML);
  await page.evaluate(() => document.fonts.ready);
  const erros = await page.evaluate(() => [...document.querySelectorAll('.pg .m')]
    .map((m, i) => (m.scrollHeight > m.clientHeight + 1 ? `página ${i + 1} excede ${m.scrollHeight - m.clientHeight}px` : null)).filter(Boolean));
  await page.pdf({ path: SAIDA_PDF, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  if (erros.length) { console.error('ATENÇÃO: ' + erros.join('; ')); process.exitCode = 1; }
  console.log('PDF gerado:', SAIDA_PDF);
})();
