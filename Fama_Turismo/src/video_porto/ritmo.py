"""Percussão baiana original (100 bpm), feita do zero, no compasso dos cortes -> build/ritmo.wav"""
import numpy as np,json,subprocess,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;r=np.random.default_rng(5);D=json.load(open('build/tempos.json'));Z={k:(a/30,z/30) for k,(a,z) in D['blocos'].items()};DUR=D['total']/30;N=int((DUR+1)*SR)
T=lambda d:np.arange(int(d*SR))/SR;hz=lambda m:440*2**((m-69)/12);flt=lambda x,f,t,o=2:sosfilt(butter(o,f,t,fs=SR,output='sos'),x,axis=0)
def poe(x,t,g=1,p=0):
    i=int(max(0,t+r.normal(0,.0025))*SR);x=x[:N-i]*g*r.uniform(.88,1.08);B[i:i+len(x),0]+=x*np.cos((p+1)*np.pi/4);B[i:i+len(x),1]+=x*np.sin((p+1)*np.pi/4)
B=np.zeros((N,2))
def pele(f,q,d,ru,dec):
    t=T(d);w=2*np.pi*(f*t+f*q*(1-np.exp(-t*30))/30);return (np.sin(w)+.35*np.sin(1.59*w)*np.exp(-t*dec))*np.exp(-t*dec)+ru*flt(r.normal(size=len(t)),(900,5000),'band')*np.exp(-t*90)
S1=pele(58,1.6,.8,.12,5);S2=pele(76,1.4,.6,.12,7);S3=pele(98,1.3,.35,.15,11);REP=pele(330,.5,.16,.5,28);REPa=pele(410,.4,.12,.9,38);TB=pele(150,.8,.3,.25,15);TBt=flt(pele(520,.3,.13,1.3,40),300,'high')
def cx():t=T(.12);return flt(r.normal(size=len(t)),(1500,9000),'band')*np.exp(-t*42)
CX=cx();CXa=cx()*1.2;GZ=flt(r.normal(size=int(.06*SR)),6500,'high')*np.hanning(int(.06*SR))
def ago(m):t=T(.3);f=hz(m);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*(13+4*k)) for k,a in((1,1),(2.71,.5),(4.2,.25)))
A1,A2=ago(86),ago(81);PALMA=sum(np.pad(flt(r.normal(size=int(.1*SR)),(900,3200),'band')*np.exp(-T(.1)*60),(int(x*SR),int(.03*SR)-int(x*SR))) for x in(0,.011,.024))
def baixo(m,d):t=T(d);f=hz(m);e=np.minimum(1,t/.006)*np.minimum(1,(d-t)/.04);return np.tanh(1.7*(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t)))*e*np.exp(-t*1.5)
def metal(ms,d):
    t=T(d);x=sum(sum(np.sin(2*np.pi*hz(m+dt)*k*t+k)/k for k in range(1,9)) for m in ms for dt in(-.06,.07));return flt(x,3600,'low')*np.minimum(1,t/.012)*np.exp(-t*3.2)*np.minimum(1,(d-t)/.05)/len(ms)/2
def mari(m,d=.5):t=T(d);f=hz(m);return(np.sin(2*np.pi*f*t)*np.exp(-t*8)+.3*np.sin(2*np.pi*3.93*f*t)*np.exp(-t*20))
s=.15;C=16*s;AC=[(38,(62,66,69)),(43,(62,67,71)),(45,(61,64,69)),(38,(62,66,69))]
def nivel(t):
    for k,(a,z) in Z.items():
        if a-1e-6<=t<z-1e-6:return k
    return 'nada'
k=0;t0=0
while t0<DUR-.1:
    for q in range(16):
        t=t0+q*s;n=nivel(t)
        if n=='nada':continue
        baix=n in('marca','compra','fontes');leve=n in('frase','titulo','marca','fontes');vira=k%4==3 and q>=10
        raiz,ac=AC[k%4]
        if not leve:
            if q in(0,8):poe(S2,t,.55)
            if q in(4,12):poe(S1,t,.95)
            if q in(6,7,11,14,15) and not baix:poe(S3,t,.36,.2)
            poe(CXa if q in(3,6,10,12) else CX,t,.15 if q in(3,6,10,12) else .055,-.2)
            if q in(0,3,6,8,11,14) and not baix:poe(REPa if q in(3,11) else REP,t,.2,.35)
            if q in(2,5,7,10,13) :poe(TB if q in(2,10) else TBt,t,.2,-.4)
            if q in(4,12) and not baix:poe(PALMA,t,.3,.1)
            if vira and not baix:poe(REPa,t,.26,.3);poe(REP,t+s/2,.18,.3)
        if n!='fontes':poe(GZ,t,.09 if q%4==2 else .05,.5)
        if q in(0,3,6,10,12) and n!='fontes':poe(A1 if q in(0,6,12) else A2,t,.055 if not leve else .03,-.5)
        if q in((0,3,6,8,11,14) if not leve else(0,)):poe(baixo(raiz+(7 if q in(6,14) else 0)-0,.28 if not leve else 1.2),t,.3 if not leve else .24)
        if n in('abre','parque','mar','fim') and q in((0,3,6) if k%2==0 else(0,6,10,12)):poe(metal([m+12 for m in ac],.32),t,.085,.15)
        if q in(0,2,5,7,8,10,13):poe(mari(ac[(q+k)%3]+12+(12 if q in(5,13) else 0)),t,.085 if not leve else .12,.3)
    t0+=C;k+=1
# passagens de bloco: subida curta antes, impacto na entrada
for b,(a,z) in Z.items():
    if a>0 and b not in('fim',):
        t=T(.55);x=flt(r.normal(size=len(t)),(700,7000),'band')*(t/.55)**2.5;poe(x,a-.55,.22);poe(pele(48,2,1.3,.3,3.6),a,.75)
ir=r.normal(size=int(1.1*SR))*np.exp(-T(1.1)*5.5);ir=flt(ir,(300,5000),'band');ir/=np.sqrt((ir**2).sum());B+=.13*np.stack([fftconvolve(B[:,c],ir)[:N] for c in(0,1)],1)
B=np.tanh(B[:int(DUR*SR)]*1.15);fd=int(1.6*SR);B[-fd:]*=np.linspace(1,0,fd)[:,None]**1.5;sf.write('build/ritmo_cru.wav',B/np.abs(B).max()*.9,SR)
subprocess.run(['ffmpeg','-y','-v','error','-i','build/ritmo_cru.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar','48000','build/ritmo.wav'],check=True)
