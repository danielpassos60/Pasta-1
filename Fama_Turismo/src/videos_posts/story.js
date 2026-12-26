// node story.js -> build/final/Story_Escolha_a_sua_viagem.png : tela final do vídeo como foto de story (1080x1920)
// O link da bio não existe no story: o botão fica como lugar da figurinha de link.
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERRO',e.message));
await p.goto('file://'+__dirname+'/escolha.html');await p.evaluate(()=>window.pronto);
await p.evaluate(()=>{seek(22.8);document.querySelector('.k1').textContent='Reserve pelo site';document.querySelector('#f').insertAdjacentHTML('beforeend','<div class="a" style="right:60px;top:1531px;font:600 22px I;color:#4a3a2a">Imagens ilustrativas</div>')});await p.waitForTimeout(300);
console.log(JSON.stringify(await p.evaluate(()=>['#f h1','#lg','#ma','.k1','.k2','.k3'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return [s,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]}))));
await p.screenshot({path:'build/final/Story_Escolha_a_sua_viagem.png'});await b.close()})()
