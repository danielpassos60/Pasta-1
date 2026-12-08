/*
 * Gera MANUAL_DE_PRESCRICOES_ODONTOLOGICAS.pdf a partir de dados.js
 * Requisitos: Node 18+ e Playwright (Chromium).
 *   node gerar_pdf.js
 */
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { profissional, tipos, modelos } = require('./dados');

const DIR = __dirname;
const SAIDA_PDF = path.join(DIR, 'MANUAL_DE_PRESCRICOES_ODONTOLOGICAS_DETALHADO.pdf');
const SAIDA_HTML = path.join(DIR, 'manual.html');
const EDICAO = 'Edição dezembro de 2026';

const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
// Destaca BANHAR A REGIÃO
const fmt = (s) => esc(s).replace('BANHAR A REGIÃO', '<strong class="banhar">BANHAR A REGIÃO</strong>');

const fonte = (familia, arquivo, peso) =>
  `@font-face{font-family:'${familia}';src:url('../fontes/${arquivo}');font-weight:${peso};font-style:normal}`;

const CSS = `
${fonte('Inter', 'Inter-Light.ttf', 300)}
${fonte('Inter', 'Inter-Regular.ttf', 400)}
${fonte('Inter', 'Inter-Medium.ttf', 500)}
${fonte('Inter', 'Inter-SemiBold.ttf', 600)}
${fonte('Inter', 'Inter-Bold.ttf', 700)}
${fonte('Inter Display', 'InterDisplay-ExtraLight.ttf', 200)}
${fonte('Inter Display', 'InterDisplay-Light.ttf', 300)}
${fonte('Mono', 'JetBrainsMono-Regular.ttf', 400)}

:root{
  --tinta:#384045; --suave:#7A858B; --linha:#DCE3E6; --linha2:#E9EDEF;
  --azul:#8AA3AF; --azul-e:#5F7B88; --azul-c:#EEF3F5; --cinza-q:#A09A94;
  --areia:#8A6D47; --areia-c:#F7F2EA; --areia-b:#E4D6C0;
  --rosa:#93625A; --rosa-c:#F7EEEC; --rosa-b:#E6D0CB;
}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{font-family:'Inter',sans-serif;color:var(--tinta);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pagina{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;
  background:
    radial-gradient(ellipse 120mm 95mm at 104% -4%, rgba(160,183,194,.30), transparent 70%),
    radial-gradient(ellipse 110mm 80mm at -8% 106%, rgba(160,183,194,.22), transparent 70%),
    #FCFCFB;}
.pagina:last-child{page-break-after:auto}
.miolo{position:absolute;left:15mm;right:15mm;top:12mm;bottom:11mm;display:flex;flex-direction:column}
.mono{font-family:'Mono',monospace;letter-spacing:.28em;text-transform:lowercase}
.grad{color:#86A0AC}.grad .q{color:#A19B95}

/* topo */
.topo{display:flex;justify-content:space-between;align-items:center;padding-bottom:2.6mm;border-bottom:.25mm solid var(--linha)}
.topo .mono{font-size:7.4pt;color:var(--suave)}
.topo .mono b{color:var(--azul-e);font-weight:400}
.selos{display:flex;gap:1.6mm}
.selo{font-size:6.6pt;font-weight:600;letter-spacing:.09em;text-transform:uppercase;padding:1.1mm 2.6mm;border-radius:10mm;border:.25mm solid}
.selo.simples{background:var(--azul-c);color:var(--azul-e);border-color:#D3DEE3}
.selo.antimicrobiano{background:var(--areia-c);color:var(--areia);border-color:var(--areia-b)}
.selo.rce{background:var(--rosa-c);color:var(--rosa);border-color:var(--rosa-b)}
.titulo{margin-top:2.8mm;display:flex;align-items:baseline;gap:4mm}
.titulo .num{font-family:'Inter Display';font-weight:200;font-size:26pt;line-height:1;color:#B7C6CD}
.titulo h1{font-family:'Inter Display';font-weight:300;font-size:19pt;line-height:1.08;letter-spacing:-.01em}
.titulo p{font-size:8.6pt;color:var(--suave);margin-top:.8mm}

/* aviso de duas vias */
.aviso{margin-top:2.6mm;border:.3mm solid var(--areia-b);background:var(--areia-c);border-radius:2.2mm;padding:1.8mm 3.6mm}
.aviso .t{font-size:8.6pt;font-weight:700;letter-spacing:.07em;color:var(--areia)}
.avisos{display:grid;grid-template-columns:1fr 1fr;column-gap:3mm}.avisos .aviso{margin-top:2.6mm}.avisos .aviso .t{font-size:7.9pt;letter-spacing:.05em}
.aviso.rce{border-color:var(--rosa-b);background:var(--rosa-c)}.aviso.rce .t{color:var(--rosa)}.aviso.rce .v{color:#7E5850}
.aviso .v{font-size:7.6pt;color:#7B6548;margin-top:.7mm;line-height:1.35}

/* caixas de identificação */
.caixa{margin-top:2.4mm;background:rgba(255,255,255,.78);border:.25mm solid var(--linha);border-radius:2.4mm;padding:1.9mm 3.6mm 2.2mm}
.rotulo-caixa{font-size:6.4pt;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--azul-e);margin-bottom:.6mm}
.grade{display:grid;column-gap:4mm;row-gap:1.1mm}
.campo .l{font-size:6.1pt;letter-spacing:.06em;text-transform:uppercase;color:var(--suave)}
.campo .c{height:4.9mm;border-bottom:.25mm solid #C9D3D8;font-size:9pt;display:flex;align-items:flex-end;padding-bottom:.6mm}
.campo .c.fixo{color:var(--tinta);font-weight:500}

/* prescrição */
.presc{margin-top:2.4mm;flex:1;display:flex;flex-direction:column;min-height:0}
.presc-cab{display:flex;align-items:center;gap:3mm}
.presc-cab h2{font-family:'Inter Display';font-weight:300;font-size:13pt}
.presc-cab .fio{flex:1;height:.25mm;background:var(--linha)}
.via{font-size:6.6pt;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--azul-e);margin:1.6mm 0 .4mm}
.item{display:grid;grid-template-columns:7mm 1fr 31mm;column-gap:2.6mm;padding:1.5mm 0 1.6mm;border-bottom:.25mm solid var(--linha2)}
.item:last-child{border-bottom:none}
.bola{width:5.6mm;height:5.6mm;border-radius:50%;border:.3mm solid var(--azul);color:var(--azul-e);font-size:7.4pt;font-weight:600;display:flex;align-items:center;justify-content:center;margin-top:.2mm}
.nome{font-size:10.4pt;font-weight:600;line-height:1.25}
.nome .ap{font-weight:400;color:var(--suave);font-size:8.6pt}
.cond{display:inline-block;margin-top:.8mm;font-size:6.5pt;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--areia);background:var(--areia-c);border:.25mm solid var(--areia-b);border-radius:1mm;padding:.35mm 1.6mm}
.poso{margin-top:.8mm;font-size:9pt;line-height:1.4;border-left:.6mm solid var(--azul);padding-left:2.2mm}
.poso .banhar{font-weight:700;letter-spacing:.02em;color:var(--azul-e)}
.destaque{margin-top:.8mm;font-size:9.2pt;line-height:1.4;background:var(--azul-c);border-radius:1.2mm;padding:1.2mm 2.2mm}
.destaque .banhar{font-weight:700;color:var(--azul-e)}
.meta{margin-top:1mm;display:flex;gap:1.4mm}
.meta span{font-size:6.6pt;color:var(--suave);border:.25mm solid var(--linha);border-radius:1mm;padding:.3mm 1.4mm}
.qtd{text-align:right}
.qtd .l{font-size:6pt;letter-spacing:.12em;text-transform:uppercase;color:var(--suave)}
.qtd .v{font-size:9.4pt;font-weight:600;margin-top:.3mm}
.qtd .m{margin-top:1mm;font-size:7pt;color:var(--azul-e);font-weight:500}
.qtd .e{font-size:7.6pt;color:var(--suave)}
.variantes{margin-top:1mm;display:flex;flex-direction:column;gap:1mm}
.variante{display:grid;grid-template-columns:3.4mm 1fr 30mm;column-gap:2mm;align-items:start}
.quad{width:3.2mm;height:3.2mm;border:.3mm solid var(--azul-e);border-radius:.6mm;margin-top:.6mm}
.variante .r{font-size:7.2pt;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--azul-e)}
.variante .x{font-size:8.8pt;line-height:1.36}
.variante .q{text-align:right;font-size:8.6pt;font-weight:600}
.variante .q i{display:block;font-style:normal;font-weight:400;font-size:7.2pt;color:var(--suave)}
.esc{font-size:7.2pt;color:var(--suave);margin-top:.6mm;font-style:italic}
.linhas-livres .cap{font-size:5.8pt;letter-spacing:.06em;text-transform:uppercase;color:#A5B0B5;margin-top:.4mm}
.linhas-livres .ln{height:5.6mm;border-bottom:.25mm solid #CFD8DC}

/* controlado (modelo 01) */
.controlado{margin-top:1.6mm;border:.3mm solid var(--rosa-b);background:var(--rosa-c);border-radius:2.2mm;padding:1.8mm 3.4mm}
.controlado .t{font-size:8pt;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--rosa)}
.controlado .tx{font-size:7.6pt;color:#7E5850;margin-top:.6mm;line-height:1.38}
.controlado .med{margin-top:1.4mm;display:grid;grid-template-columns:1fr 30mm;column-gap:3mm;background:rgba(255,255,255,.7);border-radius:1.4mm;padding:1.4mm 2.4mm}
.controlado .med .n{font-size:9.4pt;font-weight:600}
.controlado .med .p{font-size:8.4pt;line-height:1.36;margin-top:.4mm}
.controlado .med .q{text-align:right;font-size:8.8pt;font-weight:600}
.controlado .med .q i{display:block;font-style:normal;font-weight:400;font-size:7.2pt;color:var(--suave)}

.alerta{margin-top:2.4mm;border-left:.7mm solid var(--areia-b);background:var(--areia-c);padding:1.6mm 3mm;font-size:8pt;line-height:1.4;color:#6E5A40;border-radius:0 1.4mm 1.4mm 0}
.orient{margin-top:2.2mm}
.orient ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;column-gap:5mm;row-gap:.8mm}
.orient li{font-size:8pt;line-height:1.35;padding-left:3mm;position:relative}
.orient li:before{content:'';position:absolute;left:0;top:1.6mm;width:1.2mm;height:1.2mm;border-radius:50%;background:var(--azul)}

/* rodapé de assinatura */
.assin{margin-top:auto;padding-top:2mm;display:grid;grid-template-columns:1.05fr 1.35fr .8fr;column-gap:5mm;align-items:end}
.assin .campo .c{height:6mm}
.carimbo{height:13.5mm;border:.3mm dashed #C3CED3;border-radius:2mm;display:flex;align-items:flex-end;justify-content:center;padding-bottom:1.4mm}
.carimbo span{font-size:6.2pt;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);border-top:.25mm solid #AEBCC3;padding-top:.8mm;width:80%;text-align:center}
.notas{margin-top:2.2mm;border-top:.25mm solid var(--linha);padding-top:1.8mm}
.notas .h{font-size:6pt;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--cinza-q)}
.notas ul{list-style:none;margin-top:.6mm}
.notas li{font-size:6.9pt;line-height:1.38;color:#6F797E;padding-left:2.6mm;position:relative}
.notas li:before{content:'–';position:absolute;left:0}
.rodape{margin-top:2mm;display:flex;justify-content:space-between;font-size:6.6pt;color:var(--cinza-q)}
.rodape .mono{letter-spacing:.22em}

/* capa */
.capa .linha-h{position:absolute;left:0;right:0;height:.25mm;background:rgba(160,178,188,.35)}
.capa .miolo{left:22mm;right:22mm;top:20mm;bottom:16mm}
.capa .marca{font-size:7.8pt;color:#93A6AF;text-align:center}
.capa h1{margin-top:58mm;font-family:'Inter Display';font-weight:200;font-size:31pt;line-height:1.12;letter-spacing:.06em}
.capa .sub{margin-top:5mm;font-size:11.4pt;font-weight:300;color:#6E7B81;line-height:1.45;max-width:160mm}
.capa .barra{width:16mm;height:.5mm;background:var(--azul);margin-top:7mm}
.capa .ident{margin-top:9mm;display:grid;grid-template-columns:1.6fr 1fr;column-gap:6mm;max-width:150mm}
.capa .indice{margin-top:auto;display:grid;grid-template-columns:1fr 1fr;column-gap:8mm;row-gap:0}
.capa .indice .h{grid-column:1/3;font-size:6.6pt;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--azul-e);margin-bottom:1.6mm}
.capa .ix{display:grid;grid-template-columns:9mm 1fr auto;align-items:center;padding:1.9mm 0;border-top:.25mm solid var(--linha)}
.capa .ix .n{font-family:'Mono';font-size:8pt;color:var(--azul)}
.capa .ix .tt{font-size:9pt;font-weight:500}
.capa .ix .d{width:2.2mm;height:2.2mm;border-radius:50%}
.d.simples{background:#9FB6C1}.d.antimicrobiano{background:#CDB590}.d.rce{background:#C99C93}
.capa .legenda{margin-top:4mm;display:flex;gap:6mm;font-size:7.2pt;color:var(--suave)}
.capa .legenda span{display:flex;align-items:center;gap:1.6mm}
.capa .base{margin-top:6mm;display:flex;justify-content:space-between;font-size:7pt;color:var(--cinza-q)}
`;

