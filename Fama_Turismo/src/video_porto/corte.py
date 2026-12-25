"""Montagem do vídeo de Porto Seguro: lista de cortes no compasso (105 bpm, o da música escolhida).
python3 corte.py PARTE TOTAL  -> build/c/NNN.mp4 (cada corte já em 1080x1920)"""
import subprocess, sys, os, json
import numpy as np, cv2
BPM = 105
B = 30*60/BPM  # quadros por tempo (17,14): o arredondamento é feito na soma, para nunca sair do ritmo
# clipe, início (s), tempos, foco horizontal 0..1 (início, fim), velocidade, zoom (início, fim), bloco
C = [
 # capa: já parada e completa no primeiro quadro
 ("r07",31.5,4,.40,.46,1.0,1.0,1.05,"capa"),
 # abertura: um corte por tempo
 ("i03",7.9,1,.5,.5,1,1.0,1.08,"abre"),("r01",3.0,1,.30,.34,1.5,1.0,1.05,"abre"),("i16",1.5,1,.5,.5,1.3,1.0,1.06,"abre"),("i13",8.8,1,.48,.48,1.2,1.0,1.08,"abre"),
 ("i05",1.5,1,.5,.5,1,1.0,1.06,"abre"),("r08",9.2,1,.52,.55,1.6,1.0,1.05,"abre"),("i11",.2,1,.5,.5,1.2,1.05,1.12,"abre"),("i15",7.2,1,.5,.5,1,1.0,1.05,"abre"),
 # Arraial d'Ajuda (imagens reais do lugar)
 ("r02",24.0,4,.40,.50,1.8,1.0,1.06,"arraial"),("r03",9.0,2,.52,.60,1.7,1.0,1.04,"arraial"),("r15",3.0,2,.42,.44,1,1.08,1.0,"arraial"),("r19",8.0,2,.46,.50,1.6,1.0,1.05,"arraial"),
 ("r12",18.0,2,.55,.60,1.5,1.0,1.05,"arraial"),("r10",5.0,2,.30,.55,2.2,1.0,1.03,"arraial"),("r13",17.0,2,.5,.5,1.6,1.0,1.05,"arraial"),
 # parque aquático (imagens ilustrativas)
 ("i06",6.0,4,.45,.50,1.7,1.0,1.05,"parque"),("i03",.4,2,.5,.5,1.1,1.0,1.05,"parque"),("i03",5.4,2,.5,.5,1.1,1.0,1.05,"parque"),
 ("i03",10.2,2,.5,.5,1.1,1.0,1.06,"parque"),("i11",.3,2,.5,.5,1,1.0,1.04,"parque"),("i05",.5,2,.5,.5,1,1.0,1.04,"parque"),("i08",5.0,2,.62,.72,1.6,1.2,1.1,"parque"),
 ("i04",7.0,2,.5,.5,1.4,1.0,1.05,"parque"),("i14",4.6,2,.5,.5,1.2,1.0,1.05,"parque"),("i13",8.7,2,.48,.48,1.2,1.0,1.08,"parque"),("i02",3.0,2,.55,.42,1.2,1.0,1.04,"parque"),
 ("i15",7.0,4,.5,.5,1.4,1.0,1.03,"parque"),
 # mar
 ("i16",1.0,4,.5,.5,1.3,1.0,1.06,"mar"),("r14",.6,2,.64,.62,1.6,1.25,1.15,"mar"),("i17",9.0,2,.42,.50,1.2,1.2,1.3,"mar"),("i21",32.0,2,.5,.5,1.2,1.0,1.05,"mar"),
 ("i21",40.0,2,.5,.5,1.2,1.0,1.05,"mar"),("r17",.8,2,.56,.56,1.6,1.25,1.15,"mar"),("r01",.5,2,.28,.34,1.6,1.0,1.05,"mar"),
 # Passarela do Álcool: fotos reais de Porto Seguro com movimento de câmera, depois vídeos ilustrativos
 ("p1",0,3,.82,.58,1,1.45,1.5,"noite"),("p2",0,3,.38,.66,1,1.35,1.42,"noite"),("p3",0,2,.30,.46,1,1.6,1.68,"noite"),("p2",0,2,.70,.82,1,1.45,1.55,"noite"),
 ("i22",3.0,2,.40,.46,1,1.0,1.05,"noite2"),("i23",13.0,2,.46,.46,1.2,1.0,1.05,"noite2"),("i24",2.6,2,.5,.5,1.3,1.0,1.05,"noite2"),("i20",.2,2,.5,.5,1,1.0,1.06,"noite2"),("i19",7.6,2,.46,.46,1,1.0,1.05,"noite2"),
 # recordação rápida
 ("i04",7.6,1,.5,.5,1.2,1.0,1.06,"fim"),("r16",1.0,1,.62,.62,1.6,1.25,1.2,"fim"),("i05",3.2,1,.5,.5,1,1.0,1.05,"fim"),("r08",12.0,1,.55,.55,1.6,1.0,1.05,"fim"),
 ("i11",5.0,1,.5,.5,1.2,1.0,1.05,"fim"),("i23",6.0,1,.46,.46,1.2,1.0,1.05,"fim"),("i21",25.0,1,.5,.5,1.2,1.0,1.05,"fim"),("i15",10.8,1,.5,.5,1,1.0,1.04,"fim"),
 ("r10",.2,4,.16,.24,1.5,1.0,1.05,"frase"),
 # fundo da empresa e das fontes
 ("r07",30,24,.45,.62,1.0,1.0,1.05,"compra"),("r08",.3,8,.62,.62,.85,1.0,1.06,"marca"),("r12",20,11,.55,.60,.8,1.0,1.05,"fontes"),
]
W, H = 1080, 1920
A = {l.split()[0]: l.split()[1].split("/")[-1] for l in open("clipes.txt") if l[0]=="p"}
def fonte(n):
    if n[0]=="p": return f"build/foto/{A[n]}.jpg"
    return next(p for p in (f"build/k/{n}.mp4", f"build/v/{n}.mp4") if os.path.exists(p))
