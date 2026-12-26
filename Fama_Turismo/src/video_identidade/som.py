"""Trilha original do vídeo (100 bpm, ré maior), feita do zero: sem direitos de terceiros. -> build/som.wav"""
import numpy as np,soundfile as sf,subprocess,re
from scipy.signal import butter,sosfilt,fftconvolve,lfilter
SR=48000;B=.6;TT=44;DUR=TT*B;N=int(DUR*SR);rng=np.random.default_rng(12)
T=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12)
flt=lambda x,f,t,o=2:sosfilt(butter(o,f,t,fs=SR,output='sos'),x,axis=0)
def env(n,a,r):
    e=np.ones(n);A=max(1,int(a*SR));R=max(1,int(r*SR));e[:A]=np.linspace(0,1,A);e[-R:]*=np.linspace(1,0,R)**1.6;return e
def poe(b,x,t,g=1,pan=0):
    i=int(round(t*SR))
    if i>=len(b):return
    if x.ndim==1:x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.3
    x=x[:len(b)-i];b[i:i+len(x)]+=x*g
ir=rng.normal(size=(int(2.6*SR),2))*np.exp(-T(2.6)*2.6)[:,None];ir=flt(flt(ir,5600,'low'),240,'high');ir/=np.sqrt((ir**2).sum(0))
rev=lambda x,g:x+g*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
def corda(m,d,br=.6):
    n=int(SR/hz(m));L=int(d*SR);x=np.zeros(L);x[:n]=flt(rng.uniform(-1,1,n),2400+3000*br,'low');a=np.zeros(n+2);a[0]=1;a[n]=a[n+1]=-.4983;return lfilter([1],a,x)*env(L,.001,.12)
def marimba(m,d=.9):t=T(d);f=hz(m);return(np.sin(2*np.pi*f*t)*np.exp(-t*5.5)+.28*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*17)+.06*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*40))*env(len(t),.002,.05)
def pad(ms,d,br=1900):
    t=T(d);o=np.zeros((len(t),2))
    for m in ms:
        for c in(0,1):
            for dt in(-.06,0,.07):
                f=hz(m+dt*(1 if c else -1));o[:,c]+=sum(np.sin(2*np.pi*f*k*t+rng.uniform(0,6))/k**1.5 for k in range(1,8))
    return flt(o,br,'low')*env(len(t),.12,.4)[:,None]/len(ms)/5
def bumbo():t=T(.36);return np.sin(2*np.pi*(47*t+3.4*(1-np.exp(-t*34))))*np.exp(-t*9.5)+.25*flt(rng.normal(size=len(t)),3000,'high')*np.exp(-t*240)
def palma():
    t=T(.26);x=flt(rng.normal(size=(len(t),2)),(900,5200),'band');e=sum(np.exp(-np.maximum(0,t-d)*150)*(t>=d) for d in(0,.011,.022))*.5+np.exp(-np.maximum(0,t-.03)*22)*(t>=.03)*.8;return x*e[:,None]
def chim(o=0):t=T(.05+.16*o);return flt(rng.normal(size=len(t)),7500,'high')*np.exp(-t*(75-52*o))
def baixo(m,d):t=T(d);f=hz(m);return np.tanh(1.5*(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.14*np.sin(6*np.pi*f*t)))*env(len(t),.006,.05)*np.exp(-t*1.4)
def subida(d):t=T(d);x=rng.normal(size=(len(t),2));u=t/d;lo=flt(x,(400,1600),'band');hi=flt(x,(2200,9000),'band');return(lo*(1-u)[:,None]+hi*u[:,None])*(u**2.4)[:,None]*env(len(t),.05,.02)[:,None]
def impacto():
    t=T(2.2);o=np.sin(2*np.pi*(36*t+6*(1-np.exp(-t*14))))*np.exp(-t*2.6);r=flt(rng.normal(size=(len(t),2)),(300,6500),'band')*np.exp(-t*4.2)[:,None]*.35;return o[:,None]*.95+r
