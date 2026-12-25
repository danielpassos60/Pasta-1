"""Artes dos uniformes (tudo em curvas): polo, camiseta, crachás frente e verso, cordão. Uso: python3 artes.py PASTA_TEXTURAS && node artes_render.js"""
import sys,os,json,math
A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A+'/..')
from uniforme import texto,logo,AVIAO,MAR,COR,AZU,NEV,BRA
import segno
TX=sys.argv[1];os.makedirs(TX,exist_ok=True);OUT=os.path.normpath(A+'/../../Identidade_08/07_Uniforme')
J=PF='PlusJakartaSans'
def tx(t,tam,x,y,c,p='ExtraBold',f=PF,k=-.02,a='inicio'):return texto(t,tam,x,y,c,p,f,k,a)[0]
def lg(n,w,x,y,cx=False):
    g,h=logo(n,w);return f'<g transform="translate({x-(w/2 if cx else 0)} {y})">{g}</g>',h
def rota(P,passo,r,cp,ca,ta,fim=.93):
    """rastro pontilhado sobre uma curva de Bézier, com o avião na ponta"""
    b=lambda t:[(1-t)**3*P[0][i]+3*(1-t)**2*t*P[1][i]+3*(1-t)*t*t*P[2][i]+t**3*P[3][i] for i in(0,1)]
    q=[b(k/3000) for k in range(3001)];o='';ac=passo;tot=sum(math.dist(q[i],q[i+1]) for i in range(3000));per=0
    for i in range(3000):
        d=math.dist(q[i],q[i+1]);ac+=d;per+=d
        if ac>=passo and per<tot-ta*.62:o+=f'<circle cx="{q[i][0]:.3f}" cy="{q[i][1]:.3f}" r="{r}"/>';ac=0
    an=math.degrees(math.atan2(q[-1][1]-q[-60][1],q[-1][0]-q[-60][0]))
    return f'<g fill="{cp}">{o}</g><path d="{AVIAO}" fill="{ca}" transform="translate({q[-1][0]:.2f} {q[-1][1]:.2f}) rotate({an:.1f}) scale({ta/58:.4f})"/>'
def svg(w,h,c,un='mm'):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}{un}" height="{h}{un}" viewBox="0 0 {w} {h}">{c}</svg>'
JOBS=[]
def salva(p,s,w,h,px,pdf=False):
    os.makedirs(os.path.dirname(p),exist_ok=True);open(p+'.svg','w').write(s);JOBS.append(dict(p=p,w=w,h=h,px=px,pdf=pdf))
# ------ artes de impressão / bordado (mm)
def costas_polo(ct,ln):
    g,h=lg(ln,260,0,0);t,w=texto('A experiência começa antes do embarque',1,0,0,ct,'SemiBold',PF,0);k=260/w
    return g+tx('A experiência começa antes do embarque',k,0,h+17+k*.75,ct,'SemiBold',PF,0),h+17+k
def costas_cam(ct,cp):
    L=['A experiência','começa antes','do embarque'];tam=270/max(texto(l,1,0,0,'x',"ExtraBold",PF,-.03)[1] for l in L);g=''
    for i,l in enumerate(L):g+=tx(l,tam,0,tam*(.78+1.12*i),ct,k=-.03)
    y=tam*(.78+2.24)+18;return g+rota([(4,y+44),(90,y+44),(130,y+8),(254,y+10)],8.6,1.9,cp,cp,32),y+48
def insta(x,y,t,c):
    k=t/24;return f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="{c}" stroke-width="2.1"><rect x="2" y="2" width="20" height="20" rx="6"/><circle cx="12" cy="12" r="4.7"/><circle cx="17.6" cy="6.4" r="1.35" fill="{c}" stroke="none"/></g>'
def costas_coord(ct=BRA,cc=COR,ln='horizontal_negativa',W=280):
    """costas do coordenador: logo e lema, função em destaque, rastro do avião e Instagram (mm)"""
    g,h=lg(ln,176,W/2,0,True);le='A experiência começa antes do embarque';k=176/texto(le,1,0,0,'x','SemiBold',PF,0)[1]
    y=h+11+k*.75;g+=tx(le,k,W/2,y,ct,'SemiBold',PF,0,'meio')
    t=W/texto('COORDENADOR',1,0,0,'x','ExtraBold',PF,0)[1];y+=20+t*.71;g+=tx('COORDENADOR',t,0,y,ct,'ExtraBold',PF,0)
    y+=19;g+=rota([(2,y+5),(90,y+5),(150,y-3),(W-13,y+3)],7.4,1.55,cc,cc,24)
    a='@famaturismo_';q=22;la=texto(a,q,0,0,'x','Bold',PF,-.01)[1];x=(W-la-29)/2;y+=36
    return g+insta(x,y-17.6,21,cc)+tx(a,q,x+29,y,ct,'Bold',PF,-.01),y+7
