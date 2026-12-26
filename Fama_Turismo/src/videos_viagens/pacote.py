"""python3 pacote.py N [pasta] : capa dos stories em 2160x3840 (quadro real do vídeo + texto), conferência e ZIP (Video, Capa_stories, Legenda)"""
import cv2,numpy as np,sys,subprocess,os,re,zipfile,json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from corte import fonte,info,dados
from roteiro import V,COR
v=int(sys.argv[1]);saida=sys.argv[2] if len(sys.argv)>2 else 'build/zip';os.makedirs(saida,exist_ok=True);esp=dados(v)
n,ini,_,x0,_,z0=V[v]['blocos'][0][1][0][:6];p=fonte(n);w,h,_,_=info(p)
g=cv2.imdecode(np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(ini+.3),'-i',p,'-frames:v','1','-f','image2pipe','-c:v','png','-']),np.uint8),1)
ch=h/z0;cw=ch*9/16;cx=min(max(w*x0,cw/2),w-cw/2);cy=h/2;s=2160/cw
g=cv2.warpAffine(g,np.float32([[s,0,1080-cx*s],[0,s,1920-cy*s]]),(2160,3840),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE);g=cv2.addWeighted(g,1.4,cv2.GaussianBlur(g,(0,0),2.4),-.4,0).astype(np.float32)/255
sat,con,cal,bri=COR.get(n,(1.16,1.07,0,.005));g=(g-.5)*con+.5+bri;m=g.mean(2,keepdims=True);g=m+(g-m)*sat;g[...,2]+=cal;g[...,0]-=cal;g=np.clip(g,0,1)
subprocess.run(['node','render.js',str(v),'capa'],check=True);t=cv2.imread(f'build/capa_{v}.png',-1).astype(np.float32)/255;a=t[...,3:];g=g*(1-a)+t[...,:3]*a
cv2.imwrite(f'build/capa_{v}.jpg',(g*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
# conferência do vídeo inteiro
f=f'build/video_{v}.mp4';c=cv2.VideoCapture(f);an=None;d=[];l=[]
while 1:
    ok,q=c.read()
    if not ok:break
    q=cv2.cvtColor(cv2.resize(q,(216,384),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32);l.append(q.mean())
    if an is not None:d.append(abs(q-an).mean())
    an=q
d=np.array(d);par=np.where(d<.012)[0];cl=[i for i in range(1,len(l)-1) if min(abs(l[i]-l[i-1]),abs(l[i]-l[i+1]))>18 and (l[i]-l[i-1])*(l[i]-l[i+1])>0]
st=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height','-of','json',f]))['streams']
print('vídeo',v,'| quadros',len(l),f'(esperado {esp})','| parados',len(par),(par[:3]/30).round(1).tolist(),'| pretos',sum(x<6 for x in l),'| clarões',cl,'| faixas',[(x['codec_type'],x.get('width'),x.get('height')) for x in st],'| MB',round(os.path.getsize(f)/1e6,1))
assert len(l)==esp and all(x['codec_type']=='video' for x in st)
leg=re.search(rf'\[{v}\]\n(.*?)(?=\n\[\d\]|\Z)',open('legendas.txt').read(),re.S)[1].strip()+'\n';nome=V[v]['arquivo'];z=f'{saida}/{nome}.zip'
with zipfile.ZipFile(z,'w',zipfile.ZIP_STORED) as k:k.write(f,f'{nome}/Video.mp4');k.write(f'build/capa_{v}.jpg',f'{nome}/Capa_stories.jpg');k.writestr(f'{nome}/Legenda.txt','\ufeff'+leg.replace('\n','\r\n'))
print(z,round(os.path.getsize(z)/1e6,1),'MB')
