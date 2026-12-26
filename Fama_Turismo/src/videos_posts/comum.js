// tempo em compassos: 1 tempo = 0,6 s (100 bpm)
const B=.6,L=gsap.timeline({paused:true});
const cena=(q,a,z)=>L.set(q,{visibility:"visible"},a*B).set(q,{visibility:"hidden"},z*B-.001);
// entra: fica escondido desde o começo e aparece no tempo t (em segundos)
const entra=(q,de,t,o={})=>{L.set(q,{opacity:0},0);const p={};for(const k in de)p[k]=k==="scale"||k==="opacity"?1:0;L.fromTo(q,{opacity:0,...de},{...p,opacity:1,duration:.55,ease:"expo.out",...o,immediateRender:false},t)};
const sobe=(q,t,d=.5)=>{L.set(q+" i",{yPercent:118},Math.max(0,t-.1));L.fromTo(q+" i",{yPercent:118},{yPercent:0,duration:d,ease:"expo.out",stagger:.07,immediateRender:false},t)};
const deriva=(q,a,z,s=1.03,o="0 50%")=>L.fromTo(q,{scale:1},{scale:s,transformOrigin:o,duration:(z-a)*B,ease:"none",immediateRender:false},a*B);
const fecha=T=>{window.T=T*B;window.seek=t=>{L.seek(Math.min(t,window.T-.001),false)};window.pronto=document.fonts.ready.then(()=>Promise.all([...document.images].map(i=>i.decode())))};
const ZAP='<svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M3 21l1.6-4.7A9 9 0 1 1 8 19.6z"/><path d="M9 7.800c-1 3.400 3.800 8.600 7.400 7.500l.6-2-2.500-1.200-1.200 1.200c-1.200-.5-2.300-1.700-2.800-3l1.200-1-1.100-2z" fill="currentColor" stroke="none"/></svg>';
document.querySelectorAll('.zap').forEach(e=>e.insertAdjacentHTML('afterbegin',ZAP));