// ---------------------------------------------------------------- blocos
const campo = (rotulo, valor, extra = '', fixo = false) =>
  `<div class="campo" style="${extra}"><div class="l">${esc(rotulo)}</div><div class="c${fixo ? ' fixo' : ''}">${esc(valor || '')}</div></div>`;

function cabecalhoProfissional() {
  const p = profissional;
  return `<div class="caixa"><div class="rotulo-caixa">Identificação do profissional</div>
  <div class="grade" style="grid-template-columns:2.2fr 1.15fr .9fr">
    ${campo('Nome completo do cirurgião-dentista', p.nome)}
    ${campo('Profissão', 'Cirurgião-Dentista', '', true)}
    ${campo('CRO/UF', p.cro)}
    ${campo('Endereço profissional', p.endereco, 'grid-column:1/3')}
    ${campo('Telefone', p.telefone)}
  </div></div>`;
}

function blocoPaciente(m) {
  const colunas = m.sexo ? '2.5fr .55fr .75fr' : '3fr .7fr';
  return `<div class="caixa"><div class="rotulo-caixa">Identificação do paciente</div>
  <div class="grade" style="grid-template-columns:${colunas}">
    ${campo('Nome completo', '')}
    ${campo('Idade', '')}
    ${m.sexo ? campo('Sexo', '') : ''}
    ${campo(m.sexo ? 'Endereço' : 'Endereço (quando aplicável)', '', 'grid-column:1/-1')}
  </div></div>`;
}

