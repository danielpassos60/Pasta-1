"""Trilhas originais (100 bpm), feitas do zero com os mesmos instrumentos do vídeo de identidade: sem direitos de terceiros.
python3 som.py xingo|escolha -> build/som_NOME.wav. xingo = baião em sol mixolídio; escolha = verão em lá maior."""
import sys,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)));NOME=sys.argv[1];TOT=dict(xingo=58,escolha=44)[NOME]
exec(open('../video_identidade/som.py',encoding='utf8').read().split('AC=[')[0].split('"""',2)[2].replace('TT=44',f'TT={TOT}'))
mus=np.zeros((N,2));bat=np.zeros((N,2));fx=np.zeros((N,2));bombo=[]
def zabumba(f=1.):t=T(.5);return np.sin(2*np.pi*(54*f*t+2.2*(1-np.exp(-t*30))))*np.exp(-t*7)+.18*flt(rng.normal(size=len(t)),(300,2200),'band')*np.exp(-t*60)
def bacalhau():t=T(.09);return flt(rng.normal(size=len(t)),(1500,6500),'band')*np.exp(-t*55)
def triang(o):t=T(.05+.3*o);return sum(np.sin(2*np.pi*f*t)*a for f,a in((3120,1),(5230,.8),(7410,.6),(9870,.35)))*np.exp(-t*(70-58*o))*.35
def final(ac,raiz,t0):
    poe(mus,pad(ac,4*B+1.2,1500),t0*B,.5)
    for m in[raiz+12]+ac+[ac[1]+12]:poe(mus,corda(m,2.6,.85),t0*B,.34,(m%3-1)*.4)
    poe(mus,baixo(raiz,2.2),t0*B,.24)
if NOME=='xingo':
    AC=[(43,[59,62,67,71]),(41,[57,60,65,69]),(36,[60,64,67,72]),(43,[59,62,67,74])]      # G  F  C  G
    MEL=[(0,74,.75),(.75,76,.75),(1.5,74,.5),(2,71,1),(3,67,.5),(3.5,69,.5)],[(0,72,.75),(.75,74,.75),(1.5,72,.5),(2,69,1),(3,65,.5),(3.5,67,.5)],[(0,76,.75),(.75,74,.75),(1.5,72,.5),(2,67,1),(3,72,.5),(3.5,74,.5)],[(0,71,.75),(.75,74,.75),(1.5,71,.5),(2,67,2)]
    for c in range(14):
        t0=c*4;raiz,ac=AC[c%4]
        if t0>=52:final([59,62,67,74],43,52);break
        modo=1 if t0<8 else 3 if t0<20 else 2 if t0<40 else 3                          # 1 viola só, 2 leve (roteiro), 3 cheio
        poe(mus,pad(ac,4*B+.3,(1300,1600,2300)[modo-1]),t0*B,(.5,.46,.55)[modo-1])
        for i in range(8):                                                              # viola: dedilhado em colcheias
            m=ac[(0,2,1,3,2,1,3,2)[i]];poe(mus,corda(m,1.2,.75 if modo==3 else .5),(t0+i/2)*B,(.36,.27,.32)[modo-1]*(1 if i%2==0 else .8),-.45 if i%2 else .25)
        if modo==3 or (modo==1 and c==1):
            for p,m,d in MEL[c%4]:poe(mus,corda(m+12,.55+d*B,.95),(t0+p)*B,.2 if modo==3 else .14,.35);poe(mus,marimba(m,.6),(t0+p)*B,.08 if modo==3 else 0,.35)
        if modo>1:
            for p in(0,.75,2,2.75):poe(mus,baixo(raiz if p in(0,2) else raiz+7,.42),(t0+p)*B,.125 if modo==3 else .1);poe(bat,zabumba(1.15),(t0+p)*B,.29 if modo==3 else .19);bombo.append(t0+p)
            for p in(1.5,3.5):poe(bat,bacalhau(),(t0+p)*B,.2 if modo==3 else .1,.15)
        elif c==1:
            for p in(0,.75,2,2.75):poe(bat,zabumba(),(t0+p)*B,.3)
        for i in range(16):
            if modo>1 or c==1:poe(bat,triang(1 if i%4==2 else 0),(t0+i/4)*B,(.05,.03,.085,.03)[i%4]*(1 if modo==3 else .55),.3)
        if modo==3 and t0>=8:
            for p in(1,3):poe(bat,palma(),(t0+p)*B,.16)
    CORTE=[4,8,10,12,16,20,32,40,52];GOLPE=[8,40];SOBE=[8,40]
