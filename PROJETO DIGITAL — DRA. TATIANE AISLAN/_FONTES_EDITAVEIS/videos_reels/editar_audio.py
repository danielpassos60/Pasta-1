# Corta silêncios/repetições e devolve: áudio editado + palavras com tempos no novo timeline
import json, subprocess, numpy as np, sys
SR=48000
CORR={'1_facetas':{'cirurgiã -dentista':'cirurgiã-dentista','de nada,':'inflamada,','reunir,':'roer unha,','arranjar':'ranger','e resina':'em resina'},
      '2_siso':{'cirurgia -dentista':'cirurgiã-dentista'},'3_carie':{'manchia':'manchinha','cirurgia -dentista':'cirurgiã-dentista'}}
REMOVE={'2_siso':[(46.9,50.25)]}   # primeira "E quem decide isso não é a idade."
def load(n):
    raw=subprocess.run(["ffmpeg","-v","error","-i",f"audio/{n}.m4a","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32).copy()
def words(n, extra=None):
    d=json.load(open(f"trans/{n}.json")); ws=[]
    for s in d:
        for w in s['words']: ws.append(dict(w=w['w'].strip(),s=w['s'],e=w['e']))
    return ws
def run(n):
    a=load(n); ws=words(n)
    if n=='1_facetas':  # insere trecho reconhecido isoladamente
        fix=[('um',74.5),('resultado',74.8),('natural',75.1),('que',75.6),('combine',76.1),('com',76.5),('você.',76.8),('Quer',78.0)]
        i=next(k for k,w in enumerate(ws) if w['w']=='sempre'); ws[i]['s']=74.2; ws[i]['e']=74.45
        j=next(k for k,w in enumerate(ws) if w['w']=='saber' and w['s']>77)
        new=[dict(w=t,s=s,e=s+0.28) for t,s in fix]
        ws=ws[:i+1]+new+ws[j:]
    rem=REMOVE.get(n,[])
    ws=[w for w in ws if not any(a0<=w['s']<a1 for a0,a1 in rem)]
    # grupos de fala
    keep=[]; cur=[ws[0]['s']-0.12, ws[0]['e']]
    for w in ws[1:]:
        gap=w['s']-cur[1]
        inrem=any(cur[1]<=a0 and w['s']>=a1-0.1 for a0,a1 in rem)
        if gap>0.42 or inrem: keep.append(cur); cur=[w['s']-0.10, w['e']]
        else: cur[1]=max(cur[1],w['e'])
    keep.append(cur); keep[-1][1]+=0.35
    # monta áudio com micro-fades e pausas de 0.30s (silêncio ambiente do próprio áudio não é preciso)
    out=[]; tmap=[]; t=0.0; fade=int(0.012*SR); PAUSA=0.30
    for k,(a0,a1) in enumerate(keep):
        a0=max(0,a0); seg=a[int(a0*SR):int(a1*SR)].copy()
        seg[:fade]*=np.linspace(0,1,fade); seg[-fade:]*=np.linspace(1,0,fade)
        tmap.append((a0,a1,t)); out.append(seg); t+=len(seg)/SR
        if k<len(keep)-1: out.append(np.zeros(int(PAUSA*SR),dtype=np.float32)); t+=PAUSA
    y=np.concatenate(out)
    def m(x):
        for a0,a1,t0 in tmap:
            if a0-0.2<=x<=a1+0.05: return round(t0+(x-a0),3)
        return None
    # correções palavra a palavra (sequência de origem -> tokens de destino), distribuindo os tempos
    nws=[dict(w=w['w'],s=m(w['s']),e=m(w['e'])) for w in ws]
    for src,dst in CORR.get(n,{}).items():
        sw=src.split(' '); dw=dst.split(' '); k=0
        while k<=len(nws)-len(sw):
            if [x['w'] for x in nws[k:k+len(sw)]]==sw:
                t0=nws[k]['s']; t1=nws[k+len(sw)-1]['e']; step=(t1-t0)/len(dw)
                nws[k:k+len(sw)]=[dict(w=d,s=round(t0+q*step,3),e=round(t0+(q+1)*step,3)) for q,d in enumerate(dw)]
                k+=len(dw)
            else: k+=1
    y.astype(np.float32).tofile(f"edit/{n}.f32")
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i",f"edit/{n}.f32",
      "-af","highpass=f=80,afftdn=nf=-28,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-14:TP=-1.5:LRA=7",
      "-ar","48000","-c:a","pcm_s16le",f"edit/{n}.wav"])
    json.dump(nws,open(f"edit/{n}_words.json","w"),ensure_ascii=False,indent=0)
    print(n,'original',round(len(a)/SR,1),'s → editado',round(len(y)/SR,1),'s | palavras',len(nws),'| sem tempo',sum(1 for w in nws if w['s'] is None))
for n in sys.argv[1:]: run(n)
