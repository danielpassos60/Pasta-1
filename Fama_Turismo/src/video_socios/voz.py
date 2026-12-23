"""Corta a gravação (só os trechos bons), limpa a voz e grava build/voz_final.wav + build/partes.json"""
import json,subprocess,numpy as np,wave
SR=48000
subprocess.run('ffmpeg -y -v error -i voz.m4a -af highpass=f=75,afftdn=nr=10:nf=-45 -ar 48000 -ac 1 limpa.wav',shell=True,cwd='build',check=True)
x=np.frombuffer(wave.open('build/limpa.wav').readframes(10**9),np.int16).astype(np.float32)/32768
# (parte, inicio, fim) aproximados; o corte exato procura o ponto mais silencioso perto dali
P=[('abre',.62,8.4),('marca',8.86,21.75),('uniforme',35.0,52.35),('onibus',63.45,88.35),('site',98.2,115.75),('extras',117.6,132.5),
('painel',135.1,138.6),('painel',139.9,158.75),('insta',159.35,161.8),('insta',162.6,167.42),('insta',168.88,174.5),('drive',175.45,185.25),('fim',207.72,234.25)]
q=SR//100; e=np.array([np.sqrt((x[i:i+q]**2).mean()) for i in range(0,len(x)-q,q)])
def quieto(t,j=.14):
    a=max(int((t-j)*100),0);b=min(int((t+j)*100),len(e)-1);return (a+int(np.argmin(e[a:b])))/100
lim=10**(-38/20)
def apara(a,b,maxs):
    """trechos com fala entre a e b, encurtando silêncios longos para maxs"""
    i,j=int(a*100),int(b*100);v=e[i:j]>lim;o=[];k=0;s=i
    while k<len(v):
        if v[k]:k+=1;continue
        m=k
        while m<len(v) and not v[m]:m+=1
        d=(m-k)/100
        if k==0:s=i+max(m-6,0)
        elif m==len(v):o.append((s/100,min(i+k+16,j)/100));return o
        elif d>maxs:o.append((s/100,(i+k)/100+maxs/2));s=i+m-int(maxs*50)
        k=m
    o.append((s/100,j/100));return o
INTRO,GAP,FINAL=6.6,.55,3.0;f=int(.012*SR);saida=[np.zeros(int(INTRO*SR),np.float32)];t=INTRO;mapa=[];partes=[]
for k,(n,a,b) in enumerate(P):
    prox=P[k+1][0] if k+1<len(P) else None
    a=quieto(a);b=quieto(b);ini=t
    for u,w in apara(a,b,.34):
        c=x[int(u*SR):int(w*SR)].copy();c[:f]*=np.linspace(0,1,f);c[-f:]*=np.linspace(1,0,f);mapa.append((u,w,t));saida.append(c);t+=len(c)/SR
    if partes and partes[-1]['nome']==n:partes[-1]['fim']=round(t,3)
    else:partes.append(dict(nome=n,ini=round(ini,3),fim=round(t,3)))
    g=FINAL if prox is None else .16 if prox==n else GAP;saida.append(np.zeros(int(g*SR),np.float32));t+=int(g*SR)/SR
y=np.concatenate(saida);w=wave.open('build/corte.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());w.close()
subprocess.run('ffmpeg -y -v error -i corte.wav -af "equalizer=f=220:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.1:g=2.5,deesser=i=0.25,acompressor=threshold=-22dB:ratio=2.6:attack=8:release=160:makeup=2,loudnorm=I=-16:TP=-2:LRA=7" -ar 48000 voz_final.wav && ffmpeg -y -v error -i voz_final.wav -ar 16000 -ac 1 vf16.wav',shell=True,cwd='build',check=True)
json.dump(dict(dur=round(t,3),partes=partes,mapa=mapa),open('build/partes.json','w'),indent=0);print(round(t,2));[print(p) for p in partes]