function qtd(q, e, meta) {
  const m = meta ? `<div class="m">${meta.map(esc).join(' · ')}</div>` : '';
  return `<div class="qtd"><div class="l">Quantidade</div><div class="v">${esc(q)}</div><div class="e">${esc(e)}</div>${m}</div>`;
}

function item(it, n) {
  if (it.livre) {
    return `<div class="item"><div class="bola">${n}</div><div>
      <div class="nome">${esc(it.livre)}</div>
      ${it.aviso ? `<div class="cond">${esc(it.aviso)}</div>` : ''}
      <div class="linhas-livres"><div class="ln"></div><div class="cap">Princípio ativo · concentração · forma farmacêutica</div><div class="ln"></div><div class="cap">Via · dose · intervalo · duração</div></div>
      </div><div class="qtd"><div class="l">Quantidade</div><div class="linhas-livres"><div class="ln"></div><div class="cap">total a dispensar</div></div></div></div>`;
  }
  const marcador = it.opcao ? it.opcao : n;
  const nome = `<div class="nome">${it.opcao ? 'Opção ' + esc(it.opcao) + ' · ' : ''}${esc(it.nome)} <span class="ap">– ${esc(it.apresentacao)}</span></div>`;
  const rotuloLivre = it.rotuloLivre ? `<div class="via" style="margin:0 0 .6mm">${esc(it.rotuloLivre)}</div>` : '';
  const cond = it.condicao ? `<div class="cond">${esc(it.condicao)}</div>` : '';
  if (it.variantes) {
    const vs = it.variantes.map((v) => `<div class="variante"><div class="quad"></div>
      <div><div class="r">${esc(v.rotulo)}</div><div class="x">${esc(v.texto)}</div></div>
      <div class="q">${esc(v.quantidade)}<i>${esc(v.extenso)}</i></div></div>`).join('');
    return `<div class="item" style="grid-template-columns:7mm 1fr"><div class="bola">${marcador}</div><div>
      ${nome}${cond}${it.escolha ? `<div class="esc">${esc(it.escolha)}</div>` : ''}
      <div class="variantes">${vs}</div></div></div>`;
  }
  const destaque = it.destaque ? `<div class="destaque">${fmt(it.destaque)}</div>` : '';
  return `<div class="item"><div class="bola">${marcador}</div><div>
    ${rotuloLivre}${nome}${cond}${destaque}<div class="poso">${fmt(it.posologia)}</div></div>
    ${qtd(it.quantidade, it.extenso, it.meta)}</div>`;
}

