// Motor de animação: monta a página do vídeo e renderiza quadro a quadro (1080x1920, 30 fps)
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const REPO = '/home/user/Pasta-1/PROJETO DIGITAL — DRA. TATIANE AISLAN';
const ED = path.join(REPO, '_FONTES_EDITAVEIS');
const { C, sym, fileUrl, FONTS } = require(path.join(ED, 'base.js'));
const { ilustracao } = require(path.join(ED, 'ilustracoes.js'));
const V = __dirname;
const W = 1080, H = 1920, FPS = 30;
const FOTO = (n) => fileUrl(path.join(ED, 'fotos', n + '.jpg'));
const IMG = (n) => fileUrl(path.join(V, 'cand', n + '.jpg'));
const LOGO_ESC = fileUrl(path.join(REPO, '02_SITE/site/assets/img/logo-horizontal-escuro-1260.png'));
const LOGO_CLA = fileUrl(path.join(REPO, '02_SITE/site/assets/img/logo-horizontal-1260.png'));
const xfont = (fam, f, w) => `@font-face{font-family:'${fam}';src:url('${fileUrl(path.join(V, 'fonts', f))}') format('woff2');font-weight:${w}}`;
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const PAL = { escuro: { l: C.areia, a: C.caramelo, f: '#384451', bg: C.ardosia }, claro: { l: C.ardosia, a: C.caramEsc, f: '#DFD3C2', bg: C.areia }, off: { l: C.ardosia, a: C.caramEsc, f: '#E8DED0', bg: C.off } };

// ---------- palavras / âncoras
function carregarPalavras(n) { return JSON.parse(fs.readFileSync(path.join(V, 'edit', n + '_words.json'), 'utf8')); }
const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9-]/g, '');
function ancora(words) {
  return (frase, nth = 1, depois = 0) => {
    const alvo = frase.split(' ').map(norm); let c = 0;
    for (let i = 0; i <= words.length - alvo.length; i++) {
      if (words[i].s < depois) continue;
      if (alvo.every((a, k) => norm(words[i + k].w) === a)) { c++; if (c === nth) return words[i].s; }
    }
    throw new Error('âncora não encontrada: ' + frase);
  };
}
function legendas(words) {
  const out = []; let cur = [];
  const fecha = () => { if (cur.length) out.push(cur); cur = []; };
  words.forEach((w, i) => {
    cur.push(w);
    const nx = words[i + 1];
    const pont = /[.,?!:;]$/.test(w.w);
    const gap = nx ? nx.s - w.e : 9;
    if (cur.length >= 4 || pont || gap > 0.35 || cur.map((x) => x.w).join(' ').length > 24) fecha();
  });
  fecha();
  return out.map((ch) => ({ s: ch[0].s - 0.06, e: ch[ch.length - 1].e + 0.12, w: ch.map((x) => ({ t: x.w, s: x.s, e: x.e })) }));
}

// ---------- ilustração com traço que se desenha
function ilDesenho(nome, size, pal, sw = 1.3, raw) {
  let svg = raw ? `<svg viewBox="-6 -6 212 212" width="${size}" height="${size}"><g fill="none" stroke="${pal.l}" stroke-width="${sw}" stroke-linecap="round" stroke-linejoin="round">${raw(pal)}</g></svg>` : ilustracao(nome, size, pal, sw);
  svg = svg.replace(/<(path|rect|circle)\b([^>]*?)(\/?)>/g, (m, tag, attrs, sl) => {
    if (/stroke-dasharray|fill="(?!none)[^"]+"\s*stroke="none"|stroke="none"/.test(attrs)) return `<${tag}${attrs} class="dz"${sl}>`;
    return `<${tag}${attrs} pathLength="1" class="dr"${sl}>`;
  });
  return svg;
}
// faceta: dente + camada frontal
const FACETA = (p) => `<path d="M58 70 C50 42 64 26 82 28 C92 29 96 34 100 34 C104 34 108 29 118 28 C136 26 150 42 142 70 C138 86 134 110 128 150 C126 160 118 158 116 148 C112 128 108 116 100 116 C92 116 88 128 84 148 C82 158 74 160 72 150 C66 110 62 86 58 70 Z"/>
 <path d="M64 64 C60 44 70 34 84 35 C92 36 96 40 100 40 C104 40 108 36 116 35 C130 34 140 44 136 64 C134 74 132 82 129 90 C118 95 82 95 71 90 C68 82 66 74 64 64 Z" stroke="${p.a}" stroke-width="2.2"/>
 ${[76, 88, 100, 112, 124].map((x) => `<path d="M${x} 44 L${x - 8} 86" stroke="${p.a}" stroke-width="0.9" opacity=".55"/>`).join('')}
 <path d="M150 52 L176 40 M150 70 L180 70" stroke="${p.a}"/><circle cx="182" cy="38" r="3" fill="${p.a}" stroke="none"/><circle cx="184" cy="70" r="3" fill="${p.a}" stroke="none"/>`;
