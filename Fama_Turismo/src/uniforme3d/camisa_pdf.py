"""Apresentação da polo do coordenador (páginas 1080 x 1350) e ficha da gráfica (A3). Uso: python3 camisa_pdf.py PASTA_DAS_FOTOS(jpg) PASTA_TRABALHO"""
import sys,os,subprocess
A=os.path.dirname(os.path.abspath(__file__));F,W=map(os.path.abspath,sys.argv[1:3]);sys.argv=['x',W+'/tmp_tx'];sys.path.insert(0,A)
from artes import costas_coord,logo,MAR,COR,BRA,AZU,NEV
I=os.path.normpath(A+'/../../Identidade_08');U=I+'/07_Uniforme';CL='#1B3757'
art,ah=costas_coord();pg,ph=logo('horizontal_negativa',86)
# ---- desenho técnico (cm), mesma modelagem do 3D
GO='C%s 7.8 %s 5 %s .4'
def meia(s):return f'L{s*22.5} 5.6C{s*25} 6.7 {s*27} 8.4 {s*29} 10.4L{s*41} 22L{s*31.1} 33.2C{s*28.6} 29.6 {s*26.6} 26.6 {s*25.8} 29.5C{s*25.3} 45 {s*25.2} 60 {s*26.2} 73'
def plano(frente,cot,esc=1):
    f=7.8 if frente else 1.6;k=esc
    corpo=f'M0 {f}C5.3 {f} 8.4 {f*.62} 8.6 .4L22.5 5.6C25 6.7 27 8.4 29 10.4L41 22L31.1 33.2L25.8 26.4C25.3 45 25.2 60 26.2 73H-26.2C-25.2 60 -25.3 45 -25.8 26.4L-31.1 33.2L-41 22L-29 10.4C-27 8.4 -25 6.7 -22.5 5.6L-8.6 .4C-8.4 {f*.62} -5.3 {f} 0 {f}Z'
    g=f'<path d="{corpo}" fill="{MAR}"/>'
    for s in(1,-1):
        g+=f'<path d="M{s*25.8} 30.5C{s*21.5} 42 {s*21.8} 62 {s*18.5} 73H{s*26.2}C{s*25.2} 60 {s*25.3} 45 {s*25.8} 30.5Z" fill="{CL}"/><path d="M{s*22.5} 5.6C{s*21.8} 13 {s*22.6} 21 {s*25.8} 26.4" fill="none" stroke="#3C5876" stroke-width=".18"/>'
        nx,ny=-.748*s,-.663
        for d,w,c in((2.9,.6,COR),(3.8,.25,BRA)):g+=f'<path d="M{s*41+nx*d:.2f} {22+ny*d:.2f}L{s*31.1+nx*d:.2f} {33.2+ny*d:.2f}" stroke="{c}" stroke-width="{w}"/>'
    if frente:
        g+=f'<path d="M-1.6 7.5V22.5H1.6V7.5" fill="none" stroke="#3C5876" stroke-width=".18"/>'+''.join(f'<circle cy="{y}" r=".55" fill="#fff"/>' for y in(10.5,15.5,20.5))
        for s in(1,-1):g+=f'<path d="M{s*.2} 8.6L{s*4.8} 11.4C{s*9} 9.5 {s*11.6} 5 {s*10.6} -.6C{s*9.6} -3 {s*8} -3.2 {s*6.6} -2.6C{s*6.4} 2.4 {s*4} 6.4 {s*.2} 8.6Z" fill="{MAR}" stroke="{BRA}" stroke-width=".22"/><path d="M{s*5} 10.4C{s*8.6} 8.6 {s*10.8} 4.6 {s*9.9} -.4" fill="none" stroke="{COR}" stroke-width=".55"/>'
        g+='<path d="M-6.6 -2.6C-3 -4.4 3 -4.4 6.6 -2.6C3 -1.2 -3 -1.2 -6.6 -2.6Z" fill="#0E2033"/>'+f'<g transform="translate(7.6 15.6) scale(.1)">{pg}</g>'
    else:
        g+=f'<path d="M-10.4 .6C-10 -2.8 -5 -4.3 0 -4.3S10 -2.8 10.4 .6C6.6 2.4 -6.6 2.4 -10.4 .6Z" fill="{MAR}" stroke="{BRA}" stroke-width=".22"/><path d="M-9.7 .1C-6 1.5 6 1.5 9.7 .1" fill="none" stroke="{COR}" stroke-width=".55"/>'+f'<g transform="translate(-14 8.6) scale(.1)">{art}</g>'
    if cot:
        t=lambda x,y,s,a='middle',r=0:f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="J" font-size="{2.5*k}" fill="{MAR}"'+(f' transform="rotate({r} {x} {y})"' if r else '')+f'>{s}</text>'
        L=lambda x1,y1,x2,y2,c=COR,d='':f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width=".28"'+(f' stroke-dasharray="{d}"' if d else '')+'/>'
        def h(x1,x2,y,s,ab=True):return L(x1,y,x2,y)+L(x1,y-1,x1,y+1)+L(x2,y-1,x2,y+1)+t((x1+x2)/2,y+(3.4*k if ab else -1.4),s)
        def v(y1,y2,x,s,la=1):return L(x,y1,x,y2)+L(x-1,y1,x+1,y1)+L(x-1,y2,x+1,y2)+t(x+la*1.6,(y1+y2)/2+.9*k,s,'start' if la>0 else 'end')
        if frente:
            g+=h(7.6,16.2,30,'').replace(COR,'#fff')+f'<text x="11.9" y="{33.6}" text-anchor="middle" font-family="J" font-size="{2.5*k}" fill="#fff">8,6 cm</text>'
            g+=L(16.2,15.6,45,15.6,COR,'.8 .6')+L(8.6,.4,45,.4,COR,'.8 .6')+v(.4,15.6,45,'15 cm')
            g+=L(0,26,0,30,'#fff')+L(0,28,7.6,28,'#fff')+L(7.6,26,7.6,30,'#fff')+f'<text x="3.8" y="{33.6}" text-anchor="middle" font-family="J" font-size="{2.5*k}" fill="#fff">7,6</text>'
        else:
            b=8.6+ah/10-.7;g+=L(14,8.6,45,8.6,COR,'.8 .6')+L(9,1.6,45,1.6,COR,'.8 .6')+v(1.6,8.6,45,'7 cm')+L(14,b,45,b,COR,'.8 .6')+v(8.6,b,45,f'{ah/10-.7:.1f} cm'.replace('.',','))
            g+=f'<g>{L(-14,36,14,36,"#fff")}{L(-14,35,-14,37,"#fff")}{L(14,35,14,37,"#fff")}</g><text y="{36+3.4*k}" text-anchor="middle" font-family="J" font-size="{2.5*k}" fill="#fff">28 cm</text>'
    return g
