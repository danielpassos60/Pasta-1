"""Vídeo "de cara nova": imagens de fundo no compasso (100 bpm, 30 qps = 18 quadros por tempo).
python3 corte.py PARTE TOTAL -> build/c/NN.mp4 ; python3 corte.py junta -> build/base.mp4"""
import subprocess,sys,json,numpy as np,cv2
W,H,B=1080,1920,18;V='../video_porto/build/v/'
# clipe, início (s), tempos, foco horizontal (início, fim), zoom (início, fim). None = tela coberta pela arte
C=[('r08',.3,4,.46,.52,1.0,1.06),('r04',.3,8,.5,.58,1.0,1.08),(None,0,12,0,0,1,1),('r02',24,1,.42,.46,1.0,1.05),('r09',12,1,.5,.5,1.0,1.05),('r15',3,1,.42,.44,1.04,1.0),('r06',1.5,1,.5,.5,1.0,1.05),('r19',18,4,.44,.5,1.0,1.05),('r01',11,4,.30,.36,1.0,1.05),('r07',31.5,8,.42,.5,1.0,1.05)]
def corte(k):
    n,ini,tp,x0,x1,z0,z1=C[k];N=tp*B;out=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','2',f'build/c/{k:02d}.mp4'],stdin=subprocess.PIPE)
    if n is None:
        f=np.full((H,W,3),(67,42,20),np.uint8).tobytes()
        for i in range(N):out.stdin.write(f)
    else:
        j=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,avg_frame_rate','-of','json',V+n+'.mp4']))['streams'][0];w,h=j['width'],j['height'];a,b=map(int,j['avg_frame_rate'].split('/'));passo=max(1,round(a/b/30))
        # passo inteiro: pula sempre o mesmo número de quadros, sem engasgo
        ff=subprocess.Popen(['ffmpeg','-v','error','-ss',str(ini),'-i',V+n+'.mp4','-vf',f'select=not(mod(n\\,{passo}))','-frames:v',str(N),'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE);falta=0
        for i in range(N):
            r=ff.stdout.read(w*h*3)
            if len(r)==w*h*3:u=np.frombuffer(r,np.uint8).reshape(h,w,3)
            else:falta+=1
            t=i/(N-1);z=z0+(z1-z0)*t;ch=h/z;cw=ch*W/H
            if cw>w:cw=w;ch=cw*H/W
            x=x0+(x1-x0)*t;cx=np.clip(w*x,cw/2,w-cw/2);s=W/cw
            g=cv2.warpAffine(u,np.float32([[s,0,W/2-cx*s],[0,s,H/2-h/2*s]]),(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
            g=np.clip((g-.5)*1.07+.505,0,1);m=g.mean(2,keepdims=True);out.stdin.write((np.clip(m+(g-m)*1.14,0,1)*255).astype(np.uint8).tobytes())
        if falta:print(n,'faltaram',falta)
    out.stdin.close();out.wait()
if sys.argv[1]=='junta':
    open('build/l.txt','w').write(''.join(f"file 'c/{k:02d}.mp4'\n" for k in range(len(C))));subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','build/l.txt','-c','copy','build/base.mp4'],check=True)
    print(subprocess.check_output(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0','build/base.mp4']).decode().strip(),'quadros; esperado',sum(c[2] for c in C)*B)
else:
    for k in range(int(sys.argv[1]),len(C),int(sys.argv[2])):corte(k)
