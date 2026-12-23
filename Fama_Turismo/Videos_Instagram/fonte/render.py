"""Monta o vídeo: câmera nas fotos, textos animados, transições e o avião no rastro. Antes: python3 fotos_hd.py. Uso: python3 render.py N [segundo] (com segundo, grava só um quadro de teste)"""
import sys,json,os,subprocess,math,numpy as np,cv2
cv2.setNumThreads(1);AQ=os.path.dirname(os.path.abspath(__file__));FO=AQ+'/fotos_hd/'
W,H,FPS=1080,1920,30;NAVY=np.full((H,W,3),(67,42,20),np.uint8);ESC=np.full((H,W,3),(45,27,11),np.uint8);TR=.55
V=[v for v in json.load(open(AQ+'/build/videos.json')) if v['n']==int(sys.argv[1])][0];C=V['cenas']
ease=lambda t:1-(1-min(max(t,0),1))**3
suave=lambda t:(lambda t:t*t*(3-2*t))(min(max(t,0),1))
def png(f):
    a=cv2.imread(f,cv2.IMREAD_UNCHANGED).astype(np.float32);return a[...,:3],a[...,3:]/255
def cola(im,cam,x,y,o=1):
    c,a=cam;x,y=int(x),int(y);h,w=a.shape[:2];x0,y0=max(x,0),max(y,0);x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0 or o<=0:return
    s=np.s_[y0-y:y1-y,x0-x:x1-x];r=im[y0:y1,x0:x1];al=a[s]*o;r[:]=(r*(1-al)+c[s]*al+.5).astype(np.uint8)
yy=np.linspace(0,1,H,dtype=np.float32)
def curva(p):return np.repeat(np.interp(yy,[a for a,_ in p],[b for _,b in p]).astype(np.float32)[:,None],W,1)
SO={'b':curva([(0,.45),(.18,.18),(.32,0),(.42,.05),(.62,.5),(.8,.72),(1,.8)]),'t':curva([(0,.55),(.25,.5),(.8,.62),(1,.75)])}
def carrega(c):
    if c.get('ok'):return
    if c['foto']:
        i=cv2.imread(FO+c['foto']+'.jpg');h,w=i.shape[:2];k=max(W/w,H/h);zm=max(c['mov'][2],c['mov'][5]);i=cv2.resize(i,None,fx=k*zm,fy=k*zm,interpolation=cv2.INTER_AREA if k*zm<1 else cv2.INTER_CUBIC)
        g=cv2.cvtColor(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);i=cv2.addWeighted(i,1.18,g,-.18,3);c['im']=i;c['zm']=zm
    c['cam']=[(png(l['png']),l['x'],l['y'],l['d']) for l in json.load(open(c['base']+'.json'))];c['ok']=1
def cena(c,t):
    """t em segundos desde a entrada da cena"""
    carrega(c)
    if c['foto']:
        i=c['im'];h,w=i.shape[:2];p=min(t/(c['dur']+TR),1);p=.75*p+.25*suave(p);x0,y0,z0,x1,y1,z1=c['mov'];z=(z0+(z1-z0)*p)/c['zm'];fx=x0+(x1-x0)*p;fy=y0+(y1-y0)*p
        # nas fotos deitadas, limita o passeio para a câmera não correr
        sx,sy=w*z-W,h*z-H;L=300
        if sx*abs(x1-x0)>L:q=L/(sx*abs(x1-x0));mx=(x0+x1)/2;fx=mx+(fx-mx)*q
        if sy*abs(y1-y0)>L:q=L/(sy*abs(y1-y0));my=(y0+y1)/2;fy=my+(fy-my)*q
        im=cv2.warpAffine(i,np.float32([[z,0,-sx*fx],[0,z,-sy*fy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);a=SO[c['sombra']];im=cv2.blendLinear(im,ESC,1-a,a)
    else:im=NAVY.copy()
    for cam,x,y,d in c['cam']:
        e=ease((t-d)/.6)
        if e>0:cola(im,cam,x,y+70*(1-e),e)
    return im
T0=np.cumsum([0]+[c['dur'] for c in C]);LOGO=png(AQ+'/build/logo.png');AVI=cv2.imread(AQ+'/build/av.png',cv2.IMREAD_UNCHANGED);IL=png(AQ+'/build/ilus.png')
Y=lambda x:1520+16*math.sin(x/110)
def quadro(s):
    n=min(int(np.searchsorted(T0,s,'right'))-1,len(C)-1);t=s-T0[n];im=cena(C[n],t)
    if n and t<TR:
        a=cena(C[n-1],C[n-1]['dur']+t);p=suave(t/TR);k=n%3
        if n==len(C)-1 or k==0:im=cv2.addWeighted(a,1-p,im,p,0)
        elif k==1:d=int(W*p);im=np.hstack([a[:,d:],im[:,:d]]);im=np.ascontiguousarray(im)
        else:d=int(H*p);im=np.vstack([a[d:],im[:d]]);im=np.ascontiguousarray(im)
    if n>1:C[n-2].update(im=None,cam=None,ok=0)
    u=T0[-2];o=1 if s<u else 1-ease((s-u)/.5);cola(im,LOGO,60,212,ease((s-.1)/.6)*o)
    if V['ilus']:cola(im,IL,60,1570,o)
    # rastro e avião
    px=70+940*s/60 if s<59 else 70+940*59/60+(s-59)**2*400;cam=im.copy()
    for x in range(70,1016,24):cv2.circle(cam if x>px-34 else im,(int(x*16),int(Y(x)*16)),int(4.6*16),(255,255,255),-1,cv2.LINE_AA,4)
    im=cv2.addWeighted(cam,.4,im,.6,0) if px<1000 else im
    if px<1000:
        for x in range(70,1016,24):
            if x<=px-34:cv2.circle(im,(int(x*16),int(Y(x)*16)),int(4.6*16),(255,255,255),-1,cv2.LINE_AA,4)
    g=-math.degrees(math.atan(16/110*math.cos(px/110)));q=cv2.warpAffine(AVI,cv2.getRotationMatrix2D((80,80),g,.62),(160,160),flags=cv2.INTER_AREA).astype(np.float32);cola(im,(q[...,:3],q[...,3:]/255),px-80,Y(px)-80)
    return im
if __name__=='__main__':
    if len(sys.argv)>2:
        for s in sys.argv[2:]:cv2.imwrite(f'{AQ}/build/t{V["n"]}_{float(s):05.1f}.jpg',quadro(float(s)))
        sys.exit()
    o=f'{AQ}/../{V["n"]}_{V["arq"]}.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','medium','-crf','15','-maxrate','25M','-bufsize','50M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','96k','-movflags','+faststart',o],stdin=subprocess.PIPE)
    for f in range(60*FPS):p.stdin.write(quadro(f/FPS).tobytes())
    p.stdin.close();p.wait();print('pronto',o)