def fig(fr,css,cot=True,vb='-43 -6 104 82',esc=1):return f'<svg viewBox="{vb}" style="{css}">{plano(fr,cot,esc)}</svg>'
fontes=f'''@font-face{{font-family:J;src:url(file://{I}/08_Fontes/PlusJakartaSansExtraBold.ttf)}}@font-face{{font-family:I;src:url(file://{I}/08_Fontes/Inter.ttf)}}@font-face{{font-family:I;font-weight:600;src:url(file://{I}/08_Fontes/InterSemiBold.ttf)}}*{{box-sizing:border-box;margin:0}}body{{color:{MAR};-webkit-print-color-adjust:exact}}svg text{{letter-spacing:-.02em}}'''
lo=lambda n:f'<img class="lo" src="file://{I}/01_Logos/SVG/fama_{n}.svg">'
# ---- apresentação 1080 x 1350
def foto(n,t,s='',cl=''):return f'<section class="{cl}" style="background-image:url(file://{F}/{n}.jpg)"><div class="tx"><h1>{t}</h1>{f"<p>{s}</p>" if s else ""}</div></section>'
cx=lambda n,h,u:f'<div class="cor" style="background:{h};color:{"#fff" if h in(MAR,AZU,CL) else MAR}"><b>{n}</b><span>{h}</span><i>{u}</i></div>'
P=f'<section class="capa" style="background-image:url(file://{F}/capa.jpg)">{lo("horizontal_mono_marinho")}<div class="tx b"><h1>Polo do Coordenador</h1><p>Uniforme oficial da Fama Turismo</p></div></section>'
P+=foto('dupla','Frente e costas','A mesma polo marinho da equipe, com a função e o Instagram nas costas.')
P+=foto('costas','Costas','Logo, função e Instagram, nesta ordem de leitura.')
P+=foto('funcao','A função se lê de longe','','baixo claro')
P+=foto('insta','O Instagram vai junto','Quem está atrás na fila já encontra a Fama.','baixo claro')
P+=foto('frente','Frente','Logo no peito, do lado do coração. O resto fica limpo.')
P+=foto('peito','Logo no peito','8,6 cm de largura, em bordado ou DTF.','baixo claro')
P+=foto('gola','Gola','Retilínea marinho, com filete coral e branco.')
P+=foto('punho','Punho','O mesmo filete da gola fecha as mangas.','dir')
P+=f'<section class="med"><h1>Medidas das artes</h1>{fig(True,"height:480px",esc=1.15)}{fig(False,"height:480px",esc=1.15)}<p>Desenho na proporção do tamanho G. As distâncias partem da costura da gola.</p></section>'
P+=f'<section class="cores"><h1>Cores</h1><div class="gr">{cx("Marinho",MAR,"Malha, gola e punho")}{cx("Coral",COR,"Filete, avião e ícone")}{cx("Marinho claro",CL,"Recorte lateral")}{cx("Branco","#FFFFFF","Logo, função e botões")}</div></section>'
P+=f'<section class="graf">{lo("horizontal_negativa")}<h1>Para produzir</h1><dl><dt>Malha</dt><dd>Piquet marinho, PV ou 100% algodão</dd><dt>Costas</dt><dd>28 × 20,1 cm, em silk ou DTF</dd><dt>Peito</dt><dd>8,6 cm de largura, em bordado ou DTF</dd><dt>Tamanhos P e baby look</dt><dd>Costas com 24 cm. O peito não muda.</dd><dt>Antes do lote</dt><dd>Peça uma camisa de prova e confira as cores</dd></dl><p>As artes em tamanho real estão no arquivo “Artes para a gráfica”.</p></section>'
H=f'''<meta charset="utf-8"><style>{fontes}@page{{size:1080px 1350px;margin:0}}section{{width:1080px;height:1350px;position:relative;overflow:hidden;break-after:page;background:{NEV} center/cover}}section:last-child{{break-after:auto}}h1{{font:92px/.98 J;letter-spacing:-.035em;text-wrap:balance}}p{{font:34px/1.4 I;margin-top:22px;text-wrap:balance}}.tx{{position:absolute;left:80px;right:80px;top:84px}}.tx p{{max-width:800px}}.b,.baixo .tx{{top:auto;bottom:88px}}.claro .tx{{color:#fff}}.claro:before{{content:"";position:absolute;inset:55% 0 0;background:linear-gradient(transparent,rgba(20,42,67,.82))}}.lo{{position:absolute;left:80px;top:84px;height:120px}}.capa h1{{font-size:128px}}.dir .tx{{top:auto;bottom:88px;left:430px}}
.capa{{background-size:113%;background-position:50% 100%}}.capa .tx.b{{bottom:64px}}.capa h1{{font-size:91px;white-space:nowrap;color:#fff}}.capa .tx p{{color:#fff}}.med{{background:#fff;padding:84px 80px}}.med svg{{display:block;margin:18px auto 0}}.med p{{font-size:28px;margin-top:14px}}.cores{{background:#fff;padding:84px 80px}}.gr{{display:grid;grid-template-columns:1.5fr 1fr;grid-template-rows:600px 390px;gap:24px;margin-top:60px}}.cor{{border-radius:28px;padding:36px;display:flex;flex-direction:column;justify-content:flex-end;font:28px/1.4 I;box-shadow:inset 0 0 0 2px #dbe4ec}}.cor b{{font:44px/1.1 J;letter-spacing:-.03em;margin-bottom:8px}}.cor i{{font-style:normal}}
.graf{{background:{MAR};color:#fff;padding:290px 80px 0}}dl{{margin-top:52px}}dt{{font:600 28px/1.3 I;color:{COR}}}dd{{margin:4px 0 30px;font:38px/1.3 I}}.graf p{{font-size:28px;color:{NEV};margin-top:44px}}</style>{P}'''
open(W+'/apresentacao.html','w').write(H)
# ---- ficha da gráfica A3
def linha(a,b):return f'<div><h2>{a}</h2>'+''.join(f'<p>{x}</p>' for x in b)+'</div>'
cs=lambda n,h:f'<div class="c"><i style="background:{h}"></i><b>{n}</b><span>{h}</span></div>'
rod='<footer>Fama Turismo · Arte em tamanho real e em curvas: polo_coordenador_costas_280mm e polo_marinho_peito_86mm · Daniel Passos, Estúdio Digital</footer>'
cab=lambda t,s:f'<header>{lo("horizontal_positiva")}<div><h1>{t}</h1><p>{s}</p></div></header>'
tam=['PP','P','M','G','GG','XG'];tab='<table><tr><th>Modelo</th>'+''.join(f'<th>{x}</th>' for x in tam)+'<th>Total</th></tr>'+''.join(f'<tr><td>{m}</td>'+'<td></td>'*7+'</tr>' for m in('Tradicional','Baby look'))+'</table>'
S=f'<section>{cab("Polo do coordenador","Frente e costas")}<div class="f" style="background-image:url(file://{F}/larga.jpg)"></div><aside>'+linha('Malha',['Piquet marinho, PV ou 100% algodão. Gola e punho em retilínea marinho, com filete coral e branco.','Recorte lateral em marinho claro. Sem recorte, faça a camisa toda marinho.'])+linha('Costas, no centro',['28 × 20,1 cm, em silk ou DTF. Topo a 7 cm da costura da gola.','No P e na baby look, reduza a arte inteira para 24 cm de largura.'])+linha('Peito, lado do coração',['8,6 cm de largura, em bordado ou DTF.','No bordado, peça uma amostra: os pontinhos da mala são pequenos.'])+f'<div><h2>Cores</h2><div class="cs">{cs("Marinho",MAR)}{cs("Coral",COR)}{cs("Marinho claro",CL)}{cs("Branco","#FFFFFF")}</div></div></aside>{rod}</section>'
S+=f'<section>{cab("Posição e medidas","Tamanho de referência: G")}<div class="d"><figure>{fig(True,"width:100%")}<figcaption>Frente</figcaption></figure><figure>{fig(False,"width:100%")}<figcaption>Costas</figcaption></figure></div><div class="q"><h2>Quantidade por tamanho</h2>{tab}</div>{rod}</section>'
H=f'''<meta charset="utf-8"><style>{fontes}@page{{size:420mm 297mm;margin:0}}body{{font:4.1mm/1.45 I}}section{{width:420mm;height:297mm;padding:14mm 16mm;break-after:page;display:flex;flex-direction:column;overflow:hidden}}section:last-child{{break-after:auto}}header{{display:flex;justify-content:space-between;align-items:center;margin-bottom:7mm}}.lo{{height:20mm}}header div{{text-align:right}}h1{{font:12mm/1 J;letter-spacing:-.03em}}header p{{margin-top:2.5mm;color:#4d5965;font-size:4.6mm}}.f{{border-radius:5mm;background:center 40%/cover;height:166mm;flex:none;margin-bottom:8mm}}h2{{font:6mm/1.1 J;letter-spacing:-.02em;margin-bottom:2mm}}aside{{display:grid;grid-template-columns:repeat(4,1fr);gap:9mm;flex:1}}aside p{{color:#3b4a59;margin-top:1mm}}.cs{{display:grid;grid-template-columns:1fr 1fr;gap:3mm}}.c{{display:grid;grid-template-columns:9mm 1fr;column-gap:3mm;font-size:3.5mm;line-height:1.3}}.c i{{grid-row:span 2;height:9mm;border-radius:2mm;box-shadow:inset 0 0 0 .2mm #b8c6d2}}.c span{{color:#4d5965}}footer{{margin-top:auto;font-size:3.4mm;color:#4d5965}}
.d{{display:grid;grid-template-columns:1fr 1fr;gap:10mm}}figure svg{{display:block}}figcaption{{font:6mm J;letter-spacing:-.02em;margin-left:78mm}}.q{{margin-top:8mm}}table{{width:100%;border-collapse:collapse}}th,td{{border:.25mm solid #b8c6d2;height:9.5mm;text-align:center;width:11%;font-size:4.2mm}}th{{background:{NEV};font-weight:600}}th:first-child,td:first-child{{text-align:left;padding-left:4mm;width:23%}}</style>{S}'''
open(W+'/ficha_coord.html','w').write(H)
js='''const{chromium}=require('playwright');(async()=>{const[W,a,f]=process.argv.slice(1),b=await chromium.launch({args:['--allow-file-access-from-files']});await Promise.all([['apresentacao',a,1080,1350,'1080px','1350px'],['ficha_coord',f,1587,1123,'420mm','297mm']].map(async([n,o,w,h,pw,ph])=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+W+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);console.log(n,await p.evaluate(()=>[...document.querySelectorAll('section')].map(s=>s.scrollHeight-s.clientHeight).join()));await p.pdf({path:o,width:pw,height:ph,printBackground:true,preferCSSPageSize:true})}));await b.close()})()'''
subprocess.run(['node','-e',js,W,U+'/Apresentacao_Polo_Coordenador.pdf',U+'/Ficha_Tecnica_Polo_Coordenador_A3.pdf'],check=True)