function prescricao(m) {
  let n = 0;
  const secoes = m.secoes.map((s) => `<div class="via">${esc(s.via)}</div>` +
    s.itens.map((it) => { if (!it.opcao || it.opcao === 'A') n += 1; return item(it, n); }).join('')).join('');
  return `<div class="presc"><div class="presc-cab"><h2>Prescrição</h2><div class="fio"></div></div>${secoes}
    ${m.controlado ? controlado(m.controlado) : ''}
    ${m.alerta ? `<div class="alerta">${esc(m.alerta)}</div>` : ''}
    ${m.orientacoes ? orientacoes(m.orientacoes) : ''}
    ${m.orientacoesLivres ? orientacoesLivres(m.orientacoesLivres) : ''}
    ${assinatura()}
  </div>`;
}

function controlado(c) {
  return `<div class="controlado"><div class="t">${esc(c.titulo)}</div>
    <div class="tx">${esc(c.texto)}</div>
    <div class="med"><div><div class="n">${esc(c.item.nome)} <span class="ap" style="font-weight:400;color:var(--suave);font-size:8pt">– ${esc(c.item.apresentacao)}</span></div>
      <div class="p">${esc(c.item.posologia)}</div></div>
      <div class="q">${esc(c.item.quantidade)}<i>${esc(c.item.extenso)}</i></div></div>
    </div>`;
}

