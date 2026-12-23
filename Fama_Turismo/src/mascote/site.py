"""Leva as poses em alta (build/alta) para o site em WebP e para a pasta Mascote em PNG. Uso: python3 site.py"""
import os,json,glob
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__));R=os.path.normpath(A+'/../..');S=R+'/site/public/malinha';M=R+'/Mascote/Poses';os.makedirs(S,exist_ok=True);os.makedirs(M,exist_ok=True);J={}
for f in sorted(glob.glob(A+'/build/alta/*.png')):
    n=os.path.basename(f)[:-4]
    if n.endswith('_fecha'):continue
    i=Image.open(f).convert('RGBA');g=A+f'/build/alta/{n}_fecha.png';ops=[(n,i)]+([(n+'_fecha',Image.open(g).convert('RGBA'))] if os.path.exists(g) else [])
    b=i.point(lambda v:v).getchannel('A').point(lambda a:255 if a>8 else 0).getbbox();b=(max(b[0]-6,0),max(b[1]-6,0),min(b[2]+6,i.width),min(b[3]+6,i.height))
    for k,q in ops:
        q=q.crop(b);q.save(f'{M}/{k}.png',optimize=True)
        for w in(320,640):r=q.resize((w,round(w*q.height/q.width)),Image.LANCZOS);r.save(f'{S}/{k}-{w}.webp',quality=84,method=6)
    J[n]=dict(w=640,h=round(640*(b[3]-b[1])/(b[2]-b[0])),w2=320,pisca=len(ops)>1)
json.dump(J,open(R+'/site/lib/malinha.json','w'),indent=1);print(len(J),'poses',sum(os.path.getsize(x) for x in glob.glob(S+'/*'))//1024,'KB no site')
