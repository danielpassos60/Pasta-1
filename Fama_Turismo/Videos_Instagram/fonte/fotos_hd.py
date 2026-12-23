"""Baixa as fotos em alta resolução (lista em fotos_hd.json) e confere se é a mesma foto usada nos posts."""
import json,os,subprocess,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor as P
A=os.path.dirname(os.path.abspath(__file__));os.makedirs(A+'/fotos_hd',exist_ok=True)
def sig(a):a=cv2.resize(a,(40,40),interpolation=cv2.INTER_AREA).astype(float);a-=a.mean((0,1));return a.ravel()/np.linalg.norm(a)
def b(kv):
    k,u=kv;f=f'{A}/fotos_hd/{k}.jpg';o=cv2.imread(f'{A}/../../Instagram/fonte/fotos/{k}.jpg');h,w=o.shape[:2]
    if not os.path.exists(f):subprocess.run(['curl','-sf','-m','60','-o',f,u+str(4200 if w>h else 2600)])
    a=cv2.imread(f) if os.path.exists(f) else None
    return (k,'FALTOU') if a is None else (k,a.shape[1],a.shape[0],round(float(sig(a)@sig(o)),3),round(max(1080/a.shape[1],1920/a.shape[0])*1.16,2))
with P(12) as p:
    for r in p.map(b,json.load(open(A+'/fotos_hd.json')).items()):
        if r[1]=='FALTOU' or r[3]<.97 or r[4]>1.02:print('ver',r)