else:
    AC=[(45,[61,64,69,73]),(42,[61,66,69,73]),(38,[62,66,69,74]),(40,[59,64,68,71])]     # A  F#m  D  E
    HK=[(0,1),(.5,2),(1.5,3),(2,2),(3,1),(3.5,2)]
    for c in range(11):
        t0=c*4;raiz,ac=AC[c%4]
        if t0>=40:final([61,64,69,73],45,40);break
        modo=1 if t0<4 else 3 if t0<28 else 2 if t0<32 else 3
        poe(mus,pad(ac,4*B+.3,(1500,1500,2700)[modo-1]),t0*B,.55)
        for i in range(8):poe(mus,corda(ac[(0,2,3,1,3,2,1,3)[i]]+(12 if modo==3 and i in(3,6) else 0),1.2,.8 if modo==3 else .5),(t0+i/2)*B,.32*(1 if i%2==0 else .78),-.4 if i%2 else .3)
        if modo==3:
            for p,q in HK:poe(mus,marimba(ac[q]+12,.8),(t0+p)*B,.19,.35)
            for p in(0,.75,1.5,2.5,3,3.5):poe(mus,baixo(raiz-(12 if raiz>43 else 0)+(12 if p==3.5 else 0),.4),(t0+p)*B,.17)
            for i in range(4):poe(bat,bumbo(),(t0+i)*B,.36);bombo.append(t0+i)
            for i in(1,3):poe(bat,palma(),(t0+i)*B,.32)
            for i in range(16):poe(bat,chim(),(t0+i/4)*B,(.05,.022,.036,.026)[i%4],.25)
            for i in range(4):poe(bat,chim(1),(t0+i+.5)*B,.06,-.2)
        else:
            for i in range(8):poe(bat,chim(),(t0+i/2)*B,.03,.25)
            if modo==2:
                for i in(0,1,2):poe(bat,bumbo(),(t0+i+1)*B,.34)
    CORTE=[4,12,16,20,24,28,29,30,31];GOLPE=[4,28,32];SOBE=[4,32]
for t in SOBE:d=min(1.9,t*B);poe(fx,subida(d),t*B-d,.28)
for t in GOLPE:poe(fx,impacto(),t*B,.3)
for t in CORTE:poe(fx,vento(.5),t*B-.24,.34)
bomba=np.ones(N)
for t in bombo:
    i=int(t*B*SR);k=T(.25);k=k[:N-i];bomba[i:i+len(k)]=np.minimum(bomba[i:i+len(k)],1-.3*np.exp(-k*12))
mus=rev(flt(mus,40,'high'),.24)*bomba[:,None];mix=mus*.9+rev(bat,.06)+rev(fx,.16)
mix*=np.clip(np.arange(N)/SR/.03,0,1)[:,None]*np.clip((DUR-np.arange(N)/SR)/1.1,0,1)[:,None]**1.3
mix/=np.abs(mix).max();cru=f'build/cru_{NOME}.wav';sai=f'build/som_{NOME}.wav';sf.write(cru,mix.astype('float32'),SR,subtype='FLOAT')
med=lambda f:subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
g=-14-float(re.findall(r'I:\s+(-[\d.]+)',med(cru))[-1])
subprocess.run(['ffmpeg','-y','-v','error','-i',cru,'-af',f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=80:level=false','-ar','48000',sai],check=True)
m=med(sai);print(NOME,'volume',re.findall(r'I:\s+(-[\d.]+)',m)[-1],'pico',re.findall(r'Peak:\s+(-?[\d.]+)',m)[-1],'duração',sf.info(sai).duration)
y,_=sf.read(sai)
for a in range(0,TOT,4):x=y[int(a*B*SR):int((a+4)*B*SR)];FF=np.abs(np.fft.rfft(x.mean(1)))**2;f=np.fft.rfftfreq(len(x),1/SR);tot=FF.sum();print(a,round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1),'g/m/a%',*(round(100*FF[(f>=p)&(f<q)].sum()/tot) for p,q in((0,150),(150,2000),(2000,24000))))
