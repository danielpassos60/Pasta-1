"""Crachá com foto. Uso: python3 cracha_foto.py PESSOA.png NOME SOBRENOME guia|coordenador|equipe PASTA_SAIDA && node artes_render.js PASTA_SAIDA
PESSOA.png: busto recortado, fundo transparente. A foto e o crachá pronto são dados pessoais: ficam fora do repositório público."""
import sys,base64,json,os
F,NOME,SOBRE,QUEM,SAI=sys.argv[1:6];SAI=os.path.abspath(SAI);sys.argv=['x',SAI]
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import artes as a
from PIL import Image
W,H=Image.open(F).size;uri='data:image/png;base64,'+base64.b64encode(open(F,'rb').read()).decode()
def nome(t,tam,y,c,p,k):
    lar=a.texto(t,tam,0,0,c,p,a.PF,k)[1];return a.tx(t,tam*min(1,48/lar),8,y,c,p,k=k)
def frente(cargo,cor,ct):
    g=f'<rect width="60" height="92" fill="{a.MAR}"/>'+a.lg('horizontal_negativa',27,30,13.5,True)[0]
    pw,ph=25.2,28;x=30-pw/2;ih=H*pw/W # painel vertical da foto, apoiado na faixa da função
    g+=f'<rect y="30" width="60" height="30" fill="{a.NEV}"/><clipPath id="p"><path d="M{x} 60.05V35a3 3 0 0 1 3-3H{x+pw-3}a3 3 0 0 1 3 3V60.05Z"/></clipPath>'
    g+=f'<g clip-path="url(#p)"><rect x="{x}" y="32" width="{pw}" height="{ph+.1}" fill="#B9CEDD"/><image href="{uri}" x="{x}" y="{60.05-ih:.3f}" width="{pw}" height="{ih:.3f}" preserveAspectRatio="none"/></g>'
    g+=f'<rect y="60" width="60" height="7.6" fill="{cor}"/>'+a.tx(cargo,3.15,8,64.95,ct,'ExtraBold',a.PF,.06)+nome(NOME,6.6,76.1,a.BRA,'ExtraBold',-.02)+nome(SOBRE,4.6,81.6,a.NEV,'Medium',-.01)
    return g+a.rota([(8.4,87.6),(28,87.6),(38,87.4),(49,85)],1.75,.36,a.COR,a.COR,5.6)
t,c,ct=next(q[1:] for q in a.CARG if q[0]==QUEM)
a.salva(f'{SAI}/cracha_{QUEM}_frente_54x86mm',a.svg(60,92,frente(t,c,ct)),60,92,20,True)
a.salva(f'{SAI}/cracha_verso_54x86mm',a.svg(60,92,a.verso()),60,92,20,True)
json.dump(a.JOBS,open(SAI+'/jobs.json','w'));print('foto:',round(W/25.2*25.4),'dpi')