const ICON = {
  check: (c) => `<svg viewBox="0 0 40 40" width="46" height="46"><circle cx="20" cy="20" r="18" fill="none" stroke="${c}" stroke-width="2"/><path d="M12 20 L18 26 L29 14" fill="none" stroke="${c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
  x: (c) => `<svg viewBox="0 0 40 40" width="46" height="46"><circle cx="20" cy="20" r="18" fill="none" stroke="${c}" stroke-width="2"/><path d="M13 13 L27 27 M27 13 L13 27" stroke="${c}" stroke-width="2.6" stroke-linecap="round"/></svg>`,
  dot: (c) => `<svg viewBox="0 0 40 40" width="46" height="46"><circle cx="20" cy="20" r="18" fill="none" stroke="${c}" stroke-width="2"/><circle cx="20" cy="20" r="6" fill="${c}"/></svg>`,
  wa: (c) => `<svg viewBox="0 0 24 24" width="120" height="120" fill="${c}"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.2Z"/></svg>`,
  salvar: (c) => `<svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="${c}" stroke-width="1.8" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4Z"/></svg>`,
  enviar: (c) => `<svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="${c}" stroke-width="1.8" stroke-linejoin="round"><path d="M3 11 21 3l-8 18-2-8Z"/></svg>`,
  seta: (c) => `<svg viewBox="0 0 40 40" width="54" height="54"><path d="M8 20 H30 M22 12 L30 20 L22 28" fill="none" stroke="${c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>`,
};

const CSS = `${FONTS}${xfont('InterB', 'inter-latin-600-normal.woff2', 600)}${xfont('InterB', 'inter-latin-700-normal.woff2', 700)}${xfont('Jost', 'jost-latin-500-normal.woff2', 500)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}px;height:${H}px;overflow:hidden;background:${C.ardosia}}
body{font-family:Inter;-webkit-font-smoothing:antialiased}
.sc{position:absolute;inset:0;overflow:hidden;opacity:0}
.escuro{background:${C.ardosia};color:${C.areia}}.claro{background:${C.areia};color:${C.ardosia}}.off{background:${C.off};color:${C.ardosia}}
.an{opacity:0;will-change:transform,opacity}
.k{font-family:InterB;font-weight:600;font-size:26px;letter-spacing:.32em;text-transform:uppercase;display:flex;align-items:center;gap:20px}
.k:before{content:'';width:60px;height:2px;background:currentColor}
.t{font-family:Jost;font-weight:300;text-transform:uppercase;letter-spacing:.1em;line-height:1.12}
.chip{display:flex;align-items:center;gap:26px;font-family:InterB;font-weight:600;font-size:46px;line-height:1.2;padding:24px 34px;border-radius:22px}
.escuro .chip{background:#384451;color:${C.areia}}.claro .chip,.off .chip{background:#FFFFFF80;color:${C.ardosia}}
.cred{position:absolute;font-family:Inter;font-weight:400;font-size:17px;letter-spacing:.02em;opacity:.85}
#cap{position:absolute;left:60px;right:60px;top:1300px;display:flex;justify-content:center;z-index:50}
#cap .box{background:rgba(47,58,69,.93);border-radius:26px;padding:22px 34px;font-family:InterB;font-weight:700;font-size:56px;line-height:1.22;color:#F4EEE6;text-align:center;max-width:960px;box-shadow:0 8px 30px rgba(0,0,0,.18)}
#cap .w{display:inline-block;transition:none}
#cap .on{color:${C.caramelo}}
#hdr{position:absolute;top:118px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:16px;z-index:40;font-family:InterB;font-weight:600;font-size:20px;letter-spacing:.3em}
#bar{position:absolute;left:0;top:0;height:7px;background:${C.caramelo};z-index:60}
`;

