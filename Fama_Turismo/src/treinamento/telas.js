// Abre o painel de verdade com dados inventados, faz cada tarefa do guia e fotografa as telas.
const{chromium}=require('playwright'),fs=require('fs'),path=require('path');
const S=path.resolve(__dirname,'../../site/public'),O=__dirname+'/build/',U='https://guia.local';
(async()=>{const b=await chromium.launch({args:['--lang=pt-BR'],env:{...process.env,LANG:'pt_BR.UTF-8',LANGUAGE:'pt_BR'}});let D=null,acessos=[{id:'u1',email:'socio1@exemplo.com',ultimo:'2026-12-22'},{id:'u2',email:'socio2@exemplo.com',ultimo:''}];const erros=[];
const abre=async(w,h,esc)=>{const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:esc,locale:'pt-BR',timezoneId:'America/Bahia',colorScheme:'light',permissions:['clipboard-read','clipboard-write']});
 await c.route(U+'/**',async r=>{const u=new URL(r.request().url());
  if(u.pathname==='/api/painel'){if(r.request().method()==='GET')return r.fulfill({json:{eu:'socio1@exemplo.com',dados:D||{}}});const p=r.request().postDataJSON();
   if(p.op==='acessos')return r.fulfill({json:{lista:acessos}});if(p.op==='acesso-criar'){acessos.push({id:'u9',email:p.email,ultimo:''});return r.fulfill({json:{resultado:'criado'}})}
   const c=D[p.col];if(p.op==='set')c[p.id]=p.dados;else if(p.op==='update')c[p.id]={...c[p.id],...p.dados};else delete c[p.id];return r.fulfill({json:{ok:true}})}
  let f=S+u.pathname;if(u.pathname==='/painel/')f=S+'/painel/index.html';let t=fs.readFileSync(f);if(f.endsWith('.html'))t=String(t).replace('// ---------- contas','window.__ex=exemplo;// ---------- contas');
  return r.fulfill({body:t,contentType:f.endsWith('.html')?'text/html':f.endsWith('.js')?'text/javascript':'font/woff2'})});
 const p=await c.newPage();p.on('pageerror',e=>erros.push(e.message));p.on('console',m=>m.type()==='error'&&erros.push(m.text()));return p};
