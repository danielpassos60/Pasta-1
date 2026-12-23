// Fotografa o site no ar (celular e computador) e grava o globo quadro a quadro. Uso: node capturas.js [celular|desktop|globo]
const{chromium}=require('playwright'),fs=require('fs'),O=__dirname+'/build/t/',U='https://famaturismooficial.com.br',q=process.argv[2];
(async()=>{const b=await chromium.launch({args:['--lang=pt-BR']});
const abre=async(w,h,e,m)=>{const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:e,isMobile:m,hasTouch:m,locale:'pt-BR',timezoneId:'America/Bahia',ignoreHTTPSErrors:true});const p=await c.newPage();await p.addInitScript(()=>{const s=document.createElement('style');s.textContent='#nf-badge,[id*="netlify"],a[href*="netlify.com"],iframe[src*="netlify"]{display:none!important}*{scrollbar-width:none}';document.documentElement.appendChild(s)});return p};
const rola=async p=>{const H=await p.evaluate(()=>document.body.scrollHeight),h=p.viewportSize().height;for(let y=0;y<H;y+=h*.6){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(110)}await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(500)};
const limpa=p=>p.addStyleTag({content:'#nl-badge-frame{display:none!important}'});
const vai=async(p,u)=>{await p.goto(U+u,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600)};
if(q==='celular'){const p=await abre(390,844,2.5,true);
 for(const[n,u]of[['home','/'],['viagem','/viagens/porto-seguro-arraial-dajuda/'],['mala','/monte-sua-mala/'],['gpt','/pergunte-ao-chatgpt/'],['entrar','/entrar/'],['destinos','/destinos/']]){
  await vai(p,u);await rola(p);await limpa(p);
  if(n==='mala'){for(let i=0;i<9;i++)await p.locator('.mala__grupo label').nth(i).click();await p.waitForTimeout(700)}
  await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(300);await p.screenshot({path:O+n+'_topo.png'});if(n==='home')await p.screenshot({path:O+'home_cel.png'});await p.addStyleTag({content:'.wf,.barra-mob{display:none!important}'});await p.screenshot({path:O+n+'.png',fullPage:true});
  if(n==='viagem'){console.log(JSON.stringify(await p.evaluate(()=>['.reserva','.reserva__ops','.reserva .btn--coral','header'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return[s,r.x,r.y+scrollY,r.width,r.height]}))));console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('h2')].map(h=>[h.innerText,h.getBoundingClientRect().y+scrollY]))));
   await p.addStyleTag({content:'.wf,.barra-mob{display:none!important}'});await p.locator('.reserva .qtd button').nth(1).click();await p.waitForTimeout(150);await p.locator('.reserva').screenshot({path:O+'reserva2.png'});console.log(decodeURIComponent(await p.locator('.reserva .btn--coral').getAttribute('href')));await p.locator('.reserva .qtd button').nth(0).click();await p.waitForTimeout(150);await p.locator('.reserva').screenshot({path:O+'reserva1.png'})}
  if(n==='mala')console.log('mala',JSON.stringify(await p.evaluate(()=>['.mala__lado','.mala__grupo'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return[s,r.y+scrollY,r.height]}))));
  if(n==='gpt')console.log('gpt',JSON.stringify(await p.evaluate(()=>['.perg','.perg__cx','.perg__acoes'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return[s,r.y+scrollY,r.height]}))))}}
if(q==='desktop'){const p=await abre(1280,800,1.75,false);for(const[n,u]of[['d_home','/'],['d_viagem','/viagens/canions-do-xingo-piranhas/']]){await vai(p,u);await rola(p);await limpa(p);await p.screenshot({path:O+n+'_topo.png'});await p.screenshot({path:O+n+'.png',fullPage:true})}}
if(q==='globo'){const p=await abre(560,900,2,false);await p.clock.install();await p.goto(U+'/',{waitUntil:'load'});await p.clock.runFor(500);await p.addStyleTag({content:'.globo canvas{width:540px!important;height:640px!important;max-width:none!important;aspect-ratio:auto!important}'});
 const cv=p.locator('.globo canvas');await cv.scrollIntoViewIfNeeded();await p.clock.pauseAt(new Date(Date.now()+60000));
 for(let i=0;i<20;i++){await p.waitForTimeout(80);await p.clock.runFor(1)}
 const alvos={135:'Xingó',200:'Natal',265:'Porto Seguro'};
 for(let i=0;i<330;i++){await p.clock.runFor(i%3?33:34);if(alvos[i]){const t=p.locator('.globo button, .globo__lista button, button').filter({hasText:alvos[i]}).first();if(await t.count())await t.evaluate(e=>e.click());else console.log('sem',alvos[i])}
  fs.writeFileSync(O+`globo/${String(i).padStart(3,'0')}.webp`,Buffer.from((await cv.evaluate(c=>c.toDataURL('image/webp',.92))).split(',')[1],'base64'))}}
await b.close();console.log(q,'ok')})().catch(e=>{console.error(e);process.exit(1)})