const orientacoes = (lista) => `<div class="orient"><div class="via" style="margin-top:0">Orientações</div><ul>${lista.map((o) => `<li>${esc(o)}</li>`).join('')}</ul></div>`;
const orientacoesLivres = (k) => `<div class="orient"><div class="via" style="margin-top:0">Orientações adicionais</div><div class="linhas-livres">${'<div class="ln"></div>'.repeat(k)}</div></div>`;

function assinatura() {
  const p = profissional;
  return `<div class="assin">
    ${campo('Cidade e data', p.cidade ? p.cidade + ',' : '')}
    <div class="carimbo"><span>Assinatura e carimbo</span></div>
    ${campo('CRO/UF', p.cro)}
  </div>`;
}

function tituloDuasCores(t) {
  const i = t.lastIndexOf(' ');
  return esc(t.slice(0, i + 1)) + '<span class="q">' + esc(t.slice(i + 1)) + '</span>';
}

function topo(m) {
  const t = tipos[m.tipo];
  const selos = [`<span class="selo ${t.classe}">${esc(t.selo)}</span>`];
  if (m.seloExtra) selos.push(`<span class="selo ${tipos[m.seloExtra].classe}">${esc(tipos[m.seloExtra].selo)}</span>`);
  return `<div class="topo"><div class="mono">modelo <b>${m.id}</b> / 08</div><div class="selos">${selos.join('')}</div></div>
  <div class="titulo"><div class="num">${m.id}</div><div><h1 class="grad">${tituloDuasCores(m.titulo)}</h1><p>${esc(m.subtitulo)}</p></div></div>`;
}

