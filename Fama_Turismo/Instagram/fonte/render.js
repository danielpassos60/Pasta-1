// Lê trabalhos.json e grava cada arte em JPG. Uso: node render.js trabalhos.json
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const J=JSON.parse(fs.readFileSync(process.argv[2]));let k=0,ruins=[];const fim=J.filter(j=>j.out.includes('previa_')),J0=J.filter(j=>!j.out.includes('previa_'));
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
for(const L of [J0,fim]){k=0;await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage();while(k<L.length){const j=L[k++];fs.mkdirSync(path.dirname(j.out),{recursive:true});const t=j.html+'.html';
await p.setViewportSize({width:j.w||1080,height:j.h});await p.goto('file://'+t);await p.evaluate(()=>document.fonts.ready);
const e=await p.evaluate(()=>{const r=[];const W=innerWidth,H=innerHeight;document.querySelectorAll('h1,h2,p,li,.card,.selo,.preco,.logo,.data span,.ics div').forEach(x=>{const b=x.getBoundingClientRect();if(b.left<30||b.right>W-30||b.top<20||b.bottom>H-10)r.push('fora: '+x.textContent.slice(0,40))});document.querySelectorAll('img').forEach(i=>{if(!i.naturalWidth)r.push('imagem '+i.src)});
const c=document.querySelector('.card');if(c&&c.scrollWidth>c.clientWidth+1)r.push('cartão estourou');return r});
if(e.length)ruins.push(j.out.split('/').slice(-2).join('/')+' '+e.join(' | '));
await p.screenshot({path:j.out,type:'jpeg',quality:92})}}))}
await b.close();console.log(J.length+' artes');ruins.forEach(r=>console.log('ATENÇÃO',r))})();
