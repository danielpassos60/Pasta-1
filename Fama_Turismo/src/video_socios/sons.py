"""Trilha e efeitos feitos do zero (sem direitos de terceiros) + mixagem com a voz -> build/som.wav"""
import numpy as np,json,re,subprocess,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;rng=np.random.default_rng(8);DUR=json.load(open('build/partes.json'))['dur'];N=int(DUR*SR)+SR;PT={p['nome']:p for p in json.load(open('build/partes.json'))['partes']}
flt=lambda x,f,t,o=2:sosfilt(butter(o,f,t,fs=SR,output='sos'),x,axis=0)
T=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12)
def env(n,a,r):
    e=np.ones(n);A=int(a*SR);R=int(r*SR);e[:A]=np.linspace(0,1,A);e[-R:]*=np.linspace(1,0,R)**1.6;return e
def poe(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=len(b):return
    x=x[:len(b)-i]
    if x.ndim==1:x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    b[i:i+len(x)]+=x*g
ir=rng.normal(size=(int(2.4*SR),2))*np.exp(-T(2.4)*2.9)[:,None];ir=flt(flt(ir,5200,'low'),260,'high');ir/=np.sqrt((ir**2).sum(0))
rev=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
# ---------- trilha: 96 bpm, ré maior, violão/marimba suave, baixo e percussão leve
B=60/96;C=4*B;AC=[(50,[62,66,69,73]),(47,[62,66,69,74]),(43,[62,67,71,74]),(45,[61,64,69,73])]
def corda(m,d,br=.5):
    n=int(SR/hz(m));L=int(d*SR);x=np.zeros(L);x[:n]=flt(rng.uniform(-1,1,n),2600+2600*br,'low');from scipy.signal import lfilter
    a=np.zeros(n+2);a[0]=1;a[n]=-.4985;a[n+1]=-.4985;return lfilter([1],a,x)*env(L,.001,.12)
def marimba(m,d=.9):
    t=T(d);f=hz(m);return(np.sin(2*np.pi*f*t)*np.exp(-t*6)+.28*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*17)+.06*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*40))*env(len(t),.002,.05)
def pad(ms,d):
    t=T(d);o=np.zeros((len(t),2))
    for m in ms:
        for c in(0,1):
            for dt in(-.05,.06):
                f=hz(m+dt*(1 if c else -1));o[:,c]+=sum(np.sin(2*np.pi*f*k*t+rng.uniform(0,6))/k**1.7 for k in range(1,6))
    return flt(o,1700,'low')*env(len(t),.55,.7)[:,None]/len(ms)/4