# ------ estampa das peças para o 3D (cm): frente x 0..80, costas x 80..160, y = 4 - z
def par(f,c):return f'<g>{f}</g><g transform="translate(135 0) scale(-1 1)">{c}</g>'
def pecas(tipo):
    q=lambda x,z:(x,4-z)
    coord=tipo=='coordenador';tipo='polo' if coord else tipo
    if tipo=='polo':
        base,tom,pun=MAR,'#1B3757',(COR,BRA)
    else:base,tom,pun='#F6F9FB','#E3ECF3',(COR,COR)
    def lado(s):
        p=[(26.4,-26.5),(21.5,-38),(21.8,-58),(18.5,-75)];p=[(s*x,4-z) for x,z in p]
        return f'<path d="M{p[0][0]} {p[0][1]}C{p[1][0]} {p[1][1]} {p[2][0]} {p[2][1]} {p[3][0]} {p[3][1]}H{s*26.4}V{p[0][1]}Z" fill="{tom if tipo=="polo" else MAR}"/>'
    def mang(s):
        a,b=(42.5,-20.4),(29.6,-34.9);n=(-(b[1]-a[1]),b[0]-a[0]);m=math.hypot(*n);n=(n[0]/m,n[1]/m)
        if n[1]<0:n=(-n[0],-n[1])
        o=''
        if tipo!='polo':o+=f'<path d="M{s*23.4} 6C{s*22.4} 12 {s*23} 22 {s*26} 30.5L{s*31} 38.5H{s*45}V6Z" fill="{MAR}"/>'
        for d,w,c in ((2.9,.55,pun[0]),)+(((3.75,.18,pun[1]),) if tipo=='polo' else ()):
            o+=f'<path d="M{s*(a[0]+n[0]*d)} {4-(a[1]+n[1]*d)}L{s*(b[0]+n[0]*d)} {4-(b[1]+n[1]*d)}" stroke="{c}" stroke-width="{w}"/>'
        return o
    com=lado(1)+lado(-1)+mang(1)+mang(-1)
    if tipo=='polo':
        rt=rota([(-24,72),(-2,70),(-6,44),(17,32)],1.5,.3,tom,tom,8);rc=rota([(-24,74),(6,72),(2,50),(19,40)],1.5,.3,tom,tom,8)
        l,h=lg('horizontal_negativa',8.6,7.6,19.6);cp,hh=costas_polo(BRA,'horizontal_negativa')
        fr=com+rt+l;co=com+rc+f'<g transform="translate(-13 13.5) scale(.1)">{cp}</g>'
        if coord:co=com+f'<g transform="translate(-14 12.6) scale(.1)">{costas_coord()[0]}</g>'
    else:
        l,h=lg('horizontal_positiva',8.6,6.3,18.6);cp,hh=costas_cam(MAR,COR)
        fr=com+rota([(-19,72),(-4,70),(-8,48),(13,38)],1.5,.3,tom,tom,8)+l;co=com+f'<g transform="translate(-13.5 14.5) scale(.1)">{cp}</g>'
    cor=f'<rect width="180" height="80" fill="{base}"/>'+par(f'<g transform="translate(45 0)">{fr}</g>',f'<g transform="translate(0 0)">{co}</g>')
    # relevo: costuras, vista da polo, bainha
    def cost(fr_):
        o=''.join(f'<path d="M{s*23.4} 7C{s*22.4} 12 {s*23} 22 {s*26} 30.5" stroke="#555" stroke-width=".35"/><path d="M{s*22.9} 7C{s*21.9} 12 {s*22.5} 22 {s*25.4} 30.3" stroke="#666" stroke-width=".12" stroke-dasharray=".3 .18"/><path d="M{s*41} 23.7L{s*29.2} 37" stroke="#555" stroke-width=".22"/>' for s in(1,-1))
        o+='<path d="M-30 75.2H30M-30 74.7H30" stroke="#555" stroke-width=".18"/>'
        if fr_ and tipo=='polo':o+='<rect x="-1.75" y="3" width="3.5" height="22.4" rx=".3" fill="#c8c8c8"/><rect x="-1.45" y="3" width="2.9" height="22.1" fill="none" stroke="#777" stroke-width=".13" stroke-dasharray=".3 .16"/><path d="M-1.45 23.3H1.45" stroke="#777" stroke-width=".13"/>'
        return o
    rel='<rect width="180" height="80" fill="#808080"/><g fill="none">'+par(f'<g transform="translate(45 0)">{cost(1)}</g>',cost(0))+'</g>'
    return cor,rel
