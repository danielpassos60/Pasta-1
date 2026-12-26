"""Modelos dos posts da Fama Turismo (identidade 08 Em voo). Cada função devolve o HTML de uma arte.
Medidas: feed 1080x1350, story 1080x1920. A grade do perfil corta as laterais do 4:5, por isso nada importante passa de 60 px da borda."""
import os,re
A=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(os.path.dirname(A));ID=R+'/Identidade_08'
F='file://';M='#142A43';C='#E77B59';AZ='#2864A5';N='#DCE8F0';G='#66717D'
LOGO=f'{F}{ID}/01_Logos/SVG/fama_horizontal_negativa.svg';LOGOP=f'{F}{ID}/01_Logos/SVG/fama_horizontal_positiva.svg';SIMB=f'{F}{ID}/01_Logos/SVG/fama_simbolo_negativa.svg'
AV='M29 0C29 -2.8 26.5 -3.6 23 -3.6H8L-7 -23H-13.5L-4 -3.6H-18L-23.5 -11H-28.5L-25.5 0L-28.5 11H-23.5L-18 3.6H-4L-13.5 23H-7L8 3.6H23C26.5 3.6 29 2.8 29 0Z'
CSS='@font-face{font-family:J;font-weight:%d;src:url(%s)}'
FONT=''.join(f'@font-face{{font-family:{f};font-weight:{w};src:url("{F}{ID}/08_Fontes/{a}.ttf")}}' for f,w,a in [('J',600,'PlusJakartaSansSemiBold'),('J',700,'PlusJakartaSansBold'),('J',800,'PlusJakartaSansExtraBold'),('I',400,'Inter'),('I',500,'InterMedium'),('I',600,'InterSemiBold')])
BASE=FONT+f'''*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:var(--h);position:relative;overflow:hidden;background:{M};font-family:I;color:#fff;-webkit-font-smoothing:antialiased}}
.f{{position:absolute;background-size:cover;filter:saturate(1.2) contrast(1.04) brightness(1.04)}}.a{{position:absolute}}h1,h2,b,.j{{font-family:J;font-weight:800;letter-spacing:-.025em;line-height:1.04}}
.logo{{position:absolute;height:92px}}.cred{{position:absolute;font-size:17px;color:#fffc;text-shadow:0 1px 4px #000a}}
.selo{{position:absolute;background:{C};color:{M};font:800 30px J;padding:14px 30px;border-radius:99px;white-space:nowrap}}
.card{{position:absolute;left:60px;width:960px;background:#fff;color:{M};border-radius:34px;overflow:hidden;box-shadow:0 18px 60px #0006}}
.data{{background:{M};color:#fff;font:700 38px J;height:86px;display:flex;align-items:center;justify-content:center;gap:18px}}.data em{{font-style:normal;color:#F79A7B}}
.preco{{color:#C9532F;font-family:J;font-weight:800;display:flex;align-items:flex-start;line-height:.82;letter-spacing:-.045em}}
.ics{{display:flex;justify-content:space-between;text-align:center;font:500 22px I;color:{M}}}.ics div{{white-space:nowrap}}.ics img{{height:54px;display:block;margin:0 auto 9px}}'''
def ic(n,b='marinho'):return f'{F}{ID}/04_Grafismos/Icones_inclusos/SVG/{n}_{b}.svg'
NOM=dict(onibus='Ônibus',hospedagem='Hospedagem',cafe='Café da manhã',guia='Guia local',coordenador='Coordenador',pulseira='Pulseira',ar_condicionado='Ar-condicionado',translado='Transfer')
CRED={}
def foto(f,x=0,y=0,w=1080,h=1350,pos='50% 50%',zoom=1):
    z=f'transform:scale({zoom});transform-origin:{pos};' if zoom!=1 else ''
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden"><div class="f" style="inset:0;background-image:url(\'{F}{A}/fotos/{f}.jpg\');background-position:{pos};{z}"></div></div>'
def cred(fs,b=16,al='right:24px'):
    t=[CRED[f] for f in fs if f in CRED];t=list(dict.fromkeys(t))
    return f'<div class="cred" style="bottom:{b}px;{al}">Foto: {" · ".join(t)}</div>' if t else ''
def trilha(i,n,y=1258,h=42,ini=60):
    """Rastro pontilhado que continua de um slide para o outro; o avião pousa no último."""
    import math
    W=1080*n;ex=W-330;f=lambda x:y+h/2*math.sin(x/390)
    p=' '.join(f'{"M" if x==ini else "L"}{x-1080*i:.0f} {f(x):.1f}' for x in range(ini,ex,15) if -60<=x-1080*i<=1140)
    p=re.sub(r'^L','M',p);s=f'<path d="{p}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-dasharray="0 24" opacity=".95"/>'
    a=math.degrees(math.atan((f(ex)-f(ex-20))/20))
    if i==n-1:s+=f'<g transform="translate({ex-1080*i+30} {f(ex):.0f}) rotate({a:.0f}) scale(1.9)"><path d="{AV}" fill="{C}"/></g>'
    return f'<svg class="a" style="left:0;top:0" width="1080" height="1920">{s}</svg>'
CAL='<svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="#F79A7B" stroke-width="2" stroke-linecap="round"><path d="M4 6h16v14H4zM4 10.500h16M8 3v4M16 3v4"/></svg>'
PIN=f'<svg width="54" height="54" viewBox="0 0 24 24"><path d="M12 2a7.500 7.500 0 0 0-7.500 7.500C4.500 15 12 22 12 22s7.500-7 7.500-12.500A7.500 7.500 0 0 0 12 2z" fill="{C}"/><circle cx="12" cy="9.500" r="2.800" fill="#fff"/></svg>'
WA='<svg width="{0}" height="{0}" viewBox="0 0 24 24" fill="none" stroke="{1}" stroke-width="1.900" stroke-linejoin="round" stroke-linecap="round"><path d="M3.500 20.500l1.300-4.300A8.700 8.700 0 1 1 8 19.300z"/><path d="M9 8.200c-.8 2.600 3.200 7 6.300 6.500l.7-1.600-2-1.100-.9.900c-1.100-.4-2-1.400-2.400-2.500l.9-.9-1-1.800z" fill="{1}" stroke="none"/></svg>'
def doc(b,h=1350,w=1080):return f'<!doctype html><meta charset="utf-8"><style>:root{{--h:{h}px}}{BASE}</style><body>{b}'
def sombra(y,h,o='c',cima=False):
    return f'<div class="a" style="left:0;top:{y}px;width:1080px;height:{h}px;background:linear-gradient({"0" if cima else "180"}deg,transparent,#0B1B2D{o}0)"></div>'
def cartao(v,y):
    precos=v['precos']
    if len(precos)==1:
        r,n,o=precos[0];nome=max(len(l) for l in v['nome']);fs=64 if nome<=15 else 54
        corpo=f'<div style="display:flex;justify-content:space-between;align-items:center;gap:20px"><div><div style="font:600 25px I;color:{AZ};margin-bottom:10px">{v["tipo"]}</div><h2 style="font-size:{fs}px;white-space:nowrap">{"<br>".join(v["nome"])}</h2></div><div style="text-align:right"><div class="preco" style="font-size:146px;justify-content:flex-end"><span style="font-size:46px;margin:6px 10px 0 0;letter-spacing:0">R$</span>{n}<span style="font-size:46px;margin:6px 0 0 6px;letter-spacing:0">,00</span></div><div style="font:600 27px I;margin-top:16px">{r}</div></div></div>'
    else:
        ps=''.join(f'<div style="flex:1;text-align:center;{"border-left:3px dotted "+C if i else ""}"><div style="font:700 32px J;margin-bottom:14px">{r}</div><div class="preco" style="font-size:124px;justify-content:center"><span style="font-size:42px;margin:4px 9px 0 0;letter-spacing:0">R$</span>{n}<span style="font-size:42px;margin:4px 0 0 6px;letter-spacing:0">,00</span></div><div style="font:500 26px I;color:{G};margin-top:14px">{o}</div></div>' for i,(r,n,o) in enumerate(precos))
        corpo=f'<div style="text-align:center"><div style="font:600 25px I;color:{AZ};margin-bottom:8px">{v["tipo"]}</div><h2 style="font-size:52px">{"<br>".join(v["nome"])}</h2></div><div style="display:flex;margin-top:28px">{ps}</div>'
    ics=''.join(f'<div style="flex:1"><img src="{ic(i)}">{NOM[i]}</div>' for i in v['ics'])
    return f'<div class="card" style="top:{y}px;transform:translateY(-50%)"><div class="data">{CAL}<span>{v["data"]}</span></div><div style="padding:34px 42px 30px">{corpo}<div class="ics" style="margin-top:28px;padding-top:26px;border-top:2px solid {N}">{ics}</div></div></div>'
def valor(v,cima,baixo,selo=None,h=1350,pc='50% 50%',pb='50% 50%',carr=None):
    st=h>1400;y=h//2-(0 if st else 10);b=foto(cima,h=y,pos=pc)+foto(baixo,y=y,h=h-y,pos=pb)
    b+=sombra(0,330,'a',True)+(sombra(h-760,760,'f') if st else sombra(h-330,330,'c'))
    s=f'<div class="selo" style="left:50%;transform:translateX(-50%);top:{250 if st else 62}px">{selo}</div>' if selo else ''
    b+=s+cartao(v,y)
    if st:b+=f'<img class="logo" src="{LOGO}" style="left:50%;transform:translateX(-50%);bottom:430px;height:120px"><div class="a" style="left:60px;right:60px;bottom:270px;height:116px;background:{C};border-radius:26px;color:{M};font:800 40px J;display:flex;align-items:center;justify-content:center;gap:20px">{WA.format(56,M)}Reserve: (71) 98112-7676</div>'
    else:b+=f'<img class="logo" src="{LOGO}" style="left:50%;transform:translateX(-50%);bottom:{62 if not carr else 64}px;height:112px">'+(trilha(0,carr,ini=700) if carr else '')
    return doc(b+cred([cima,baixo],16 if not st else 225,'right:24px' if not st else 'left:0;width:1080px;text-align:center'),h)
def lugar(f,titulo,txt,i,n,pos='50% 50%',zoom=1):
    return doc(foto(f,pos=pos,zoom=zoom)+sombra(0,260,'8',True)+sombra(760,590,'f')+f'<img class="logo" src="{LOGO}" style="left:60px;top:56px">'
     +f'<div class="a" style="left:60px;right:60px;bottom:176px"><div style="display:flex;align-items:flex-end;gap:16px"><span style="flex:none;height:62px">{PIN}</span><h1 style="font-size:{76 if len(titulo)<21 else 62}px">{titulo}</h1></div><p style="font:500 35px/1.4 I;margin-top:18px;max-width:900px">{txt}</p></div>'+trilha(i,n)+cred([f]))
def frase(f,l1,l2='',pos='50% 50%',y=120,al='left',tr=None):
    return doc(foto(f,pos=pos)+sombra(0,720,'a',True)+sombra(1000,350,'c')+f'<div class="a" style="left:60px;right:60px;top:{y}px;text-align:{al}"><h1 style="font-size:104px;text-shadow:0 4px 30px #0006">{l1}</h1><p style="font:600 40px/1.35 I;margin-top:26px;text-shadow:0 2px 16px #0008">{l2}</p></div><img class="logo" src="{LOGO}" style="left:60px;bottom:{160 if tr else 64}px;height:104px">'+(trilha(*tr) if tr else '')+cred([f]))
def roteiro(f,titulo,dias,i,n,pos='50% 50%'):
    l=''.join(f'<div style="display:flex;gap:30px;padding:{22 if len(dias)>3 else 28}px 0;{"border-top:2px solid #ffffff2e" if k else ""}"><div class="j" style="width:{230 if any(len(d[0])>6 for d in dias) else 150}px;flex:none;color:#F79A7B;font-size:38px;font-weight:800;padding-top:2px">{d}</div><div><div class="j" style="font-size:38px;font-weight:700">{t}</div><p style="font:400 30px/1.4 I;margin-top:8px;color:#E4ECF3">{x}</p></div></div>' for k,(d,t,x) in enumerate(dias))
    return doc(foto(f,h=470,pos=pos)+sombra(0,240,'a',True)+f'<div class="a" style="left:0;top:270px;width:1080px;height:201px;background:linear-gradient(transparent,{M})"></div><img class="logo" src="{LOGO}" style="left:60px;top:56px"><div class="a" style="left:60px;right:60px;top:424px"><h1 style="font-size:70px;margin-bottom:18px">{titulo}</h1>{l}</div>'+trilha(i,n)+cred([f]))
def inclui(f,sim,nao,i,n,pos='50% 50%'):
    li=''.join(f'<li style="display:flex;gap:20px;align-items:center;padding:{13 if len(sim)>7 else 16}px 0"><img src="{ic(k)}" style="height:50px;width:50px">{t}</li>' for k,t in sim)
    return doc(foto(f,pos=pos)+sombra(0,300,'a',True)+sombra(900,450,'e')+f'<img class="logo" src="{LOGO}" style="left:60px;top:56px"><div class="card" style="top:206px;padding:44px 50px 38px"><h1 style="font-size:66px">O que está incluso</h1><ul style="list-style:none;padding:0;margin-top:18px;font:500 34px I">{li}</ul><p style="font:500 26px/1.45 I;color:{G};border-top:2px solid {N};padding-top:22px;margin-top:14px"><strong style="color:{M}">À parte:</strong> {nao}</p></div>'+trilha(i,n)+cred([f]))
def final(f,titulo,linhas,i,n,pos='50% 50%',botao='(71) 98112-7676',sub='Chame o SAC no WhatsApp'):
    return doc(foto(f,pos=pos)+f'<div class="a" style="inset:0;background:linear-gradient(#0B1B2D55,#0B1B2D00 24%,#0B1B2D55 48%,#0B1B2Df0 92%)"></div><img class="logo" src="{LOGO}" style="left:60px;top:56px"><div class="a" style="left:60px;right:60px;bottom:190px"><h1 style="font-size:94px">{titulo}</h1><p style="font:500 38px/1.45 I;margin:26px 0 38px">{linhas}</p><div style="background:{C};color:{M};border-radius:28px;padding:30px 40px;display:flex;align-items:center;gap:28px">{WA.format(84,M)}<div><div style="font:600 30px I">{sub}</div><div class="j" style="font-size:58px;letter-spacing:-.01em;margin-top:4px">{botao}</div></div></div></div>'+trilha(i,n)+cred([f]))
def agenda(itens,titulo='Agenda 2027',pe='Saídas de Salvador'):
    H=(1350-230-150)//len(itens);b=''
    for k,(f,pos,d,n,p,s) in enumerate(itens):
        y=230+k*H
        b+=foto(f,y=y,h=H,pos=pos)+f'<div class="a" style="left:0;top:{y}px;width:1080px;height:{H-8}px;background:linear-gradient(90deg,#0B1B2De8,#0B1B2D88 52%,#0B1B2D30)"></div><div class="a" style="left:0;top:{y+H-8}px;width:1080px;height:8px;background:{M}"></div><div class="a" style="left:60px;top:{y}px;height:{H-8}px;display:flex;flex-direction:column;justify-content:center"><div class="j" style="background:{C};color:{M};font-size:32px;padding:11px 22px;border-radius:99px;align-self:flex-start;letter-spacing:0">{d}</div><h2 style="font-size:58px;margin-top:20px">{n}</h2></div><div class="card" style="left:auto;right:60px;width:auto;top:{y+(H-8)//2}px;transform:translateY(-50%);padding:24px 30px;border-radius:26px;text-align:center"><div class="preco" style="font-size:84px"><span style="font-size:30px;margin:4px 7px 0 0;letter-spacing:0">R$</span>{p}</div><div style="font:600 23px I;margin-top:14px">{s}</div></div>'
    return doc(b+f'<div class="a" style="left:60px;right:60px;top:0;height:230px;display:flex;align-items:center;justify-content:space-between"><h1 style="font-size:92px">{titulo}</h1><img src="{LOGO}" style="height:112px"></div><div class="a" style="left:60px;right:60px;bottom:0;height:150px;display:flex;align-items:center;justify-content:space-between;font:600 34px I"><span>{pe}</span><span style="display:flex;gap:14px;align-items:center">{WA.format(48,C)}(71) 98112-7676</span></div>')
def fixado(itens):
    """Post para fixar no topo do perfil: três bilhetes de embarque com os valores; na areia, a Malinha aponta para o site."""
    corte='-webkit-mask:radial-gradient(circle 17px at 662px 0,#0000 97%,#000) top/100% 51% no-repeat,radial-gradient(circle 17px at 662px 100%,#0000 97%,#000) bottom/100% 51% no-repeat'
    b=''
    for k,(f,pos,tipo,d,n,m,p,s) in enumerate(itens):
        b+=f'<div class="a" style="left:60px;top:{388+k*208}px;width:960px;height:192px;filter:drop-shadow(0 12px 22px #0A28404d)"><div style="position:relative;width:960px;height:192px;background:#fff;border-radius:28px;overflow:hidden;color:{M};{corte}"><div class="a" style="left:0;top:0;width:214px;height:192px;background:url(\'{F}{A}/fotos/{f}.jpg\') {pos}/cover"></div><div class="a" style="left:244px;top:0;width:410px;height:192px;display:flex;flex-direction:column;justify-content:center"><div style="font:700 26px J;color:{AZ};letter-spacing:-.01em">{d}</div><div style="font:800 45px/1.08 J;letter-spacing:-.035em;margin-top:8px;white-space:nowrap">{n}</div><div style="font:500 25px/1.25 I;color:{G};margin-top:7px;white-space:nowrap">{m}</div></div><div class="a" style="left:661px;top:27px;height:138px;border-left:3px dotted #c3ced8"></div><div class="a" style="left:664px;top:0;width:296px;height:192px;display:flex;flex-direction:column;align-items:center;justify-content:center"><div class="preco" style="font-size:98px"><span style="font-size:32px;margin:4px 8px 0 0;letter-spacing:0">R$</span>{p}</div><div style="font:600 25px I;color:{M};margin-top:17px">{s}</div></div></div></div>'
    sombra_=f'<div class="a" style="left:128px;top:1262px;width:330px;height:46px;border-radius:50%;background:#4a2f1c;opacity:.5;filter:blur(15px);transform:rotate(-2deg)"></div><div class="a" style="left:150px;top:1268px;width:200px;height:24px;border-radius:50%;background:#2d1b10;opacity:.6;filter:blur(7px)"></div>'
    return doc(f'<div class="a" style="inset:0;filter:saturate(1.1) contrast(1.03)">{foto("coqueiro-alta")}</div><div class="a" style="inset:0;background:linear-gradient(180deg,#0B2F4Fe0,#0B2F4F9c 22%,#0B2F4F1a 46%,#0B2F4F00 60%)"></div><div class="a" style="left:300px;top:960px;width:900px;height:420px;background:radial-gradient(closest-side,#FFF3DE80,#FFF3DE4d 55%,#FFF3DE00)"></div><h1 class="a" style="left:55px;top:54px;font-size:114px;line-height:.98;letter-spacing:-.045em;text-shadow:0 4px 30px #0a213680">Escolha<br>a sua viagem</h1><img src="{LOGO}" class="a" style="right:60px;top:66px;height:102px"><div class="a" style="left:62px;top:307px;font:600 32px I;text-shadow:0 2px 14px #0a2136b0">Saídas de Salvador em 2027</div>{b}{sombra_}<img src="{F}{R}/Mascote/Poses/verao.png" class="a" style="left:40px;top:878px;width:392px;z-index:3"><div class="a" style="left:462px;right:60px;top:1060px;color:{M}"><div style="font:800 44px J;letter-spacing:-.03em">Reserve no link da bio</div><div style="display:flex;align-items:center;justify-content:center;background:{C};border-radius:22px;height:82px;margin-top:18px;font:800 36px J;letter-spacing:-.02em;box-shadow:0 10px 24px #5a2c1638">famaturismooficial.com.br</div><div style="display:flex;gap:12px;align-items:center;font:700 32px J;margin-top:20px">{WA.format(42,M)}(71) 98112-7676</div></div>')
def breve(f,titulo,uf,i,n,pos='50% 50%',capa=None):
    if capa:return doc(foto(f,pos=pos)+sombra(0,620,'9',True)+sombra(900,450,'d')+f'<div class="selo" style="left:60px;top:64px">Em breve</div><div class="a" style="left:60px;right:60px;top:160px"><h1 style="font-size:112px">{titulo}</h1><p style="font:600 40px/1.35 I;margin-top:24px">{capa}</p></div><img class="logo" src="{LOGO}" style="left:60px;bottom:170px;height:104px">'+trilha(i,n)+cred([f]))
    return lugar(f,titulo,uf,i,n,pos)
I=dict(onibus='<path d="M22 20h56a8 8 0 0 1 8 8v44H14V28a8 8 0 0 1 8-8zM14 48h72M28 72v9M72 72v9"/><g fill="#E77B59" stroke="none"><circle cx="30" cy="60" r="5"/><circle cx="70" cy="60" r="5"/></g>',
 coqueiro='<path d="M52 86c4-20 3-34-2-48M50 38c-10-12-24-12-32-2M50 38c-14-4-24 4-26 16M50 38c8-12 22-12 30-2M50 38c14-2 22 6 24 18M24 86h54"/><circle cx="74" cy="20" r="8" stroke="#E77B59"/>',
 canion='<path d="M16 58h68l-10 18H28zM50 58V16l24 32H50"/><path d="M12 90c7-6 13-6 19 0s13 6 19 0 13-6 19 0 13 5 19 0" stroke="#E77B59"/>',
 onda='<circle cx="50" cy="34" r="14" stroke="#E77B59"/><path d="M12 62c8-8 14-8 20 0s14 8 20 0 14-8 20 0 11 6 16 2M12 80c8-8 14-8 20 0s14 8 20 0 14-8 20 0 11 6 16 2"/>',
 agenda='<path d="M16 24h68v62H16zM16 42h68M34 14v18M66 14v18"/><path d="M38 64l9 9 17-19" stroke="#E77B59"/>',
 estrela='<path d="M14 18h72v48H46L30 82V66H14z"/><path d="M50 26l5 10 11 1-8 8 2 11-10-5-10 5 2-11-8-8 11-1z" fill="#E77B59" stroke="none"/>',
 duvida='<circle cx="50" cy="50" r="38"/><path d="M38 40c0-16 24-16 24 0 0 9-12 9-12 20" stroke="#E77B59"/><circle cx="50" cy="71" r="3.500" fill="#E77B59" stroke="none"/>',
 zap='<path d="M14 87l6-19a38 38 0 1 1 14 13z"/><path d="M38 32c-4 14 16 36 32 32l3-9-11-5-5 5c-5-2-10-7-12-13l5-4-5-9z" fill="#E77B59" stroke="none"/>',
 reservar='<path d="M12 28h76v14a9 9 0 0 0 0 17v14H12V59a9 9 0 0 0 0-17z"/><path d="M62 34v34" stroke="#E77B59" stroke-dasharray="1 11"/>',
 mapa='<path d="M50 88S20 60 20 38a30 30 0 0 1 60 0c0 22-30 50-30 50z"/><circle cx="50" cy="38" r="10" stroke="#E77B59"/>')
I['aviao']='<g transform="translate(50 50) rotate(-38) scale(1.42)" stroke="none"><path d="'+AV+'" fill="#fff"/></g><path d="M12 88q7-13 17-21" stroke="#E77B59" stroke-dasharray=".1 11"/>'
I['camera']='<path d="M12 32h18l7-11h26l7 11h18v48H12z"/><circle cx="50" cy="55" r="14" stroke="#E77B59"/>'
I['destaque']='<path d="M50 13l11.500 23.500 26 3.800-18.800 18.300 4.500 25.900L50 72.300 26.800 84.500l4.500-25.900L12.500 40.300l26-3.800z" fill="#E77B59" stroke="#fff"/>'
def destaque(f,icone,pos='50% 50%',veu=1):
    """Capa dos destaques: uma cena de verão diferente em cada uma, puxada para o verde-água da foto de perfil, com o ícone branco e o detalhe coral contornado de marinho, como na malinha."""
    svg=lambda x,extra:f'<svg width="600" height="600" viewBox="0 0 100 100" fill="none" stroke-width="7.500" stroke-linecap="round" stroke-linejoin="round" {extra}>{x}</svg>'
    if icone=='simbolo':s=f'<img src="{SIMB}" style="height:640px;filter:drop-shadow(0 14px 30px #0A182880)">'
    else:
        t=I[icone];c=re.sub(r'fill="#fff"','fill="none"',t).replace('stroke="#fff"','stroke="none"') if icone!='destaque' else ''
        c=re.sub(r'fill="#E77B59" stroke="none"',f'fill="{M}" stroke="{M}" stroke-width="7"',c);c=re.sub(r'(?<!-)stroke="#E77B59"',f'stroke="{M}" stroke-width="13.500"',c)
        s='<div style="position:relative;width:600px;height:600px;filter:drop-shadow(0 14px 30px #0A182880)">'+svg(c,'stroke="none" style="position:absolute;inset:0"')+svg(t,'stroke="#fff" style="position:absolute;inset:0"')+'</div>'
    v=lambda n:f'{round(n*veu):02x}'
    return doc(f'<div class="a" style="inset:0;filter:saturate(1.22) contrast(1.05)">{foto(f,h=1920,pos=pos)}</div><div class="a" style="inset:0;background:#0E9C98;mix-blend-mode:soft-light;opacity:.35"></div><div class="a" style="inset:0;background:#3FC4BB;mix-blend-mode:multiply;opacity:.12"></div><div class="a" style="inset:0;background:radial-gradient(circle at 50% 50%,#0B3F4F{v(134)} 0,#0B3F4F{v(104)} 330px,#0B3F4F{v(20)} 620px,#0B3F4F{v(10)} 1000px)"></div><div class="a" style="left:0;top:0;width:1080px;height:1920px;display:grid;place-items:center">{s}</div>',1920)

def perfil(modo):
    if modo=='foto':fundo=foto('arraial-aerea',h=1080,pos='50% 100%')+'<div class="a" style="inset:0;background:#142A4330"></div>';im=SIMB
    else:fundo=f'<div class="a" style="inset:0;background:{"#fff" if modo=="branco" else M}"></div>';im=SIMB if modo=='marinho' else SIMB.replace('negativa','positiva')
    return doc(fundo+f'<img src="{im}" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);height:660px;{"filter:drop-shadow(0 8px 30px #0008)" if modo=="foto" else ""}">',1080)
def previa(bio,dest,grade):
    o=F+os.path.dirname(A)+'/';d=''.join(f'<div style="width:190px;text-align:center;flex:none"><div style="width:172px;height:172px;border-radius:50%;border:3px solid #c9ced4;padding:7px;margin:auto"><div style="width:100%;height:100%;border-radius:50%;background:url({o}05_Capas_de_destaque/{f}.jpg) center/125%"></div></div><div style="font:500 25px I;margin-top:10px">{t}</div></div>' for f,t in dest)
    g=''.join(f'<div style="width:358px;height:477px;background:url({o}{f}.jpg) center/cover"></div>' for f in grade)
    return doc(f'<div class="a" style="inset:0;background:#fff;color:#0c1014"><div style="padding:44px 44px 0"><div style="display:flex;gap:40px;align-items:center"><div style="width:230px;height:230px;border-radius:50%;background:url({o}06_Perfil_e_bio/perfil_paisagem_1_piscinas_naturais.jpg) center/cover;flex:none"></div><div><div style="font:600 40px I">Fama Turismo | Viagens</div><div style="font:400 32px I;color:#66717D;margin-top:12px">Agência de viagens</div></div></div><div style="font:400 33px/1.45 I;margin-top:26px;white-space:pre-line">{bio}</div><div style="font:600 33px I;color:#1F4F8F;margin-top:8px">famaturismooficial.com.br</div></div><div style="display:flex;gap:8px;margin:36px 0 34px 30px;overflow:hidden">{d}</div><div style="display:flex;flex-wrap:wrap;gap:3px">{g}</div></div>',2760)

# ---------- Modelos dos 50 posts do contrato ----------
CHK=f'<svg width="46" height="46" viewBox="0 0 24 24" style="flex:none"><circle cx="12" cy="12" r="11" fill="{C}"/><path d="M7 12.500l3.400 3.400L17 9" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def dica(f,titulo,itens,pos='50% 50%',num=False):
    li=''.join(f'<li style="display:flex;gap:22px;align-items:center;padding:13px 0">'+(f'<span class="j" style="flex:none;width:54px;height:54px;border-radius:50%;background:{C};display:grid;place-items:center;font-size:30px">{k+1}</span>' if num else CHK)+f'<span>{t}</span></li>' for k,t in enumerate(itens))
    return doc(foto(f,h=800,pos=pos)+sombra(0,260,'8',True)+f'<img class="logo" src="{LOGO}" style="left:60px;top:56px"><div class="card" style="bottom:60px;padding:46px 50px 36px"><h1 style="font-size:{68 if len(titulo)<30 else 60}px">{titulo}</h1><ul style="list-style:none;padding:0;margin-top:20px;font:500 35px/1.3 I">{li}</ul></div>'+cred([f],b=20))
def enquete(a,ta,b,tb,pa='50% 50%',pb='50% 50%',perg='Comente'):
    r=lambda n,t,y:f'<div class="a" style="left:60px;top:{y}px;display:flex;align-items:center;gap:22px"><span class="j" style="width:86px;height:86px;border-radius:50%;background:#fff;color:{M};display:grid;place-items:center;font-size:48px">{n}</span><h1 style="font-size:88px;text-shadow:0 4px 26px #0009">{t}</h1></div>'
    return doc(foto(a,h=671,pos=pa)+foto(b,y=679,h=671,pos=pb)+sombra(330,341,'c')+sombra(1000,350,'d')+f'<div class="a" style="left:0;top:671px;width:1080px;height:8px;background:#fff"></div><div class="a j" style="right:60px;top:601px;width:148px;height:148px;border-radius:50%;background:{C};color:{M};display:grid;place-items:center;font-size:56px;border:8px solid #fff">ou</div>'+r(1,ta,520)+r(2,tb,1130)+sombra(0,220,'8',True)+f'<img class="logo" src="{LOGO}" style="left:60px;top:56px"><div class="a" style="left:60px;bottom:54px;font:600 36px I">{perg} 1 ou 2</div>'+cred([a,b]))
def cena(f,l1,l2='',pos='50% 50%',selo=None,fs=104,zoom=1):
    return doc(foto(f,pos=pos,zoom=zoom)+sombra(0,260,'8',True)+sombra(600,750,'f')+f'<img class="logo" src="{LOGO}" style="left:60px;top:56px"><div class="a" style="left:60px;right:60px;bottom:84px">'+(f'<div style="display:inline-block;background:{C};color:{M};font:800 30px J;padding:13px 28px;border-radius:99px;margin-bottom:26px">{selo}</div>' if selo else '')+f'<h1 style="font-size:{fs}px;text-shadow:0 4px 30px #0006">{l1}</h1><p style="font:500 38px/1.42 I;margin-top:24px">{l2}</p></div>'+cred([f],b=24))
def oferta(f,titulo,sub,rot,preco,dep,data,pos='50% 50%',selo=None):
    return doc(foto(f,pos=pos)+sombra(0,640,'a',True)+sombra(760,590,'d')+(f'<div class="selo" style="left:60px;top:64px">{selo}</div>' if selo else '')+f'<div class="a" style="left:60px;right:60px;top:{160 if selo else 80}px"><h1 style="font-size:104px;text-shadow:0 4px 30px #0007">{titulo}</h1><p style="font:600 38px/1.4 I;margin-top:22px;text-shadow:0 2px 14px #0009">{sub}</p></div><div class="card" style="bottom:176px"><div class="data">{CAL}<span>{data}</span></div><div style="padding:36px 46px;display:flex;align-items:center;justify-content:space-between;gap:24px"><div style="font:600 36px/1.35 I;max-width:380px">{rot}</div><div><div class="preco" style="font-size:176px;justify-content:flex-end"><span style="font-size:54px;margin:8px 12px 0 0;letter-spacing:0">R$</span>{preco}</div><div style="font:600 28px I;text-align:right;margin-top:16px">{dep}</div></div></div></div><div class="a" style="left:60px;right:60px;bottom:58px;display:flex;justify-content:space-between;align-items:center"><img src="{LOGO}" style="height:88px"><div style="display:flex;gap:14px;align-items:center;font:700 38px J">{WA.format(50,"#fff")}(71) 98112-7676</div></div>'+cred([f],b=18))
