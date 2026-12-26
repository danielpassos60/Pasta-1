"""Cortes no compasso (100 bpm, 30 qps = 18 quadros por tempo). python3 corte.py xingo|escolha -> build/base_NOME.mp4"""
import subprocess,sys,json,os,numpy as np,cv2
from multiprocessing import Pool
os.chdir(os.path.dirname(os.path.abspath(__file__)));cv2.setNumThreads(1)
W,H,B=1080,1920,18
# clipe, início (s), tempos, foco horizontal (início, fim), zoom (início, fim), cor (saturação, contraste, calor), foco vertical (0 topo, 1 base)
V=dict(xingo=[('9074953',1,4,.63,.67,1.0,1.05,(1.3,1.08,.01)),('12174015',.6,4,.24,.30,1.16,1.2,(1.45,1.14,.02),0),('9172842',2,2,.76,.74,1.0,1.05,(1.3,1.1,.01)),('8377664',1,2,.36,.42,1.0,1.05,(1.6,1.2,.03)),
 ('pir1',0,4,.36,.44,1.0,1.08,(1.2,1.06,.01)),('9083643',2,4,.74,.70,1.0,1.05,(1.2,1.08,.01)),('9425628',.5,12,.40,.46,1.0,1.06,(1.5,1.15,.02)),('8377664',.4,8,.40,.48,1.0,1.05,(1.6,1.2,.03)),('9172842',15.5,12,.72,.76,1.0,1.06,(1.3,1.1,.01)),(None,0,6,0,0,1,1,None)],
 escolha=[('41288818',1,4,.40,.45,1.0,1.05,(1.25,1.08,.0)),('31987673',1,8,.26,.34,1.0,1.06,(1.15,1.06,.01)),('9172842',2,4,.76,.74,1.0,1.05,(1.3,1.1,.01)),('12174015',.6,4,.24,.30,1.16,1.2,(1.45,1.14,.02),0),
 ('r02',24,4,.42,.48,1.16,1.2,(1.15,1.07,0),1),('r01',11,4,.30,.36,1.0,1.05,(1.15,1.07,0)),(None,0,16,0,0,1,1,None)])
def corte(a):
    nome,k=a;n,ini,tp,x0,x1,z0,z1,cor,fy=(*V[nome][k],.5)[:9];N=tp*B
    out=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',f'build/c/{nome}_{k:02d}.mp4'],stdin=subprocess.PIPE);falta=0
    if n is None:
        f=np.full((H,W,3),(67,42,20),np.uint8).tobytes()
        for i in range(N):out.stdin.write(f)
    else:
        ff=None;foto=f'../../Videos_Instagram/fonte/fotos_hd/{n}.jpg'
        if n=='pir1':
            u=cv2.imread(foto);s=H*1.12/u.shape[0];u=cv2.resize(u,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);h,w=u.shape[:2]
        else:
            arq=f'build/v/{n}.mp4';j=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,avg_frame_rate','-of','json',arq]))['streams'][0];w,h=j['width'],j['height'];p,q=map(int,j['avg_frame_rate'].split('/'));passo=max(1,round(p/q/30))
            ff=subprocess.Popen(['ffmpeg','-v','error','-ss',str(ini),'-i',arq,'-vf',f'select=not(mod(n\\,{passo}))','-frames:v',str(N),'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
        sat,con,cal=cor
        for i in range(N):
            if ff:
                r=ff.stdout.read(w*h*3)
                if len(r)==w*h*3:u=np.frombuffer(r,np.uint8).reshape(h,w,3)
                else:falta+=1
            t=i/(N-1);z=z0+(z1-z0)*t;s=H/h*z;cw=W/s;cx=np.clip(w*(x0+(x1-x0)*t),cw/2,w-cw/2);ch=H/s;cy=ch/2+(h-ch)*fy
            g=cv2.warpAffine(u,np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]]),(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
            g=(g-.5)*con+.5;m=g.mean(2,keepdims=True);g=m+(g-m)*sat;g[...,2]+=cal;g[...,0]-=cal
            out.stdin.write((np.clip(g,0,1)*255).astype(np.uint8).tobytes())
    out.stdin.close();out.wait();return nome,k,n,falta
if __name__=='__main__':
    for x in sys.argv[1:]:
        nome,_,ks=x.partition(':')  # xingo:1,7 refaz só esses cortes
        with Pool(3) as p:
            for r in p.imap_unordered(corte,[(nome,int(k)) for k in (ks.split(',') if ks else range(len(V[nome])))]):
                if r[3]:print('faltaram quadros',r)
        open(f'build/l_{nome}.txt','w').write(''.join(f"file 'c/{nome}_{k:02d}.mp4'\n" for k in range(len(V[nome]))));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'build/l_{nome}.txt','-c','copy',f'build/base_{nome}.mp4'],check=True)
        print(nome,subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'build/base_{nome}.mp4']).decode().strip(),'quadros; esperado',sum(c[2] for c in V[nome])*B)
