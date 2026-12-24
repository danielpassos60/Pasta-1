"""Recorte da música enviada pelo cliente (build/musica.mp3), no compasso do vídeo -> build/musica.wav
Trechos em tempos (105 bpm) da música; as emendas caem na batida. Ficam de fora os versos de duplo sentido."""
import subprocess,numpy as np,soundfile as sf,json
SR=48000;BT=60/105;F0=.524;PRE=.018;X=.014
P=[(60,100),(108,112),(128,136),(140,156),(108,112),(28,88),(236,251)]  # começa direto no "Bem-vindo à Bahia"
subprocess.run(['ffmpeg','-y','-v','error','-i','build/musica.mp3','-ar',str(SR),'-ac','2','build/m48.wav'],check=True);y,_=sf.read('build/m48.wav')
D=json.load(open('build/tempos.json'))['total']/30;o=np.zeros((int((D+1)*SR),2));t=0;nx=int(X*SR);r=np.sin(np.linspace(0,np.pi/2,nx))[:,None]
for k,(a,b) in enumerate(P):
    i=int((F0+a*BT-PRE)*SR);n=int((b-a)*BT*SR)+nx;s=y[i:i+n].copy()
    if k==len(P)-1:s=y[i:].copy()
    s[:nx]*=r
    if k<len(P)-1:s[-nx:]*=r[::-1]
    j=int(round((t*BT-PRE)*SR));
    if j<0:s=s[-j:];j=0
    s=s[:len(o)-j];o[j:j+len(s)]+=s;t+=b-a
assert t==147,t
o=o[:int(D*SR)];f=int(.35*SR);o[-f:]*=np.linspace(1,0,f)[:,None];sf.write('build/musica_cru.wav',np.clip(o,-1,1),SR)
subprocess.run(['ffmpeg','-y','-v','error','-i','build/musica_cru.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9','-ar',str(SR),'build/musica.wav'],check=True);print('ok',D)
