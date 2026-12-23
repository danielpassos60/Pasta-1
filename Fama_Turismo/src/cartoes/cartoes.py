"""10 cartões de viagem (cartão de embarque) 210 x 99 mm + 3 mm de sangria, textos em curvas. Uso: python3 cartoes.py PASTA_TEMP"""
import sys,os,json,math,io,base64,subprocess
from PIL import Image,ImageOps
A=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[A+'/..',A+'/../uniforme3d']
TMP=os.path.abspath(sys.argv[1]);sys.argv[1]=TMP+'/x';os.makedirs(TMP+'/x',exist_ok=True)
from uniforme import texto,logo,AVIAO,MAR,COR,AZU,NEV,BRA
import segno,re
src=open(A+'/../uniforme3d/artes.py').read();exec(src[src.index('def tx('):src.index('def svg(')].replace('PF','"PlusJakartaSans"')) # reaproveita tx, lg e rota
R=A+'/../..';OUT=os.path.normpath(R+'/Identidade_08/09_Cartoes_de_Viagem')
for d in('','/Imagens'):os.makedirs(OUT+d,exist_ok=True)
IN='Inter';CZ='#4D5965'
it=lambda t,s,x,y,c=MAR,p='',a='inicio':texto(t,s,x,y,c,p,IN,0,a)[0]
larg=lambda t,p='ExtraBold':texto(t,1,0,0,'x',p,'PlusJakartaSans',-.02)[1]
# nome, título (linhas), linha de apoio, destino no verso, foto, posição do corte, data, horário, local, nota
C=[('praia_do_saco',['Praia do Saco','+ Lagoa dos Tambaquis'],'Sergipe, 21 de fevereiro de 2027','Praia do Saco','litoral-coqueiral',(.5,.5),'21/02/2027','','Terminal Rodoviário de Salvador','Foto ilustrativa'),
('canions_do_xingo',['Cânions do Xingó','+ Piranhas'],'Alagoas, 11 a 14 de março de 2027','Cânions do Xingó','rio-sao-francisco',(.2,.5),'11 a 14/03/2027','23h','Rodoviária de Salvador',''),
('porto_seguro',['Porto Seguro','+ Arraial d’Ajuda'],'Bahia, 29 de abril a 2 de maio de 2027','Porto Seguro','ps-casario',(.5,.5),'29/04 a 02/05/2027','','',''),
('prado_alcobaca',['Prado','e Alcobaça'],'Bahia','Prado e Alcobaça','prado',(.5,.5),'','','',''),
('natal',['Natal'],'Rio Grande do Norte','Natal','natal',(.5,.5),'','','',''),
('recife_porto_de_galinhas',['Recife, Carneiros','e Porto de Galinhas'],'Pernambuco','Recife e Porto de Galinhas','pg-piscina',(.5,.3),'','','',''),
('regiao_dos_lagos',['Cabo Frio, Arraial','do Cabo e Búzios'],'Rio de Janeiro','Região dos Lagos','buzios',(.5,.4),'','','',''),
('vitoria_vila_velha',['Vitória','e Vila Velha'],'Espírito Santo','Vitória e Vila Velha','vitoria',(.5,.85),'','','',''),
('chapada_diamantina',['Chapada','Diamantina'],'Bahia','Chapada Diamantina','chapada-pai-inacio',(.5,.3),'','','',''),
('maceio',['Maceió'],'Alagoas','Maceió','maceio-pajucara',(.5,.5),'','','','')]
def foto(k,pos):
    f=f'{R}/Videos_Instagram/fonte/fotos_hd/{k}.jpg'
    if not os.path.exists(f):f=f'{R}/Instagram/fonte/fotos/{k}.jpg'
    i=Image.open(f).convert('RGB');W=1856;H=round(W*105/156.4);i=ImageOps.fit(i,(W,H),Image.LANCZOS,centering=pos);b=io.BytesIO();i.save(b,'JPEG',quality=84)
    print(k,'dpi da foto ~',round(min(Image.open(f).size[0],Image.open(f).size[1]*156.4/105)/156.4*25.4));return base64.b64encode(b.getvalue()).decode()
def frente(c):
    n,T,sub,_,k,pos,*r=c;nota=r[3];P=153
    t=min(13.5,124/max(map(larg,T)));y=93-7.6
    g=f'<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{MAR}" stop-opacity=".62"/><stop offset=".3" stop-color="{MAR}" stop-opacity=".12"/><stop offset=".45" stop-color="{MAR}" stop-opacity=".08"/><stop offset=".72" stop-color="{MAR}" stop-opacity=".62"/><stop offset="1" stop-color="{MAR}" stop-opacity=".9"/></linearGradient></defs><rect width="216" height="105" fill="{MAR}"/><svg x="0" y="0" width="{P}" height="105" viewBox="0 0 {P} 105"><image href="data:image/jpeg;base64,{foto(k,pos)}" x="-1.7" width="156.4" height="105" preserveAspectRatio="xMidYMid slice"/></svg><rect width="{P}" height="105" fill="url(#a)"/>'
    g+=lg('horizontal_negativa',38,11,10)[0]
    for i,l in enumerate(T):g+=tx(l,t,11,y-(len(T)-1-i)*t*1.06,BRA,k=-.03)
    g+=it(sub,4.1,11.3,93,BRA,'Medium')
    if nota:g+=it(nota,2.1,P-5,95.6,BRA,a='fim')
    g+=rota([(62,18),(96,36),(138,4),(195,19)],2.5,.46,BRA,COR,13)
    for i,l in enumerate(['A experiência','começa antes','do embarque']):g+=tx(l,6.6,162,50+i*7.6,BRA)
    return g+it('Boa viagem com a Fama',2.9,162,80,NEV)