def info(p):
    j = json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height,avg_frame_rate,duration","-of","json",p]))["streams"][0]
    n,d = map(int, j["avg_frame_rate"].split("/")); return j["width"], j["height"], n/d, float(j["duration"])
def cor(x, bloco):  # um só tratamento: contraste leve e cor mais viva
    f = x.astype(np.float32)/255; f = np.clip((f-.5)*1.07+.505, 0, 1)
    s = 1.0 if bloco in ("noite","noite2") else 1.16
    g = f.mean(2, keepdims=True); return (np.clip(g+(f-g)*s, 0, 1)*255).astype(np.uint8)
def corte(k):
    n,ini,tp,x0,x1,vel,z0,z1,bl = C[k]; a,q,_,_ = tempos()[k]; N = q-a; p = fonte(n); foto = n[0]=="p"
    if foto: ult = cv2.imread(p); w = ult.shape[1]; h = ult.shape[0]
    else: ult = None; w,h,qps,dur = info(p)
    alto = h if foto else min(h, 2160 if w > h else 2560); lw = w if foto else round(w*alto/h/2)*2
    if not foto:  # passo inteiro: cada quadro do vídeo pula sempre o mesmo número de quadros do original (sem engasgo)
        passo = max(1, int(vel*qps/30+.5)); ini = max(0, min(ini, dur-(N+3)*passo/qps))
    ff = None if foto else subprocess.Popen(["ffmpeg","-v","error","-ss",str(ini),"-i",p,"-vf",f"select=not(mod(n\\,{passo})),scale={lw}:{alto}:flags=lanczos","-frames:v",str(N),"-fps_mode","passthrough","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    out = subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-c:v","libx264","-preset","fast","-crf","13","-pix_fmt","yuv420p","-vf","scale=out_color_matrix=bt709:out_range=tv","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-threads","2",f"build/c/{k:03d}.tmp.mp4"],stdin=subprocess.PIPE)
    falta = 0
    novo = k == 0 or C[k-1][8] != bl
    for i in range(N):
        b = b"" if foto else ff.stdout.read(lw*alto*3)
        if foto: pass
        elif len(b) == lw*alto*3: ult = np.frombuffer(b, np.uint8).reshape(alto, lw, 3)
        else: falta += 1
        t = i/max(1, N-1); e = t*t*(3-2*t) if tp >= 4 or foto else t
        soco = (.05 if novo else .03)*np.exp(-i/7) if bl not in ("capa","marca","compra","fontes","frase") else 0
        z = z0+(z1-z0)*t+soco; ch = alto/z; cw = ch*W/H
        if cw > lw: cw = lw; ch = cw*H/W
        cx = np.clip(lw*(x0+(x1-x0)*e), cw/2, lw-cw/2); cy = min(alto*.72, alto-ch/2) if foto else alto/2; s = W/cw
        M = np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]])
        f = cv2.warpAffine(ult, M, (W,H), flags=cv2.INTER_AREA if s < .7 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        out.stdin.write(cor(f, bl).tobytes())
    out.stdin.close(); out.wait(); ff and ff.kill(); os.replace(f"build/c/{k:03d}.tmp.mp4", f"build/c/{k:03d}.mp4")
    if falta: print("corte", k, n, "faltaram", falta, "quadros")
def tempos():
    t = 0; r = []
    for c in C: r.append((round(t*B), round((t+c[2])*B), c[8], c[0])); t += c[2]
    return r
if __name__ == "__main__":
    os.makedirs("build/c", exist_ok=True)
    if sys.argv[1] == "tempos":
        T = tempos(); bl = {}
        for a,z,b,n in T: bl.setdefault(b,[a,z])[1] = z
        json.dump({"blocos":bl,"cortes":T,"total":T[-1][1]}, open("build/tempos.json","w")); print(bl, T[-1][1], T[-1][1]/30)
    else:
        i, n = int(sys.argv[1]), int(sys.argv[2])
        for k in range(i, len(C), n):
            if not os.path.exists(f"build/c/{k:03d}.mp4"): corte(k)
