import numpy as np, wave
SR=48000
def save(name,x,stereo=False):
    x=np.clip(x,-1,1); d=(x*32767).astype(np.int16)
    with wave.open(f'sons/{name}.wav','wb') as w:
        w.setnchannels(2 if stereo else 1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes())
rng=np.random.default_rng(7)
def env(n,a,r):  # ataque/release exponenciais
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/r); return e
def lp(x,fc):  # passa-baixa 1 polo
    a=np.exp(-2*np.pi*fc/SR); y=np.zeros_like(x); acc=0.0
    for i in range(len(x)): acc=(1-a)*x[i]+a*acc; y[i]=acc
    return y
# WHOOSH: ruído filtrado com varredura de banda
n=int(0.55*SR); t=np.arange(n)/SR; noise=rng.standard_normal(n)
fc=300+2800*np.sin(np.pi*t/0.55)**2
y=np.zeros(n); acc=0.0
for i in range(n):
    a=np.exp(-2*np.pi*fc[i]/SR); acc=(1-a)*noise[i]+a*acc; y[i]=acc
hp=y-lp(y,200)
w=hp*np.sin(np.pi*np.minimum(1,t/0.55))**1.6
save('whoosh',0.55*w/np.abs(w).max())
# POP: blip suave
n=int(0.16*SR); t=np.arange(n)/SR; f=700+500*np.exp(-t/0.02)
ph=2*np.pi*np.cumsum(f)/SR; p=np.sin(ph)*np.exp(-t/0.035)+0.3*np.sin(2*ph)*np.exp(-t/0.02)
save('pop',0.45*p/np.abs(p).max())
# DING: sino suave
n=int(2.2*SR); t=np.arange(n)/SR
d=sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/dc) for f,a,dc in [(1318.5,1,.9),(1975.5,.5,.6),(2637,.25,.35),(659.25,.35,1.2)])
d*=np.minimum(1,t/0.004); save('ding',0.4*d/np.abs(d).max())
# TRILHA: pad + piano suave (C - Am - F - G), 72 bpm, 4 compassos em loop ~ 13,3 s
bpm=72; beat=60/bpm; bar=4*beat
chords=[[261.63,329.63,392.00,493.88],[220.00,261.63,329.63,392.00],[174.61,220.00,261.63,329.63],[196.00,246.94,293.66,392.00]]
L=int(4*bar*SR); mus=np.zeros((L,2))
for ci,ch in enumerate(chords):
    s0=int(ci*bar*SR); nb=int(bar*SR)+int(1.5*SR); tt=np.arange(nb)/SR
    e=np.minimum(1,tt/1.2)*np.exp(-np.maximum(0,tt-bar)/0.6)
    pad=sum(np.sin(2*np.pi*f/2*tt+0.3*np.sin(2*np.pi*0.25*tt))+0.4*np.sin(2*np.pi*f*tt*1.003) for f in ch)*e*0.06
    for k in range(2):
        seg=pad if k==0 else np.roll(pad,240)
        end=min(L,s0+nb); mus[s0:end,k]+=seg[:end-s0]
        if s0+nb>L: mus[:s0+nb-L,k]+=seg[end-s0:]
    # arpejo tipo piano
    for j,f in enumerate([ch[0]*2,ch[2]*2,ch[1]*2,ch[3]*2,ch[2]*2,ch[1]*2,ch[3]*2,ch[2]*2]):
        st=s0+int(j*beat/2*SR); nn=int(1.6*SR); tt=np.arange(nn)/SR
        note=(np.sin(2*np.pi*f*tt)+0.35*np.sin(4*np.pi*f*tt)*np.exp(-tt/0.25))*np.exp(-tt/0.55)*np.minimum(1,tt/0.003)*0.045
        pan=0.35+0.3*((j%3)/2)
        for k,g in enumerate([1-pan,pan]):
            end=min(L,st+nn); mus[st:end,k]+=g*note[:end-st]
            if st+nn>L: mus[:st+nn-L,k]+=g*note[end-st:]
mus=np.stack([lp(mus[:,0],3200),lp(mus[:,1],3200)],1)
mus/=np.abs(mus).max(); mus*=0.6
st=np.empty(L*2); st[0::2]=mus[:,0]; st[1::2]=mus[:,1]
save('trilha_loop',st,stereo=True)
print('sons ok', round(L/SR,1),'s de loop')