# ------ crachá 54 x 86 mm + 3 mm de sangria
def silh(cx,y,k):return f'<g transform="translate({cx} {y}) scale({k})"><circle cx="0" cy="0" r="8.6" fill="#8FA9BF"/><path d="M-19 33C-19 17 -11 12.5 0 12.5C11 12.5 19 17 19 33Z" fill="#8FA9BF"/><path d="M-5.2 13.2L0 19.5L5.2 13.2L7.4 14.4L1.4 22.6V33H-1.4V22.6L-7.4 14.4Z" fill="#A9BFD1"/></g>'
def frente(cargo,cor,ct):
    s=3;g=f'<rect width="60" height="92" fill="{MAR}"/>'
    l,h=lg('horizontal_negativa',27,30,s+10.5,True);g+=l;y=s+27
    g+=f'<rect y="{y}" width="60" height="30" fill="{NEV}"/><svg x="0" y="{y}" width="60" height="30" viewBox="0 0 60 30">{silh(30,11.6,.86)}</svg>'
    y+=30;g+=f'<rect y="{y}" width="60" height="7.6" fill="{cor}"/>'+tx(cargo,3.15,s+5,y+4.95,ct,'ExtraBold',PF,.06)
    g+=tx('Nome',6.6,s+5,y+16.1,BRA)+tx('Sobrenome',4.6,s+5,y+21.6,NEV,'Medium',k=-.01)
    g+=rota([(s+5.4,y+27.6),(28,y+27.6),(38,y+27.4),(s+46,y+25)],1.75,.36,COR,COR,5.6);return g
def verso():
    s=3;g=f'<rect width="60" height="92" fill="#fff"/>';l,h=lg('horizontal_positiva',24,30,s+10.5,True);g+=l
    g+=tx('Precisa de ajuda',4,30,s+31.5,MAR,a='meio')+tx('na viagem?',4,30,s+36,MAR,a='meio')
    q=segno.make('https://wa.me/5571981127676',error='m');m=q.matrix;n=len(m);k=22/n
    g+=f'<g transform="translate(19 {s+39.5})"><path fill="{MAR}" d="'+''.join(f'M{c*k:.3f} {r*k:.3f}h{k:.3f}v{k:.3f}h-{k:.3f}z' for r in range(n) for c in range(n) if m[r][c])+'"/></g>'
    g+=tx('(71) 98112-7676',4.1,30,s+67.6,MAR,a='meio')+tx('Achou este crachá? Avise neste WhatsApp.',2,30,s+71.6,'#4A5A6A','Medium','Inter',0,'meio')
    return g+f'<rect y="{s+76}" width="60" height="16" fill="{MAR}"/>'+tx('A experiência começa antes do embarque',2.25,30,s+81.9,BRA,'SemiBold',PF,0,'meio')
# ------ cordão 20 x 900 mm (repetição de 150 mm)
def cordao():
    g=f'<rect width="900" height="20" fill="{MAR}"/><rect y="1.1" width="900" height=".7" fill="{COR}"/><rect y="18.2" width="900" height=".7" fill="{COR}"/>'
    for i in range(6):
        x=i*150+16;l,h=lg('horizontal_negativa',29,x,0);l,h=lg('horizontal_negativa',29,x,10-h/2);g+=l+rota([(x+42,12.6),(x+66,13.6),(x+84,7),(x+112,8.6)],4,.62,COR,COR,11)
    return g
CARG=[('guia','GUIA DE TURISMO',COR,MAR),('coordenador','COORDENADOR',AZU,BRA),('equipe','EQUIPE FAMA',NEV,MAR)]
if __name__=='__main__':
    for t in('polo','camiseta','coordenador'):
        c,r=pecas(t);salva(f'{TX}/{t}_cor',svg(180,80,c,'px'),180,80,40);salva(f'{TX}/{t}_relevo',svg(180,80,r,'px'),180,80,40)
    P=OUT+'/Para_a_grafica/'
    for n,ln,w in(('polo_marinho_peito_86mm','horizontal_negativa',86),('camiseta_branca_peito_86mm','horizontal_positiva',86)):
        g,h=logo(ln,w);salva(P+n,svg(w,round(h,1),g),w,round(h,1),12,True)
    g,h=costas_polo(BRA,'horizontal_negativa');salva(P+'polo_marinho_costas_260mm',svg(260,round(h+2,1),g),260,round(h+2,1),12,True)
    g,h=costas_coord();salva(P+'polo_coordenador_costas_280mm',svg(280,round(h,1),g),280,round(h,1),12,True);print('costas coordenador',h)
    g,h=costas_cam(MAR,COR);salva(P+'camiseta_branca_costas_270mm',svg(270,round(h,1),g),270,round(h,1),12,True)
    for k,t,c,ct in CARG:salva(P+f'cracha_{k}_frente_54x86mm',svg(60,92,frente(t,c,ct)),60,92,20,True)
    salva(P+'cracha_verso_54x86mm',svg(60,92,verso()),60,92,20,True);salva(P+'cordao_20x900mm',svg(900,20,cordao()),900,20,8,True)
    json.dump(JOBS,open(TX+'/jobs.json','w'));print(len(JOBS))
