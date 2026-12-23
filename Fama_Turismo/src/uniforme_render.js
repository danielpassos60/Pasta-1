const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const R=path.resolve(__dirname,'..'),O=R+'/Identidade_08/07_Uniforme/',jobs=JSON.parse(fs.readFileSync(R+'/src/build/uniforme.json'));
(async()=>{const b=await chromium.launch();
await Promise.all(jobs.map(async j=>{const s=fs.readFileSync(O+j.nome+'.svg','utf8'),css='<style>*{margin:0}svg{display:block}@page{size:'+j.w+'mm '+j.h+'mm;margin:0}</style>';
if(j.pdf){const p=await b.newPage();await p.setContent(css+s);await p.pdf({path:O+j.nome+'.pdf',width:j.w+'mm',height:j.h+'mm',printBackground:true,pageRanges:'1'});await p.close()}
if(j.png){const c=await b.newContext({viewport:{width:Math.round(j.w),height:Math.round(j.h)},deviceScaleFactor:j.png});const p=await c.newPage();await p.setContent(css+s.replace(/width="[^"]+" height="[^"]+"/,'width="100%" height="100%"').replace('<svg','<svg style="width:100vw;height:100vh"'));await p.screenshot({path:O+j.nome+'.png',omitBackground:true});await c.close()}}));
await b.close()})()