let p=await abre(1200,800,2),q=p;await p.goto(U+'/painel/');await p.waitForFunction(()=>window.__ex);
await p.waitForSelector('#aviso:not([hidden]) >> text=Usar os dados reais');await p.screenshot({path:O+'exemplo.png'});await p.click('text=Usar os dados reais');console.log('dados reais vazios, aviso some:',await p.locator('#aviso').isHidden(),'| botao exemplo:',await p.locator('text=Mostrar exemplo').count());const ex=await p.evaluate(()=>window.__ex());D=Object.fromEntries(Object.entries(ex).map(([k,l])=>[k,Object.fromEntries(l.map(({id,...r})=>['id00'+id,{...r,...(r.viagemId?{viagemId:'id00'+r.viagemId}:{})}]))]));
for(const v of Object.values(D.viagens))v.lugares=42;D.eventos={};D.lancamentos={...D.lancamentos};
await p.close();p=await abre(1200,800,2);await p.goto(U+'/painel/');await p.waitForSelector('#heroi');await p.evaluate(()=>document.fonts.ready);
const ok=(n,c)=>console.log(c?'ok ':'FALHOU ',n),foto=(n,o={})=>p.screenshot({path:O+n+'.png',...o}),msg=()=>p.locator('#msg').innerText(),ir=async h=>{await p.evaluate(h=>location.hash=h,h);await p.waitForTimeout(150)};
ok('modo real, sem aviso de exemplo',await p.locator('#aviso').isHidden());await foto('visao');
// vender
await p.setViewportSize({width:1200,height:1000});await p.click('text=Vender passagem');await p.selectOption('#f-viagemId',{index:1});await p.fill('#f-nome','Marina Souza');await p.fill('#f-zap','71 90000-4321');await p.fill('#f-nasc','1990-04-12');await p.fill('#f-assento','34');await p.fill('#f-pg','200');
const val=await p.inputValue('#f-valor');console.log('valor sugerido',val);await p.locator('#dlg').screenshot({path:O+'vender.png'});await p.click('#fo .b:has-text("Salvar")');await p.waitForSelector('#msg:not([hidden])');ok('venda salva: '+await msg(),(await msg())==='Salvo.');
const R=()=>Object.values(D.reservas).find(r=>r.nome==='Marina Souza'),V=Object.keys(D.viagens).find(k=>k===R().viagemId);ok('pagamento inicial gravado',R().pagamentos[0].valor===200);
await p.setViewportSize({width:1200,height:800});await p.waitForTimeout(4700);await ir('viagem-'+V);await foto('viagem');ok('assento ocupado no mapa',await p.locator('.bus button.dv[aria-label*="Marina"]').count()===1);
await p.locator('.bus button[aria-label*="Marina"]').click();await p.locator('#dlg').screenshot({path:O+'ficha.png'});
await p.click('text=Registrar pagamento');ok('sugere o que falta',(await p.inputValue('#f-valor')).startsWith(String(R().valor-200)));await p.locator('#dlg').screenshot({path:O+'pagamento.png'});await p.fill('#f-valor','100');await p.click('#fo .b:has-text("Salvar")');await p.waitForTimeout(300);ok('segundo pagamento somado',R().pagamentos.length===2);
await p.click('text=Copiar lista');await p.waitForTimeout(150);console.log(await msg(),'|',(await p.evaluate(()=>navigator.clipboard.readText())).split('\n').slice(0,3).join(' / '));
// cancelar
await p.locator('.bus button[aria-label*="Marina"]').click();await p.click('text=Cancelar passagem');await p.waitForTimeout(300);console.log(await msg());ok('assento liberado',await p.locator('.bus button[aria-label*="Marina"]').count()===0);
// despesa repetida
await p.locator('text=Custos da viagem').scrollIntoViewIfNeeded();await ir('financeiro');await p.click('text=Lançar despesa');await p.fill('#f-valor','210');await p.fill('#f-desc','Internet');await p.selectOption('#f-categoria','Custo fixo');await p.fill('#f-rep','3');await p.locator('#dlg').screenshot({path:O+'despesa.png'});await p.click('#fo .b:has-text("Salvar")');await p.waitForTimeout(500);
const L=Object.values(D.lancamentos).filter(l=>l.desc==='Internet'&&true);ok('repetiu 3 meses: '+L.map(l=>l.data+' '+l.status),L.length===3);for(const k in D.lancamentos)if(D.lancamentos[k].desc==='Internet')delete D.lancamentos[k];
await p.reload();await p.waitForSelector('table');await foto('financeiro');await p.click('button:has-text("A pagar")');await foto('apagar');
await ir('clientes');await foto('clientes');await ir('calendario');for(let i=0;i<3;i++)await p.click('text=Próximo');await foto('calendario');await ir('anuncios');await foto('anuncios');await ir('fornecedores');await foto('fornecedores');
await ir('acessos');await p.waitForSelector('text=socio2');await p.click('text=Dar acesso a um sócio');await p.fill('#f-email','socio3@exemplo.com');await p.fill('#f-senha','senhaprovisoria');await p.locator('#dlg').screenshot({path:O+'acesso.png'});await p.click('#fo .b:has-text("Salvar")');await p.waitForTimeout(300);console.log(await msg());acessos.pop();await p.reload();await p.waitForSelector('text=socio2');await foto('acessos');
await ir('viagens');await p.click('text=Nova viagem');await p.locator('#dlg').screenshot({path:O+'novaviagem.png'});
const c=await abre(390,780,3);await c.goto(U+'/painel/');await c.waitForSelector('#heroi');await c.evaluate(()=>document.fonts.ready);await c.screenshot({path:O+'cel_visao.png'});await c.goto(U+'/painel/#viagem-'+V);await c.waitForSelector('.bus');await c.locator('.bus').scrollIntoViewIfNeeded();await c.screenshot({path:O+'cel_bus.png'});
console.log('erros:',erros);await b.close()})().catch(e=>{console.error(e);process.exit(1)})
