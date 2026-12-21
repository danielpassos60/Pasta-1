const path=require('path'); const fs=require('fs'); const {execFileSync}=require('child_process');
const R=require(process.env.ROT || './roteiros'); const {renderizar,cena}=require('./motor');
function sfxDe(scenes){const sfx=[];scenes.forEach((s,i)=>{if(i>0)sfx.push(['whoosh',Math.max(0,s.s-0.18),0.35]);});scenes.forEach(s=>(s.slides||[]).forEach((sl,k)=>{if(k>0)sfx.push(['whoosh',Math.max(0,sl.at-0.15),0.18]);}));const re=/data-at="([\d.]+)"[^>]*data-sfx="(\w+)"/g;let m;const h2=scenes.map(cena).join('');while((m=re.exec(h2)))sfx.push([m[2],+m[1],m[2]==='ding'?0.3:0.28]);return sfx;}
const OUT='/home/user/Pasta-1/PROJETO DIGITAL — DRA. TATIANE AISLAN/06_REELS/VIDEOS_PRONTOS';
const NOMES={facetas:'Reels01_O_que_e_faceta_em_resina',siso:'Reels02_Preciso_tirar_o_siso',carie:'Reels03_A_carie_comeca_sem_dor'};
(async()=>{
  for (const f of process.argv.slice(2)) {
    const v=R[f](); const t0=Date.now();
    const video=process.env.REMUX?path.join(__dirname,'build',v.nome+'_video.mp4'):(await renderizar(v.nome,v.scenes,v.words,v.dur)).video; const sfx=sfxDe(v.scenes);
    const D=v.dur+0.6, voz=path.join(__dirname,'edit',v.nome+'.wav'), mus=path.join(__dirname,'sons',{facetas:'trilha_facetas.wav',siso:'trilha_siso.wav',carie:'trilha_carie.wav'}[f]);
    const ins=['-i',video,'-i',voz,'-i',mus]; let fc=[]; let k=3;
    sfx.forEach(([n,at,vol])=>{ ins.push('-i',path.join(__dirname,'sons',n+'.wav')); fc.push(`[${k}:a]adelay=${Math.round(at*1000)}|${Math.round(at*1000)},volume=${vol},aformat=channel_layouts=stereo[s${k}]`); k++; });
    fc.push(`[1:a]aformat=channel_layouts=stereo,apad,atrim=0:${D},asplit=2[v1][v2]`);
    fc.push(`[2:a]atrim=0:${D},highpass=f=90,equalizer=f=2500:t=q:w=1:g=-3,volume=${process.env.MUSVOL||0.32},afade=t=in:d=0.8,afade=t=out:st=${D-2.2}:d=2.2[m0]`);
    fc.push(`[m0][v2]sidechaincompress=threshold=0.1:ratio=4:attack=40:release=700[m1]`);
    const sl=sfx.map((_,i)=>`[s${i+3}]`).join('');
    fc.push(`[v1][m1]${sl}amix=inputs=${2+sfx.length}:normalize=0:duration=first,alimiter=limit=0.95,atrim=0:${D}[a]`);
    fs.mkdirSync(OUT,{recursive:true});
    const out=path.join(OUT,NOMES[f]+'.mp4');
    execFileSync('ffmpeg',['-v','error','-y',...ins,'-filter_complex',fc.join(';'),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',String(D),'-movflags','+faststart',out]);
    const info=execFileSync('ffprobe',['-v','error','-show_entries','format=duration,size','-of','default=nw=1',out]).toString().replace(/\n/g,' ');
    console.log('PRONTO',f,info,'em',Math.round((Date.now()-t0)/1000),'s');
  }
})().catch(e=>{console.error(e);process.exit(1)});