def bumbo():t=T(.32);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*32))/1))*np.exp(-t*12)
def chim():t=T(.07);return flt(rng.normal(size=len(t)),7000,'high')*np.exp(-t*70)
def estalo():t=T(.16);return flt(rng.normal(size=len(t)),(1100,4200),'band')*(np.exp(-t*34)+.5*np.exp(-np.maximum(0,t-.012)*60)*(t>.012))
bed=np.zeros((N,2));se=np.zeros((N,2));k=0;t0=0
CORDA={m:corda(m,1.5) for m in range(55,90)};MAR={m:marimba(m) for m in range(60,96)}
FUTURO=60.2;cheio=lambda t:not(PT['onibus']['ini']+12.5<t<PT['site']['ini']-.3 or t>DUR-3.2)
while t0<DUR:
    raiz,ac=AC[k%4];poe(bed,pad(ac,C+.7),t0,.5)
    t=T(C);f=hz(raiz);b=(np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*env(len(t),.02,.4)*np.exp(-t*.5);poe(bed,b,t0,.2)
    pd=[0,2,1,3,2,1,3,2] if k%8<4 else [0,1,2,3,1,2,3,1]
    for i,q in enumerate(pd):
        tt=t0+i*B/2+(.012 if i%2 else 0);poe(bed,CORDA[ac[q]+(12 if i in(3,6) else 0)],tt,.15*(1 if i%2==0 else .72),-.35)
        if k%4>=2 and i in(0,3,6):poe(bed,MAR[ac[(q+1)%4]+12],tt,.1,.4)
    if cheio(t0):
        for i in(0,2):poe(bed,bumbo(),t0+i*B,.33)
        for i in(1,3):poe(bed,estalo(),t0+i*B,.075,.1)
        for i in range(8):poe(bed,chim(),t0+i*B/2,.03 if i%2 else .017,.3)
    t0+=C;k+=1
bed=rev(bed,.2);bed=flt(bed,42,'high')
# ---------- efeitos
def vento(): # passagem
    t=T(.62);x=rng.normal(size=(len(t),2));e=np.sin(np.pi*np.clip(t/.62,0,1))**2.2;lo=flt(x,(300,1200),'band');hi=flt(x,(1200,5200),'band');m=(t/.62)[:,None];return(lo*(1-m)*1.6+hi*m*.9)*e[:,None]*.5
def pop():t=T(.13);return np.sin(2*np.pi*(380*t+1500*t*t*2.2))*np.exp(-t*30)*env(len(t),.002,.02)
def pulo():t=T(.3);return np.sin(2*np.pi*(190*t+620*t*t))*np.sin(np.pi*t/.3)**.8*.55
def clique():t=T(.05);return(flt(rng.normal(size=len(t)),(1800,6000),'band')*np.exp(-t*160)*1.4+np.sin(2*np.pi*1150*t)*np.exp(-t*110)*.5)
def tecla():t=T(.035);return flt(rng.normal(size=len(t)),(1500+rng.uniform(0,900),5200),'band')*np.exp(-t*190)*1.1
def papel():t=T(.24);x=flt(rng.normal(size=len(t)),(900,6500),'band');return x*(np.exp(-((t-.06)/.045)**2)*.55+np.exp(-((t-.15)/.02)**2)*.8)
_i=[0];ESC=[74,78,81,86,85,81]
def nota():_i[0]+=1;return marimba(ESC[_i[0]%6],.6)*.75
def mensagem():
    o=np.zeros(int(.6*SR))
    for m,a in((81,0),(86,.1)):x=marimba(m,.45);i=int(a*SR);o[i:i+len(x)]+=x
    return o
def brilho():
    o=np.zeros((int(2*SR),2))
    for i,m in enumerate([74,78,81,85,86,90]):poe(o,marimba(m,.9)*.5,i*.075,.8,(i%3-1)*.6)
    return rev(o,.5)
def final():
    o=np.zeros((int(3*SR),2))
    for m in(50,62,66,69,74,78):poe(o,corda(m,2.6,.9) if m>55 else marimba(m,1.6),0,.42)
    return rev(o,.5)
src=re.search(r'\[\[.*\]\]',open('build/som.json').read()).group();G=dict(vento=.34,pop=.42,pulo=.4,clique=.5,tecla=.33,papel=.36,nota=.24,mensagem=.42,brilho=.4,final=.6)
fx=np.zeros((N,2))
for t,n,v in json.loads(src):poe(fx,globals()[n](),t,v*G[n])
# ---------- mixagem: a trilha abaixa quando há voz
voz,sr=sf.read('build/voz_final.wav');assert sr==SR,sr;voz=voz if voz.ndim==1 else voz.mean(1);voz=np.pad(voz,(0,max(0,N-len(voz))))[:N]
a=np.abs(voz);bl=480;e=np.array([a[i:i+bl].max() for i in range(0,N,bl)]);e=np.convolve((e>.02).astype(float),np.ones(45)/45,'same');e=np.interp(np.arange(N),np.arange(len(e))*bl+bl/2,np.clip(e*1.4,0,1))
bed/=np.sqrt((bed**2).mean());fx_duck=1-.35*e
bed*=(10**(-23/20)*(1-e)+10**(-32.5/20)*e)[:,None];bed*=np.clip(np.arange(N)/SR/.8,0,1)[:,None]*np.clip((DUR-np.arange(N)/SR)/2.2,0,1)[:,None]
mix=voz[:,None]*np.ones(2)*1.0+bed+fx*fx_duck[:,None]*.8;mix=mix[:int(DUR*SR)]
sf.write('build/som_cru.wav',mix.astype('float32'),SR,subtype='FLOAT')
_m=subprocess.run('ffmpeg -hide_banner -i build/som_cru.wav -af ebur128 -f null - 2>&1 | tail -14',shell=True,capture_output=True,text=True).stdout;ganho=-15-float(re.search(r'I:\s+(-[\d.]+)',_m).group(1));print('ganho',ganho)
subprocess.run('ffmpeg -y -v error -i build/som_cru.wav -af "volume=GdB,alimiter=limit=0.84:attack=4:release=90:level=false" -ar 48000 build/som.wav && ffmpeg -hide_banner -i build/som.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak:|LRA:"'.replace('GdB',f'{ganho:.2f}dB'),shell=True)
for n,x,y in(('voz',7,14),('só música',.1,.9),('fim',175,177)):print(n,round(20*np.log10(np.sqrt((bed[int(x*SR):int(y*SR)]**2).mean())+1e-9),1))