def campo(x,y,w,h,rot,val,fu,p=None):
    g=f'<rect x="{x}" y="{y+3.6}" width="{w}" height="{h}" rx="1.6" fill="{fu}"/>'+it(rot,2.5,x,y+2.2,CZ,'Medium')
    if val:
        s=min(p or 4.3,(w-5)/larg(val,'Bold'));g+=tx(val,s,x+2.6,y+3.6+h/2+s*.36,MAR,'Bold')
    return g
qr=segno.make('https://wa.me/5571991012641',error='m');M=[list(r) for r in qr.matrix]
def verso(c):
    n,T,sub,dest,_,_,data,hora,local,_=c;X=72;D=205
    g=f'<rect width="216" height="105" fill="{BRA}"/><rect width="63" height="105" fill="{NEV}"/>'
    # canhoto (lado esquerdo: é o avesso do lado marinho da frente)
    g+=lg('simbolo_positiva',6.4,10,8.6)[0]+tx('Via da equipe',4.4,19,16.4,MAR)
    g+=tx(dest,min(5,45/larg(dest)),10,27.5,MAR)
    g+=campo(10,32,46,10,'Passageiro','',BRA)+campo(10,48.5,46,8.6,'Data',data,BRA,3.9)+campo(10,63.5,13,8.6,'Poltrona','',BRA)+campo(25.5,63.5,30.5,8.6,'Telefone','',BRA)
    g+=it('A equipe destaca esta parte',2.4,10,85,CZ)+it('na hora do embarque.',2.4,10,88.6,CZ)
    g+=f'<path d="M63 0V105" stroke="#8FA9BF" stroke-width=".35" stroke-dasharray=".1 1.5" stroke-linecap="round"/>'
    # principal
    g+=tx('Cartão de embarque',6,X,16.6,MAR)+lg('horizontal_positiva',31,D-31,8.2)[0]
    s=5.6;wa=larg('Salvador')*s;s2=min(5.6,(D-X-wa-42)/larg(dest));wb=larg(dest)*s2;y=30.5
    g+=tx('Salvador',s,X,y,AZU)+tx(dest,s2,D-wb,y,AZU)
    a,b=X+wa+5,D-wb-9;g+=rota([(a,y-1.6),(a+(b-a)*.35,y-5),(a+(b-a)*.65,y-5),(b,y-2)],1.9,.36,COR,COR,6.5)
    g+=campo(X,36,D-X,10,'Passageiro','',NEV)
    g+=campo(X,53,54,10,'Data',data,NEV)+campo(X+58,53,35,10,'Horário',hora,NEV)+campo(X+97,53,36,10,'Poltrona','',NEV)
    g+=campo(X,70,72,10,'Local de embarque',local,NEV,3.9)
    g+=it('Leve documento oficial com foto. Reservas: (71) 98112-7676',2.35,X,92,CZ)
    q=22/len(M);x0,y0=D-22,72.4;g+='<path fill="%s" d="%s"/>'%(MAR,''.join(f'M{x0+j*q:.3f} {y0+i*q:.3f}h{q:.3f}v{q:.3f}h-{q:.3f}z' for i,r in enumerate(M) for j,v in enumerate(r) if v))
    tx_=x0-3.5
    for i,(t,p) in enumerate((('Dúvidas na viagem?','Bold'),('Fale com o guia:',''),('(71) 99101-2641','Bold'))):g+=it(t,2.7,tx_,78+i*4.1,MAR,p,'fim')
    return g
J=[]
for i,c in enumerate(C,1):
    for l,f in(('frente',frente),('verso',verso)):J.append(dict(n=f'{i:02d}_{c[0]}_{l}',s=re.sub(r'id="a"|#a\)',lambda m:m.group().replace('a',f'g{i}'),f(c))))
h='<meta charset="utf-8"><style>@page{size:216mm 105mm;margin:0}*{margin:0}svg.p{display:block;width:216mm;height:105mm;break-after:page}svg.p:last-child{break-after:auto}</style>'+''.join(f'<svg class="p" id="{j["n"]}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 216 105">{j["s"]}</svg>' for j in J)
open(TMP+'/c.html','w').write(h)
js="""const{chromium}=require('playwright');(async()=>{const[T,O]=process.argv.slice(1),b=await chromium.launch(),p=await b.newPage({viewport:{width:900,height:500},deviceScaleFactor:2.4});await p.goto('file://'+T+'/c.html');await p.pdf({path:O+'/Cartoes_de_viagem_para_a_grafica.pdf',width:'216mm',height:'105mm',printBackground:true,preferCSSPageSize:true});
const m=96/25.4;for(const id of await p.evaluate(()=>[...document.querySelectorAll('svg.p')].map(e=>e.id))){const r=await p.evaluate(i=>{const r=document.getElementById(i).getBoundingClientRect();return{x:r.x+scrollX,y:r.y+scrollY}},id);await p.screenshot({path:O+'/Imagens/'+id+'.jpg',type:'jpeg',quality:92,fullPage:true,clip:{x:r.x+3*m,y:r.y+3*m,width:210*m,height:99*m}})}await b.close()})()"""
subprocess.run(['node','-e',js,TMP,OUT],check=True)