function aviso(m) {
  const t = tipos[m.tipo];
  if (!t.aviso) return '';
  const a = `<div class="aviso"><div class="t">${esc(t.aviso)}</div><div class="v">${esc(t.vias)}<br>${esc(t.validade)}</div></div>`;
  if (!m.avisoExtra) return a;
  const x = m.avisoExtra;
  return `<div class="avisos">${a}<div class="aviso rce"><div class="t">${esc(x.titulo)}</div><div class="v">${esc(x.vias)}<br>${esc(x.validade)}</div></div></div>`;
}

function pagina(m) {
  return `<section class="pagina" data-modelo="${m.id}"><div class="miolo">
    ${topo(m)}${aviso(m)}${cabecalhoProfissional()}${blocoPaciente(m)}${prescricao(m)}
    <div class="notas"><div class="h">Nota técnica para o profissional</div><ul>${m.notas.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></div>
    <div class="rodape"><span class="mono">manual de prescrições odontológicas</span><span>Doses para adultos · validar conforme avaliação clínica · ${EDICAO}</span></div>
  </div></section>`;
}

function capa() {
  const linhas = [44, 150, 214].map((y) => `<div class="linha-h" style="top:${y}mm"></div>`).join('');
  const ix = modelos.map((m) => {
    const cls = m.seloExtra ? m.seloExtra : tipos[m.tipo].classe;
    return `<div class="ix"><span class="n">${m.id}</span><span class="tt">${esc(m.titulo)}</span><span class="d ${cls}"></span></div>`;
  }).join('');
  const p = profissional;
  return `<section class="pagina capa">${linhas}<div class="miolo">
    <div class="marca mono">receituários · cirurgia oral</div>
    <h1 class="grad">MANUAL DE<br>PRESCRIÇÕES<br><span class="q">ODONTOLÓGICAS</span></h1>
    <div class="sub">Modelos de receituários para a rotina clínica e procedimentos cirúrgicos</div>
    <div class="barra"></div>
    <div class="ident">${campo('Cirurgião-dentista', p.nome)}${campo('CRO/UF', p.cro)}</div>
    <div class="indice"><div class="h">Modelos</div>${ix}</div>
    <div class="legenda"><span><i class="d simples" style="width:2.2mm;height:2.2mm;border-radius:50%;display:inline-block"></i>Receita simples</span>
      <span><i class="d antimicrobiano" style="width:2.2mm;height:2.2mm;border-radius:50%;display:inline-block"></i>Antimicrobiano – 2 vias</span>
      <span><i class="d rce" style="width:2.2mm;height:2.2mm;border-radius:50%;display:inline-block"></i>Inclui controle especial – 2 vias</span></div>
    <div class="base"><span>${EDICAO}</span><span>Conferir as normas da Anvisa vigentes antes do uso</span></div>
  </div></section>`;
}

const html = `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Manual de Prescrições Odontológicas</title><style>${CSS}</style></head>
<body>${capa()}${modelos.map(pagina).join('')}</body></html>`;

(async () => {
  fs.writeFileSync(SAIDA_HTML, html);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + SAIDA_HTML);
  await page.evaluate(() => document.fonts.ready);
  // Verificação de transbordamento: conteúdo não pode ultrapassar a área útil
  const problemas = await page.evaluate(() => {
    const out = [];
    document.querySelectorAll('.pagina').forEach((pg, i) => {
      const mio = pg.querySelector('.miolo');
      const lim = mio.getBoundingClientRect();
      if (mio.scrollHeight > mio.clientHeight + 1) out.push(`página ${i + 1}: conteúdo excede ${mio.scrollHeight - mio.clientHeight}px`);
      mio.querySelectorAll('*').forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.width && (r.bottom > lim.bottom + 1 || r.right > lim.right + 1)) out.push(`página ${i + 1}: <${el.className || el.tagName}> fora da margem`);
      });
      const pres = pg.querySelector('.presc');
      if (pres && pres.scrollHeight > pres.clientHeight + 1) out.push(`página ${i + 1}: prescrição excede ${pres.scrollHeight - pres.clientHeight}px`);
    });
    return out;
  });
  await page.pdf({ path: SAIDA_PDF, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  if (problemas.length) { console.error('ATENÇÃO:\n' + [...new Set(problemas)].join('\n')); process.exitCode = 1; }
  console.log('PDF gerado:', SAIDA_PDF);
})();