def vento(d=.5):t=T(d);x=rng.normal(size=(len(t),2));e=np.sin(np.pi*t/d)**2.2;return flt(x,(700,5200),'band')*e[:,None]*.5
AC=[(38,[62,66,69,74]),(37,[61,64,69,73]),(35,[62,66,71,74]),(43,[62,67,71,74])]   # D  A/C#  Bm  G
mus=np.zeros((N,2));bat=np.zeros((N,2));fx=np.zeros((N,2));arp=[0,2,3,1,2,3,1,2]
for c in range(11):
    t0=c*4;raiz,ac=AC[(c+2)%4];fim=t0>=40
    cheio=8<=t0<24 or 28<=t0<40
    if fim:raiz,ac=AC[0]
    poe(mus,pad(ac+([raiz+24] if cheio else []),4*B+.3+(1.2 if fim else 0),1500 if t0<8 else 2600 if cheio else 1100),t0*B,.62 if cheio else .5)
    if fim:
        for m in(50,57,62,66,69,74,78):poe(mus,corda(m,2.4,.9),t0*B,.34,(m%3-1)*.4)
        poe(mus,baixo(38,2.2),t0*B,.24);break
    for i in range(8):                                   # arpejo de cordas em colcheias
        m=ac[arp[i]%4]+(12 if cheio and i in(2,5) else 0);poe(mus,corda(m,1.3,.8 if cheio else .4),(t0+i/2)*B,(.36 if cheio else .3)*(1 if i%2==0 else .78),-.4 if i%2 else .3)
    if cheio:
        for i,q in((0,0),(1.5,1),(2.5,2),(3,3),(3.5,2)):poe(mus,marimba(ac[q]+12,.8),(t0+i)*B,.17,.35)
        for i in(0,.75,1.5,2,2.75,3.5):poe(mus,baixo(raiz,.4 if i not in(0,2) else .44),(t0+i)*B,.15)
        for i in range(4):poe(bat,bumbo(),(t0+i)*B,.36)
        for i in(1,3):poe(bat,palma(),(t0+i)*B,.34)
        for i in range(16):poe(bat,chim(),(t0+i/4)*B,(.05,.022,.034,.026)[i%4],.25)
        for i in range(4):poe(bat,chim(1),(t0+i+.5)*B,.06,-.2)
    elif t0<8:
        for i in range(8):poe(bat,chim(),(t0+i/2)*B,.03 if t0 else .018,.25)
        if t0==4:
            for i in(0,2):poe(bat,bumbo(),(t0+i)*B,.4)
for i in range(4):poe(bat,bumbo(),(24+i)*B,.4);poe(fx,vento(.34),(24+i)*B-.14,.34)     # um golpe por corte
for i in range(16):poe(bat,palma(),(26+i/8)*B,.05+.012*i)                              # rufo antes de "a mesma excelência"
poe(fx,subida(2.3),8*B-2.3,.34);poe(fx,impacto(),8*B,.36);poe(fx,subida(1.9),28*B-1.9,.3);poe(fx,impacto(),28*B,.32);poe(fx,impacto(),40*B,.2)
for t in(4,12,16,20,22,23,36):poe(fx,vento(.5),t*B-.24,.42)
bomba=np.ones(N)                                         # a harmonia respira com o bumbo
for t in list(range(8,24))+list(range(28,40)):
    i=int(t*B*SR);k=T(.3);bomba[i:i+len(k)]=np.minimum(bomba[i:i+len(k)],1-.42*np.exp(-k*11))
mus=rev(flt(mus,40,'high'),.24)*bomba[:,None];mix=mus*.9+rev(bat,.05)+rev(fx,.16)
mix*=np.clip(np.arange(N)/SR/.03,0,1)[:,None]*np.clip((DUR-np.arange(N)/SR)/1.1,0,1)[:,None]**1.3
mix/=np.abs(mix).max();sf.write('build/cru.wav',mix.astype('float32'),SR,subtype='FLOAT')
med=lambda f:subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
g=-14-float(re.findall(r'I:\s+(-[\d.]+)',med('build/cru.wav'))[-1])
subprocess.run(['ffmpeg','-y','-v','error','-i','build/cru.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.84:attack=3:release=80:level=false','-ar','48000','build/som.wav'],check=True)
m=med('build/som.wav');print('volume',re.findall(r'I:\s+(-[\d.]+)',m)[-1],'pico',re.findall(r'Peak:\s+(-?[\d.]+)',m)[-1],'duração',sf.info('build/som.wav').duration)
y,_=sf.read('build/som.wav')
for a in range(0,44,4):x=y[int(a*B*SR):int((a+4)*B*SR)];F=np.abs(np.fft.rfft(x.mean(1)))**2;f=np.fft.rfftfreq(len(x),1/SR);tot=F.sum();print(a,'rms',round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1),'grave%',round(100*F[f<150].sum()/tot),'médio%',round(100*F[(f>=150)&(f<2000)].sum()/tot),'agudo%',round(100*F[f>=2000].sum()/tot))
