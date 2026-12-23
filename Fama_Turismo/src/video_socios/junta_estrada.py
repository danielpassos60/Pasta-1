"""Emenda os 4 trechos interpolados da estrada em build/estrada/000...jpg, achando a defasagem de cada um"""
from PIL import Image;import numpy as np,glob,shutil,os
L=lambda f:np.asarray(Image.open(f).convert('L').resize((270,480)),float)
O={}
for k in range(4):
    s=max(0,k*10-2);F=sorted(glob.glob(f'build/est/{k}_*.jpg'))
    m=[]
    for q in(3,7):
        r=L(f'../onibus3d/build/estrada/{s+q:03d}.png');d=[abs(L(F[i])-r).mean() for i in range(max(0,q*6-9),min(len(F),q*6+4))];m.append(int(np.argmin(d))+max(0,q*6-9)-q*6)
    print(k,'defasagem',m,'quadros',len(F));of=m[0]
    for i,f in enumerate(F):
        G=s*6+i-of
        if G>=k*60 and (G<(k+1)*60 or k==3) and G>=0:O[G]=f
N=sorted(O);print(N[0],N[-1],len(N),'buracos',[a for a in range(N[0],N[-1]) if a not in O])
for f in glob.glob('build/estrada/*.jpg'):os.remove(f)
for n,g in enumerate(N):shutil.copy(O[g],f'build/estrada/{n:03d}.jpg')
A=[L(f'build/estrada/{n:03d}.jpg') for n in range(len(N))];D=[abs(a-b).mean() for a,b in zip(A,A[1:])];print('diferença entre quadros: média',round(np.mean(D),2),'máx',round(max(D),2),'em',int(np.argmax(D)),'| emendas',[round(D[x],2) for x in(59,119,179) if x<len(D)])
