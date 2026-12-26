"""Cortes no compasso (105 bpm, o mesmo do vídeo aprovado de Porto Seguro), só com vídeos.
python3 corte.py 1 3 5   -> build/base_N.mp4 e build/dados_N.js (sem número: todos). 1:0,7 refaz só esses cortes"""
import subprocess,sys,json,os,numpy as np,cv2
from multiprocessing import Pool
os.chdir(os.path.dirname(os.path.abspath(__file__)));cv2.setNumThreads(1)
from roteiro import V,COR,AUTOR
W,H=1080,1920;B=30*60/105;ANT={l.split()[0]:1 for l in open('../video_porto/clipes.txt')}
def fonte(n):
    d=(f'../video_porto/build/k/{n}.mp4',f'../video_porto/build/v/{n}.mp4') if n in ANT else (f'build/v/{n}.mp4',f'../videos_posts/build/v/{n}.mp4')
    return next(p for p in d if os.path.exists(p))
def info(p):
    j=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,avg_frame_rate:format=duration','-of','json',p]));s=j['streams'][0];a,b=map(int,s['avg_frame_rate'].split('/'));return s['width'],s['height'],a/b,float(j['format']['duration'])
def lista(v):
    t=0;r=[]
    for bl,cs in V[v]['blocos']:
        for c in cs:r.append((bl,c,round(t*B),round((t+c[2])*B)));t+=c[2]
    return r
def corte(a):
    v,k=a;L=lista(v);bl,c,q0,q1=L[k];n,ini,tp,x0,x1,z0,z1=c[:7];vel=c[7] if len(c)>7 else 1;fy=c[8] if len(c)>8 else .5;N=q1-q0;p=fonte(n);w,h,qps,dur=info(p);falta=0
    passo=max(1,int(vel*qps/30+.5));ini=max(0,min(ini,dur-(N+3)*passo/qps))
    # só a parte da imagem que vai aparecer é lida (4K inteiro à toa deixa tudo lento)
    novo=(k==0 or L[k-1][0]!=bl);am=0 if bl in('capa','marca','compra','fontes','frase') else (.05 if novo else .03);mz=max(z0,z1)+am;larg=min(w,h/min(z0,z1)*W/H)
    e=max(0,min(x0,x1)*w-larg/2);d=min(w,max(x0,x1)*w+larg/2)
    if d-e<larg:e=max(0,min(e,w-larg));d=min(w,e+larg)
    e=int(e)//2*2;lw=int(np.ceil((d-e)/2))*2;lw=min(lw,w-e)
    ff=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-ss',str(ini),'-i',p,'-vf',f'select=not(mod(n\\,{passo})),crop={lw}:{h}:{e}:0','-frames:v',str(N),'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    o=f'build/c/{v}_{k:02d}.mp4';out=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','13','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',o],stdin=subprocess.PIPE)
    sat,con,cal,bri=COR.get(n,(1.16,1.07,0,.005));u=None
    for i in range(N):
        b=ff.stdout.read(lw*h*3)
        if len(b)==lw*h*3:u=np.frombuffer(b,np.uint8).reshape(h,lw,3)
        else:falta+=1
        t=i/max(1,N-1);es=t*t*(3-2*t) if tp>=4 else t;z=z0+(z1-z0)*t+am*np.exp(-i/7);ch=h/z;cw=ch*W/H
        if cw>lw:cw=lw;ch=cw*H/W
        cx=np.clip(w*(x0+(x1-x0)*es)-e,cw/2,lw-cw/2);cy=ch/2+(h-ch)*fy;s=W/cw
        g=cv2.warpAffine(u,np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]]),(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        if s>1.25:g=cv2.addWeighted(g,1.45,cv2.GaussianBlur(g,(0,0),1.6),-.45,0) # nitidez só no que foi ampliado
        g=g.astype(np.float32)/255;g=(g-.5)*con+.5+bri;m=g.mean(2,keepdims=True);g=m+(g-m)*sat;g[...,2]+=cal;g[...,0]-=cal
        out.stdin.write((np.clip(g,0,1)*255).astype(np.uint8).tobytes())
    out.stdin.close();out.wait();ff.kill();return v,k,n,falta
def dados(v):
    L=lista(v);b={}
    for bl,_,a,z in L:b.setdefault(bl,[a,z])[1]=z
    ids={c[0] for _,c,_,_ in L};real=set(V[v].get('reais',()));au=lambda s:sorted({AUTOR[i] for i in s if AUTOR[i]},key=str.lower);d={**{k:x for k,x in V[v].items() if k not in('blocos','reais')},'blocos':b,'total':L[-1][3],'f1':au(ids&real),'f2':au(ids-real),'cod':sorted((i for i in ids if not AUTOR[i]),key=int)}
    open(f'build/dados_{v}.js','w').write('const D='+json.dumps(d,ensure_ascii=False));return L[-1][3]
if __name__=='__main__':
    os.makedirs('build/c',exist_ok=True);T=[]
    for x in sys.argv[1:] or map(str,V):
        v,_,ks=x.partition(':');T+=[(int(v),int(k)) for k in (ks.split(',') if ks else range(len(lista(int(v)))))]
    with Pool(4) as p:
        for r in p.imap_unordered(corte,T):
            if r[3]:print('faltaram quadros',r)
    for v in sorted({t[0] for t in T}):
        q=dados(v);open(f'build/l_{v}.txt','w').write(''.join(f"file 'c/{v}_{k:02d}.mp4'\n" for k in range(len(lista(v)))));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'build/l_{v}.txt','-c','copy',f'build/base_{v}.mp4'],check=True)
        n=int(subprocess.check_output(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'build/base_{v}.mp4']).decode().strip().strip(','));print('vídeo',v,n,'quadros' if n==q else f'ERRO: esperado {q}',round(n/30,1),'s')
