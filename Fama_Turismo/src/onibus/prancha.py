# Monta a prancha A3 (2 páginas) e o trabalho de render.
import json,base64,os
A=os.path.dirname(os.path.abspath(__file__));B=A+'/build/';K=A+'/../../Identidade_08/';M=json.load(open(B+'medidas.json'))
f=lambda n,p:f"@font-face{{font-family:{n};font-weight:{p[0]};src:url(file://{os.path.realpath(K)}/08_Fontes/{p[1]}.ttf)}}"
css=''.join([f('J',(800,'PlusJakartaSansExtraBold')),f('J',(700,'PlusJakartaSansBold')),f('I',(400,'Inter')),f('I',(600,'InterSemiBold'))])
logo=open(K+'01_Logos/SVG/fama_horizontal_positiva.svg').read().replace('<svg ','<svg class="lg" ',1)
sim=lambda n:open(B+n+'_sim.svg').read()
def med(n,q):
    a=[c for c in M[n]['caixas'] if c[0]==q][0];return a
num=lambda v:f'{round(v/10):,} cm'.replace(',','.')
def linhas(n,nome,itens):
    r=''
    for q,rot in itens:
        _,x0,y0,x1,y1=med(n,q);r+=f'<tr><td>{rot}</td><td>{num(x1-x0)}</td><td>{num(y1-y0)}</td><td>{num(x0-(100 if n=='lateral_direita' else 50))}</td><td>{num(3450-y1)}</td></tr>'
    return f'<tr class="s"><td colspan="5">{nome}</td></tr>{r}'
L=[('logo','Logo'),('A experiência começa','Lema, linha 1'),('antes do embarque.','Lema, linha 2'),('avião','Avião'),('site','Site'),('WhatsApp','WhatsApp')]
tab=linhas('lateral_direita','Lateral direita (lado da porta)',L)+linhas('lateral_esquerda','Lateral esquerda (lado do motorista)',L)+linhas('traseira','Traseira',[('logo','Logo'),('WhatsApp','WhatsApp'),('site','Site')])+linhas('frente','Frente',[('logo','Logo'),('nome no alto','Fama Turismo'),('site','Site')])
cores=[('Marinho','#142A43','70 37 0 74'),('Coral','#E77B59','0 47 61 9'),('Azul','#2864A5','76 39 0 35'),('Névoa','#DCE8F0','8 3 0 6')]
cab=lambda t:f'<header><h1>{t}</h1>{logo}</header>'
h=f'''<meta charset=utf8><style>{css}@page{{size:420mm 297mm;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font:400 11.5pt/1.5 I;color:#142A43}}section{{width:420mm;height:296.8mm;padding:14mm 16mm;page-break-after:always;overflow:hidden}}section:last-child{{page-break-after:auto}}
header{{display:flex;justify-content:space-between;align-items:center;margin-bottom:5mm}}h1{{font:800 25pt/1.1 J;letter-spacing:-.03em}}.lg{{height:19mm;width:auto}}h2{{font:800 14pt/1.2 J;letter-spacing:-.02em;margin-bottom:2.5mm}}figure svg{{display:block;width:100%}}figcaption{{font:600 10.5pt I;margin-bottom:1mm}}
.g{{display:grid;grid-template-columns:292mm 1fr;gap:9mm}}.v{{display:grid;gap:4mm;align-content:start}}.v+.v svg{{height:106mm;width:auto;margin:auto}}
.t{{display:grid;grid-template-columns:225mm 1fr;gap:16mm}}table{{border-collapse:collapse;width:100%;font-size:10.5pt}}td,th{{text-align:left;padding:1.55mm 2mm;border-bottom:.25mm solid #C9D6E0}}th{{font:700 10pt J}}td:not(:first-child),th:not(:first-child){{text-align:right}}.s td{{font:700 11pt J;background:#DCE8F0;border:0}}
.c{{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-bottom:8mm;font-size:9.5pt;line-height:1.45}}.c i{{display:block;height:17mm;border-radius:2.5mm;margin-bottom:1.5mm}}.c b{{font:700 10.5pt J}}ol{{padding-left:6mm}}li{{margin-bottom:2.2mm}}</style>
<section>{cab('Plotagem do ônibus')}<div class=g><div class=v><figure><figcaption>Lateral direita (lado da porta)</figcaption>{sim('lateral_direita')}</figure><figure><figcaption>Lateral esquerda (lado do motorista)</figcaption>{sim('lateral_esquerda')}</figure></div><div class=v><figure><figcaption>Traseira</figcaption>{sim('traseira')}</figure><figure><figcaption>Frente</figcaption>{sim('frente')}</figure></div></div></section>
<section>{cab('Medidas e instruções para a gráfica')}<div class=t><div><table><tr><th>Peça</th><th>Largura</th><th>Altura</th><th>Da ponta esquerda</th><th>Da base da lataria</th></tr>{tab}</table></div><div><h2>Cores</h2><div class=c>{''.join(f'<div><i style="background:{x}"></i><b>{n}</b><br>{x}<br>CMYK {k}</div>' for n,x,k in cores)}</div>
<h2>Antes de imprimir</h2><ol><li>Medir o ônibus real. O desenho é um modelo rodoviário de 14,0 m por 2,55 m, com 3 eixos e porta na frente.</li><li>Ajustar a arte às medidas reais. Logo, lema, site e WhatsApp ficam longe de rodas, porta, janelas, lanternas e placa.</li><li>Fazer prova de cor. Os valores CMYK são aproximados.</li><li>Conferir maçanetas, tampas do bagageiro, grades de ar e frisos, que mudam em cada ônibus.</li><li>Não cobrir janelas, para-brisa, lanternas, faróis e placa.</li></ol><h2 style="margin-top:7mm">Arquivos</h2><p>PDF em escala 1:10 e SVG, com textos em curvas e sangria nas bordas. A lataria é branca: imprimir só o que está na arte.</p></div></div></section>'''
open(B+'prancha.html','w').write(h)