function hdr() { return `<div id="hdr"><span id="hdrsym">${sym(C.caramelo, 40, 1.4)}</span><span id="hdrtx" style="color:${C.caramelo}">DRA. TATIANE AISLAN</span></div>`; }

// ---------- cenas
function cena(sc, i) {
  const tom = sc.tom || 'escuro'; const pal = PAL[tom]; const ac = pal.a;
  let h = '';
  const A = (at, fx, inner, style = '', extra = '') => `<div class="an" data-at="${at}" data-fx="${fx}" style="${style}" ${extra}>${inner}</div>`;
  if (sc.tipo === 'abertura') {
    h += A(sc.s + 0.05, 'zoom', `<div style="width:640px;height:640px;border-radius:50%;background:${pal.f}"></div>`, 'position:absolute;left:220px;top:300px');
    h += A(sc.s + 0.25, 'fade', `<div style="width:640px;height:640px;border-radius:50%;border:2px solid ${ac};opacity:.55"></div>`, 'position:absolute;left:248px;top:328px');
    h += A(sc.s + 0.15, 'draw', ilDesenho(sc.il, 560, pal, 1.35, sc.raw), 'position:absolute;left:260px;top:340px');
    h += A(sc.s + 0.5, 'up', `<div class="k" style="color:${ac};justify-content:center">${esc(sc.kicker)}</div>`, 'position:absolute;left:0;right:0;top:1020px;text-align:center');
    h += A(sc.s + 0.7, 'up', `<div class="t" style="font-size:${sc.tsize || 84}px;text-align:center">${esc(sc.titulo)}</div>`, 'position:absolute;left:80px;right:80px;top:1080px');
    (sc.extra || []).forEach((x) => { h += A(x.at, 'stamp', `<div style="font-family:InterB;font-weight:700;font-size:56px;color:${C.ardosia};background:${C.caramelo};padding:14px 34px;border-radius:16px;transform:rotate(-4deg);white-space:nowrap">${esc(x.txt)}</div>`, 'position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center', `data-sfx="pop"`); });
  } else if (sc.tipo === 'perfil') {
    h += A(sc.s, 'kb', `<img src="${FOTO(sc.foto)}" style="width:100%;height:100%;object-fit:cover;object-position:${sc.pos || '50% 30%'}">`, 'position:absolute;left:0;top:0;width:1080px;height:1240px;overflow:hidden', `data-e="${sc.e}"`);
    h += `<div style="position:absolute;left:0;right:0;top:1180px;bottom:0;background:${C.ardosia}"></div>`;
    h += A(sc.s + 0.35, 'up', `<img src="${LOGO_ESC}" style="width:620px">`, 'position:absolute;left:0;right:0;top:1520px;display:flex;justify-content:center');
    h += A(sc.s + 0.6, 'up', `<div style="font-family:InterB;font-weight:600;font-size:24px;letter-spacing:.28em;color:${C.caramelo};text-align:center">CRO-BA 32044 · SALVADOR E LAURO DE FREITAS</div>`, 'position:absolute;left:0;right:0;top:1745px');
    (sc.extra || []).forEach((x) => { h += A(x.at, 'up', `<div class="k" style="color:${C.areia};background:rgba(47,58,69,.85);padding:16px 26px;border-radius:14px">${esc(x.txt)}</div>`, 'position:absolute;left:60px;top:1040px', 'data-sfx="pop"'); });
  } else if (sc.tipo === 'lista' || sc.tipo === 'foto') {
    let y0 = 250;
    if (sc.il) {
      h += A(sc.s + 0.05, 'zoom', `<div style="width:420px;height:420px;border-radius:50%;background:${pal.f}"></div>`, `position:absolute;left:330px;top:${y0}px`);
      h += A(sc.s + 0.1, 'draw', ilDesenho(sc.il, 380, pal, 1.5, sc.raw), `position:absolute;left:350px;top:${y0 + 20}px`);
      y0 += 470;
    }
    if (sc.img || sc.foto) {
      const src = sc.img ? IMG(sc.img) : FOTO(sc.foto); const hh = sc.ih || 560;
      h += A(sc.s + 0.05, 'kbin', `<img src="${src}" style="width:100%;height:100%;object-fit:cover;object-position:${sc.pos || '50% 50%'}">`, `position:absolute;left:70px;right:70px;top:${y0}px;height:${hh}px;border-radius:28px;overflow:hidden`, `data-e="${sc.e}"`);
      if (sc.cred) h += `<div class="cred" style="left:84px;top:${y0 + hh + 10}px;color:${ac}">${esc(sc.cred)}</div>`;
      y0 += hh + 70;
    }
    h += A(sc.s + 0.2, 'up', `<div class="k" style="color:${ac}">${esc(sc.kicker)}</div>`, `position:absolute;left:80px;top:${y0}px`);
    y0 += 60;
    if (sc.titulo) { h += A(sc.s + 0.35, 'up', `<div class="t" style="font-size:${sc.tsize || 66}px">${esc(sc.titulo)}</div>`, `position:absolute;left:80px;right:80px;top:${y0}px`); y0 += (sc.tlinhas || 1) * (sc.tsize || 66) * 1.15 + 40; }
    const gap = sc.gap || 128;
    (sc.itens || []).forEach((it, k) => {
      const icon = ICON[it.icon || 'check'](it.icon === 'x' ? '#B8785A' : ac);
      const strike = it.icon === 'x' ? 'text-decoration:line-through;text-decoration-thickness:4px;text-decoration-color:#B8785A;' : '';
      h += A(it.at, 'pop', `<div class="chip">${icon}<span style="${strike}">${esc(it.txt)}</span></div>`, `position:absolute;left:80px;top:${y0 + k * gap}px`, 'data-sfx="pop"');
    });
    (sc.destaque || []).forEach((x) => { h += A(x.at, 'stamp', `<div style="font-family:InterB;font-weight:700;font-size:${x.size || 58}px;color:${C.ardosia};background:${C.caramelo};padding:18px 36px;border-radius:18px;text-align:center">${esc(x.txt)}</div>`, `position:absolute;left:70px;right:70px;top:${x.y}px;display:flex;justify-content:center`, 'data-sfx="pop"'); });
  } else if (sc.tipo === 'galeria') {
    const fr = 'position:absolute;left:60px;right:60px;top:230px;height:820px;border-radius:30px;overflow:hidden';
    h += `<div style="${fr};background:${tom === 'escuro' ? '#384451' : '#FFFFFF'}"></div>`;
    sc.slides.forEach((sl, k) => {
      const ate = k < sc.slides.length - 1 ? sc.slides[k + 1].at : sc.e + 0.6;
      const fit = sl.fit || 'cover';
      const bg = sl.bg || (fit === 'contain' ? '#FFFFFF' : '#000');
      h += `<div class="an" data-at="${sl.at}" data-fx="slide" data-ate="${ate}" style="${fr};background:${bg}">
        <img src="${sl.foto ? FOTO(sl.foto) : IMG(sl.img)}" style="width:100%;height:100%;object-fit:${fit};object-position:${sl.pos || '50% 50%'};${fit === 'contain' ? 'padding:26px;' : ''}">
        ${sl.label ? `<div style="position:absolute;left:26px;right:26px;bottom:26px;display:flex"><div style="font-family:InterB;font-weight:700;font-size:38px;line-height:1.2;color:${C.ardosia};background:${C.caramelo};padding:14px 24px;border-radius:14px">${esc(sl.label)}</div></div>` : ''}
        ${sl.cred ? `<div style="position:absolute;right:18px;top:16px;font-family:Inter;font-weight:400;font-size:15px;color:#fff;background:rgba(0,0,0,.45);padding:5px 10px;border-radius:8px;max-width:640px;text-align:right">${esc(sl.cred)}</div>` : ''}
      </div>`;
    });
    h += A(sc.s + 0.2, 'up', `<div class="k" style="color:${ac}">${esc(sc.kicker)}</div>`, 'position:absolute;left:80px;top:1090px');
    if (sc.titulo) h += A(sc.s + 0.35, 'up', `<div class="t" style="font-size:${sc.tsize || 52}px">${esc(sc.titulo)}</div>`, 'position:absolute;left:80px;right:80px;top:1145px');
  } else if (sc.tipo === 'cta') {
    h += A(sc.s + 0.1, 'up', `<img src="${LOGO_ESC}" style="width:640px">`, 'position:absolute;left:0;right:0;top:250px;display:flex;justify-content:center');
    h += A(sc.s + 0.25, 'pulse', `<div style="width:270px;height:270px;border-radius:50%;border:3px solid ${C.caramelo};display:flex;align-items:center;justify-content:center;background:#384451">${ICON.wa(C.caramelo)}</div>`, 'position:absolute;left:405px;top:540px', 'data-sfx="ding"');
    h += A(sc.s + 0.45, 'up', `<div class="t" style="font-size:72px;text-align:center">Me chama no<br>WhatsApp</div>`, 'position:absolute;left:60px;right:60px;top:860px');
    h += A(sc.link, 'pop', `<div style="font-family:InterB;font-weight:600;font-size:40px;letter-spacing:.2em;color:${C.ardosia};background:${C.caramelo};padding:16px 34px;border-radius:14px">LINK NA BIO</div>`, 'position:absolute;left:0;right:0;top:1080px;display:flex;justify-content:center', 'data-sfx="pop"');
    if (sc.final) h += A(sc.final.at, 'pop', `<div class="chip" style="background:#384451">${ICON[sc.final.icon](C.caramelo)}<span>${esc(sc.final.txt)}</span></div>`, 'position:absolute;left:0;right:0;top:1550px;display:flex;justify-content:center', 'data-sfx="pop"');
    h += `<div style="position:absolute;left:0;right:0;top:1740px;text-align:center;font-family:InterB;font-weight:600;font-size:24px;letter-spacing:.26em;color:${C.caramelo}">@DRATATIANEAISLAN · CRO-BA 32044</div>`;
  }
  return `<section class="sc ${tom}" data-s="${sc.s}" data-e="${sc.e}" data-tom="${tom}" data-i="${i}">${h}</section>`;
}

