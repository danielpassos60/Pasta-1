"""python3 confere.py video.mp4 quadros : nº de quadros, trechos parados, tela preta/clarão, volume"""
import cv2,numpy as np,sys,subprocess,re,os
v,esp=sys.argv[1],int(sys.argv[2]);cv2.setNumThreads(1);c=cv2.VideoCapture(v);a=None;d=[];l=[]
while 1:
    ok,f=c.read()
    if not ok:break
    g=cv2.cvtColor(cv2.resize(f,(216,384),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32);l.append(g.mean())
    if a is not None:d.append(abs(g-a).mean())
    a=g
d=np.array(d);l=np.array(l);par=np.where(d<.012)[0];sol=[i for i in range(1,len(l)-1) if min(abs(l[i]-l[i-1]),abs(l[i]-l[i+1]))>18 and (l[i]-l[i-1])*(l[i]-l[i+1])>0]
m=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr
print(os.path.basename(v),'| quadros',len(l),'(esperado %d)'%esp,'| parados',len(par),(par[:3]/30).round(1).tolist(),(par[-3:]/30).round(1).tolist(),'| pretos',int((l<6).sum()),'| clarões',sol,'| volume',re.findall(r'I:\s+(-[\d.]+)',m)[-1],'pico',re.findall(r'Peak:\s+(-?[\d.]+)',m)[-1],'| MB',round(os.path.getsize(v)/1e6,1))