const RENDER_JS = `
const E=(x)=>1-Math.pow(1-x,3), cl=(x)=>Math.max(0,Math.min(1,x)), EB=(x)=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const scs=[...document.querySelectorAll('.sc')];
const ans=scs.map(s=>[...s.querySelectorAll('.an')].map(el=>({el,at:+el.dataset.at,fx:el.dataset.fx,e:+(el.dataset.e||0),ate:+(el.dataset.ate||0),dr:[...el.querySelectorAll('.dr')],dz:[...el.querySelectorAll('.dz')]})));
const cap=document.getElementById('cap'), bar=document.getElementById('bar'), hdrtx=document.getElementById('hdrtx');
let lastCap=-1;
window.render=(t)=>{
  scs.forEach((s,i)=>{
    const st=+s.dataset.s, en=+s.dataset.e;
    let o=cl((t-st)/0.32); if(i===scs.length-1) o=Math.min(o,cl((DUR+0.6-t)/0.6));
    const vis = t>=st-0.01 && t<=en+0.6;
    s.style.opacity = vis?o:0; s.style.display = vis?'block':'none';
    if(!vis) return;
    s.style.transform='scale('+(1.04-0.04*E(o))+')';
    ans[i].forEach(a=>{
      const p=cl((t-a.at)/0.55), q=E(p);
      if(a.fx==='up'){a.el.style.opacity=q;a.el.style.transform='translateY('+(40*(1-q))+'px)';}
      else if(a.fx==='fade'){a.el.style.opacity=q;}
      else if(a.fx==='zoom'){a.el.style.opacity=q;a.el.style.transform='scale('+(0.6+0.4*EB(p))+')';}
      else if(a.fx==='pop'){const b=cl((t-a.at)/0.42);a.el.style.opacity=cl(b*2.5);a.el.style.transform='translateX('+(-30*(1-E(b)))+'px) scale('+(0.86+0.14*EB(b))+')';}
      else if(a.fx==='stamp'){const b=cl((t-a.at)/0.4);a.el.style.opacity=cl(b*3);a.el.style.transform='scale('+(1.5-0.5*E(b))+')';}
      else if(a.fx==='pulse'){a.el.style.opacity=q;const k=t>a.at?1+0.045*Math.sin((t-a.at)*5):1;a.el.style.transform='scale('+((0.7+0.3*EB(p))*k)+')';}
      else if(a.fx==='kb'||a.fx==='kbin'){const d=Math.max(1,a.e-a.at);const z=1.0+0.1*cl((t-a.at)/d);a.el.style.opacity=a.fx==='kb'?1:q;const img=a.el.firstElementChild;img.style.transform='scale('+z+')';if(a.fx==='kbin')a.el.style.transform='translateY('+(50*(1-q))+'px)';}
      else if(a.fx==='slide'){const o2=cl((t-a.at)/0.4)*(1-cl((t-a.ate)/0.4));a.el.style.opacity=o2;const z=1.02+0.08*cl((t-a.at)/Math.max(1,a.ate-a.at));const img=a.el.firstElementChild;img.style.transform='scale('+z+')';const lb=img.nextElementSibling;if(lb&&lb.style.bottom){const b=cl((t-a.at-0.25)/0.4);lb.style.opacity=b;lb.style.transform='translateY('+(30*(1-E(b)))+'px)';}}
      else if(a.fx==='draw'){a.el.style.opacity=1;const d=cl((t-a.at)/1.9);a.dr.forEach((el,k)=>{const dd=cl(d*1.25-k*0.012);el.style.strokeDasharray='1 1';el.style.strokeDashoffset=String(1-E(dd));});a.dz.forEach(el=>el.style.opacity=cl((t-a.at-1.2)/0.6));}
    });
  });
  // cabeçalho: cor conforme a cena atual
  let cur=scs.filter(s=>t>=+s.dataset.s).pop();
  // legenda
  let ci=-1; for(let k=0;k<CAPS.length;k++){ if(t>=CAPS[k].s && t<=CAPS[k].e+0.15){ci=k;} }
  if(ci!==lastCap){ cap.innerHTML = ci<0?'':'<div class="box">'+CAPS[ci].w.map((w,j)=>'<span class="w" data-j="'+j+'">'+w.t+'</span>').join(' ')+'</div>'; lastCap=ci; }
  if(ci>=0){ const box=cap.firstChild; const ap=cl((t-CAPS[ci].s)/0.12); box.style.transform='scale('+(0.94+0.06*ap)+')'; box.style.opacity=ap;
    [...box.children].forEach((sp,j)=>{const w=CAPS[ci].w[j]; sp.className='w'+((t>=w.s-0.03)?' on':''); }); }
  cap.style.display = (cur && cur.dataset.nocap) ? 'none':'flex';
  bar.style.width=(100*t/DUR)+'%';
};
`;

function pagina(scenes, caps, dur) {
  return `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>
  ${scenes.map(cena).join('')}
  ${hdr()}<div id="cap"></div><div id="bar"></div>
  <script>const DUR=${dur};const CAPS=${JSON.stringify(caps)};${RENDER_JS}</script></body></html>`;
}

async function renderizar(nome, scenes, words, dur, { previa = null } = {}) {
  const caps = legendas(words);
  const html = pagina(scenes, caps, dur);
  const f = path.join(V, 'build', nome + '.html'); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, html);
  const { chromium } = require('playwright');
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: W, height: H } });
  await page.goto(fileUrl(f)); await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  if (previa) { // só alguns quadros para conferência
    for (const t of previa) { await page.evaluate((t) => window.render(t), t); await page.screenshot({ path: path.join(V, 'build', `${nome}_t${String(t).replace('.', '_')}.jpg`), type: 'jpeg', quality: 80 }); }
    await b.close(); return;
  }
  const out = path.join(V, 'build', nome + '_video.mp4');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const N = Math.ceil((dur + 0.6) * FPS);
  for (let i = 0; i < N; i++) {
    const t = i / FPS; await page.evaluate((t) => window.render(t), t);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if (i % 300 === 0) process.stdout.write(`${nome} ${i}/${N}\n`);
  }
  ff.stdin.end(); await new Promise((r) => ff.on('close', r)); await b.close();
  // efeitos sonoros: whoosh nas trocas de cena, pop nos destaques, ding no CTA
  const sfx = [];
  scenes.forEach((s, i) => { if (i > 0) sfx.push(['whoosh', Math.max(0, s.s - 0.18), 0.35]); });
  const re = /data-at="([\d.]+)"[^>]*data-sfx="(\w+)"/g; let m;
  const h2 = scenes.map(cena).join('');
  while ((m = re.exec(h2))) sfx.push([m[2], +m[1], m[2] === 'ding' ? 0.3 : 0.28]);
  return { video: out, sfx };
}

module.exports = { carregarPalavras, ancora, renderizar, FACETA, PAL, legendas, cena };
