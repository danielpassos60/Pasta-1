"""Os 9 posts da grade, no estilo da fileira do topo (título grande à esquerda, logo no canto, fundo azul).
Uso: python3 nove.py && NODE_PATH=$(npm root -g) node nove.js   -> build/nove/N_nome.jpg em 2160x2700
A grade alterna foto e informação, como um tabuleiro; só o 4 tem a Malinha e só o 3 e o 4 são carrossel; todo fundo é foto real, nada de cor lisa.
O número é a ordem de postar: com o post dos valores fixado e os vídeos do Xingó e da marca já no ar, fecham 4 fileiras. Preço só na legenda.
rocha.jpg e rio.jpg são quadros dos clipes Pexels 9172842 e 9074953 (Constantino Filmes); as outras fotos estão em Videos_Instagram/fonte/fotos_hd.json (coqueiro-alta é a de fonte/fotos)"""
import os
from modelos import *
B=f'{A}/build/nove';os.makedirs(B,exist_ok=True)
H=lambda n:f'{F}{A}/fotos/{n}.jpg' if n=='coqueiro-alta' else f'{F}{R}/Videos_Instagram/fonte/fotos_hd/{n}.jpg'
LP=f'{F}{ID}/01_Logos/SVG/fama_horizontal_positiva.svg'
CSS='''<style>.bg{position:absolute;inset:0;background-size:cover}h1.t{position:absolute;left:55px;top:56px;font-size:114px;line-height:.98;letter-spacing:-.045em;text-shadow:0 4px 30px #0a213680}.sb{position:absolute;left:62px;font:600 36px/1.35 I;text-shadow:0 2px 14px #0a2136b0}.lg{position:absolute;right:60px;top:66px;height:102px}
.tq{position:absolute;left:60px;width:960px;height:300px;color:#142A43;filter:drop-shadow(0 14px 26px #0A28404d)}.tq>div{position:absolute;inset:0;background:#fff;border-radius:34px;-webkit-mask:radial-gradient(circle 24px at 520px 0,#0000 97%,#000) top/100% 51% no-repeat,radial-gradient(circle 24px at 520px 100%,#0000 97%,#000) bottom/100% 51% no-repeat}
.tq .d{position:absolute;left:46px;top:0;bottom:0;width:460px;display:flex;flex-direction:column;justify-content:center}.tq .d b{font:800 52px/1.08 J;letter-spacing:-.035em}.tq .d span{font:500 32px/1.35 I;color:#4d5965;margin-top:12px}.tq .f{position:absolute;left:519px;top:44px;bottom:44px;border-left:4px dotted #c3ced8}.tq .v{position:absolute;left:520px;right:0;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center}.tq .preco{font-size:150px}.tq .preco i{font-style:normal;font-size:44px;margin:6px 10px 0 0;letter-spacing:0}.tq .v span{font:600 32px I;margin-top:24px}
.bt{position:absolute;left:60px;right:60px;display:flex;align-items:center;justify-content:center;background:#E77B59;color:#142A43;border-radius:26px;height:100px;font:800 42px J;letter-spacing:-.02em;box-shadow:0 10px 24px #0a213640}.il{position:absolute;font:600 22px I;text-shadow:0 0 12px #0a1828e6,0 1px 4px #0a1828e6}</style>'''
def post(bg,corpo,veu='linear-gradient(180deg,#0B2F4Fd9,#0B2F4F94 24%,#0B2F4F1f 48%,#0B2F4F00 62%)',logo=LOGO,ft=''):
    return doc(CSS+(f'<div class="bg" style="background:url(\'{bg[0]}\') {bg[1]};{ft or "filter:saturate(1.12) contrast(1.03)"}"></div>' if bg else '')+f'<div class="a" style="inset:0;background:{veu}"></div>{corpo}<img class="lg" src="{logo}">')
def bilhete(y,d,s,p,q):return f'<div class="tq" style="top:{y}px"><div><div class="d"><b>{d}</b><span>{s}</span></div><div class="f"></div><div class="v"><div class="preco"><i>R$</i>{p}</div><span>{q}</span></div></div></div>'
T=lambda t,s='',y=307,fs=114:f'<h1 class="t" style="font-size:{fs}px">{t}</h1>'+(f'<div class="sb" style="top:{y}px">{s}</div>' if s else '')
VEU='linear-gradient(180deg,#0E4478e6,#0E4478a3 26%,#0E44782e 48%,#0E447800 60%)'
AZUL='radial-gradient(1000px 800px at 80% 0,#2f78bf,#1f5690 46%,#142A43 100%)'
CEU='radial-gradient(900px 760px at 50% 62%,#ffffff,#DCE8F0 46%,#b4d2e8 100%)'
MA=lambda p:f'{F}{R}/Mascote/Poses/{p}.png'
P={}
def cartao_(a,b,y=None,baixo=64):return f'<div class="a" style="left:60px;{f"top:{y}px" if y else f"bottom:{baixo}px"};background:#fff;color:{M};border-radius:28px;padding:28px 42px;box-shadow:0 12px 26px #0A284059"><div style="font:800 44px/1.1 J;letter-spacing:-.03em">{a}</div><div style="font:500 31px/1.3 I;color:#4d5965;margin-top:9px">{b}</div></div>'
IL=lambda t='Foto ilustrativa':f'<div class="il" style="right:60px;bottom:34px">{t}</div>'
# --- fotos ---
P['1_Praia_ou_canion']=post(None,f'<div class="a" style="left:0;top:0;width:540px;height:1350px;background:url(\'{H("pg-coqueiro")}\') 50% 60%/cover;filter:saturate(1.2) brightness(1.06)"></div><div class="a" style="left:540px;top:0;width:540px;height:1350px;background:url(\'{F}{B}/rocha.jpg\') 74% 50%/cover;filter:saturate(1.25) brightness(1.14)"></div><div class="a" style="inset:0;background:linear-gradient(180deg,#17538c 0,#17538cf2 20%,#17538c99 32%,#17538c00 46%,#0E447800 74%,#0E4478b0)"></div><div class="a" style="left:537px;top:430px;width:6px;height:920px;background:linear-gradient(180deg,#fff0,#fff 14%)"></div>'+T('Praia<br>ou cânion?','Só vale escolher um')+''.join(f'<div class="a" style="left:{x}px;top:1090px;width:540px;display:flex;flex-direction:column;align-items:center"><div style="width:96px;height:96px;border-radius:50%;background:{C};color:{M};display:flex;align-items:center;justify-content:center;font:800 56px J">{k}</div><div style="font:800 60px J;letter-spacing:-.035em;margin-top:18px;text-shadow:0 3px 18px #0a2136b0">{n}</div></div>' for x,k,n in((0,1,'Praia'),(540,2,'Cânion'))),veu='none')
P['5_Piranhas']=post((H('pir1'),'24% 50%/cover'),T('Piranhas,<br>Alagoas','Cidade histórica tombada pelo Iphan,<br>na beira do Rio São Francisco')+cartao_('Dia 13 de março a gente passa por aqui','Na viagem dos Cânions do Xingó'),ft='filter:saturate(1.18) contrast(1.04) brightness(1.05)',veu='linear-gradient(180deg,#17538cf5,#17538cb8 26%,#17538c40 44%,#17538c00 56%)')
P['8_Mar_e_lagoa']=post((H('coqueiral-aereo'),'50% 78%/cover'),T('Mar de manhã,<br>lagoa à tarde','Praia do Saco + Lagoa dos Tambaquis',282,100)+cartao_('Domingo, 21 de fevereiro','Bate-volta saindo de Salvador',baixo=84)+IL(),ft='filter:saturate(.86) hue-rotate(7deg) brightness(1.08)',veu='linear-gradient(180deg,#17538cf0,#17538cb0 24%,#17538c38 44%,#17538c00 58%)')
P['7_Voce_faz_a_mala']=post((H('pg-jangadas'),'50% 8%/cover'),T('Você faz a mala.<br>A gente cuida<br>do resto.','Transporte, guia local e coordenador do grupo',382,96),veu='linear-gradient(180deg,#17538ce6,#17538c99 26%,#17538c29 46%,#17538c00 58%)')
# --- curiosidades: foto inteira, título e cartão com o dado ---
VJ='linear-gradient(180deg,#17538cf0,#17538cb0 24%,#17538c38 44%,#17538c00 58%)'
P['2_Primeira_missa']=post((H('litoral-bahia'),'50% 14%/cover'),T('A primeira missa<br>foi na Bahia','Você sabia?',268,91)+cartao_('26 de abril de 1500','Na praia de Coroa Vermelha, pertinho de Porto Seguro',baixo=84)+IL('Foto ilustrativa do litoral baiano'),veu=VJ,ft='filter:saturate(1.3) contrast(1.04) brightness(1.06)')
P['6_Velho_Chico']=post((f'{F}{B}/rio.jpg','62% 50%/cover'),T('O Velho Chico<br>nasce em Minas','Você sabia?',286,102)+cartao_('E só encontra o mar 2.700 km depois','No caminho, passa pelos cânions do sertão',baixo=84)+IL(),veu=VJ,ft='filter:saturate(1.3) contrast(1.04) brightness(1.12)')
# --- Malinha ---
chao=lambda x,y,w:f'<div class="a" style="left:{x-14}px;top:{y-6}px;width:{w+28}px;height:52px;border-radius:50%;background:#2b1f14;opacity:.5;filter:blur(16px)"></div><div class="a" style="left:{x+w*.14}px;top:{y-4}px;width:{w*.72}px;height:26px;border-radius:50%;background:#1d140c;opacity:.45;filter:blur(8px)"></div>'
tit=T
def balao(x,y,w,h,bico='esq'):  # corpo do balão com a ponta virada para a Malinha
    p={'esq':'left:-30px;bottom:120px;transform:rotate(45deg)','baixo':'left:120px;bottom:-26px;transform:rotate(45deg)'}[bico]
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;filter:drop-shadow(0 14px 24px #1c3f6338);color:{M}"><div class="a" style="{p};width:64px;height:64px;background:#fff;border-radius:12px"></div><div style="position:relative;background:#fff;border-radius:40px;padding:44px 48px">{h}</div></div>'
forte=lambda t:f'<div style="font:800 58px/1.04 J;letter-spacing:-.04em;color:#C9532F">{t}</div>'
texto=lambda t,m=20:f'<div style="font:500 38px/1.38 I;color:{M};margin-top:{m}px">{t}</div>'
CK=f'<svg width="46" height="46" viewBox="0 0 24 24" style="flex:none"><circle cx="12" cy="12" r="11" fill="{C}"/><path d="M7 12.400l3.400 3.400L17 9" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>'
lista=lambda L:'<div style="display:grid;gap:19px;margin-top:4px">'+''.join(f'<div style="display:flex;gap:18px;align-items:center;font:700 38px J;letter-spacing:-.03em;white-space:nowrap">{CK}{x}</div>' for x in L)+'</div>'
def mal(corpo,rastro='',bg=('maceio-coqueiro','50% 60%/cover'),ft='filter:saturate(1.15) contrast(1.02) brightness(1.04)'):return post((H(bg[0]),bg[1]),rastro+corpo,veu=VJ,ft=ft)  # a Malinha sempre pisa numa foto real
def rs(i,n):return trilha(i,n,y=1262,h=34) if n else ''
DOC='<div style="font:700 35px/1.3 J;letter-spacing:-.02em;display:flex;gap:18px;align-items:flex-start;margin-top:20px">'+CK+'<span>'
P['9_Qual_documento']=post((H('maceio-coqueiro'),'50% 0%/cover'),T('Que documento<br>eu levo?','Só documento original vale no embarque',264,92)+f'<div class="a" style="left:60px;right:60px;bottom:64px;background:#fff;color:{M};border-radius:34px;padding:22px 44px 42px;box-shadow:0 14px 30px #0A284059">'+''.join(DOC+x+'</span></div>' for x in('RG, CNH ou outro documento oficial com foto','Em bom estado e na validade','Menor de 12 anos: RG ou certidão de nascimento'))+'</div>',veu=VJ,ft='filter:saturate(1.18) contrast(1.03) brightness(1.06)')
N=7;R8={}
def resp(i,q,pose,h,w=470,x=40,y=770,fs=108,by=430,bx=478,bw=542,bg=None,**k):R8[i]=mal(rs(i,N)+tit(q,fs=fs)+chao(x+50,1206,w-110)+f'<img class="a" src="{MA(pose)}" style="left:{x}px;top:{y}px;width:{w}px">'+balao(bx,by,bw,h),bg=bg,**k)
R8[0]=mal(rs(0,N)+tit('A Malinha<br>responde','Dúvidas de quem vai viajar com a gente',300,114)+chao(130,1212,430)+f'<img class="a" src="{MA("oi")}" style="left:36px;top:520px;width:640px">',bg=('maceio-guarda-sol','44% 62%/128%'))
resp(1,'Como eu<br>reservo?','celular',forte('Pelo site')+texto('Escolha a viagem e toque em reservar. O pedido chega pronto no nosso WhatsApp.'),w=480,x=30,y=644,bg=('coqueiro-alta','50% 50%/cover'))
resp(2,'Como eu<br>pago?','embarque',forte('Por Pix')+texto('No CNPJ da Fama Turismo. O SAC confirma a sua vaga e envia o comprovante.'),w=540,x=20,y=640,bg=('por_do_sol','60% 50%/cover'))
resp(3,'De onde<br>a gente sai?','aponta',forte('De Salvador')+texto('O local e o horário estão na página da viagem, e o coordenador do grupo confirma com você.'),w=530,x=16,y=670,bg=('pelourinho','72% 50%/cover'))
resp(4,'Vai alguém<br>com o grupo?','pisca',forte('Sim, sempre')+texto('O coordenador vai do embarque até a volta, e o guia local mostra o destino.'),w=460,x=30,y=690,bg=('passarela','50% 50%/cover'))
resp(5,'O que levo<br>para a praia?','praia',lista(['Documento original','Protetor solar','Roupa de banho','Toalha','Garrafa de água','Roupa seca na volta']),w=440,x=40,y=722,bg=('pg-jangadas','30% 63%/135%'),ft='transform:scaleX(-1);filter:saturate(1.1) brightness(1.03)')
R8[6]=mal(rs(6,N)+tit('Ficou outra<br>dúvida?','Comente aqui ou chame o SAC no WhatsApp')+f'<div class="bt" style="top:392px;left:60px;right:auto;width:560px;gap:18px;box-shadow:0 10px 24px #1c3f6338">{WA.format(48,M)}(71) 98112-7676</div>'+chao(340,1206,420)+f'<img class="a" src="{MA("comemora")}" style="left:270px;top:560px;width:560px">',bg=('praia-coqueiro-mar','92% 50%/cover'),ft='transform:scaleX(-1);filter:saturate(1.05) brightness(1.04)')
for i,h in R8.items():P[f'4_Carrossel_Malinha_responde__{i+1:02d}']=h
# --- carrossel da cidade ---
K=6;VC='linear-gradient(180deg,#17538ce6,#17538c94 24%,#17538c26 44%,#17538c00 56%,#17538c00 74%,#0E447899)'
def cid(i,f,pos,t,s,extra='',fs=114,v=VC,y=307,ft=''):P[f'3_Carrossel_Porto_Seguro__{i+1:02d}']=post((H(f),pos),trilha(i,K,y=1240,h=36)+T(t,s,y,fs)+extra,veu=v,ft=ft or 'filter:saturate(1.18) contrast(1.03) brightness(1.03)')
cid(0,'ps-casario','62% 50%/cover','Porto Seguro<br>além da praia','Passe para o lado e conheça a cidade',fs=108,y=300)
cid(1,'ps-igreja','50% 2%/cover','Centro<br>Histórico','No alto da cidade, com igreja,<br>casario e vista para o mar')
cid(2,'ps-casas-cor','40% 60%/cover','Cada casa<br>de uma cor','Leve o celular carregado')
cid(3,'arraial-rua','50% 60%/cover','Arraial<br>d’Ajuda','Rua de pedra, lojinha e flor na porta')
cid(4,'arraial-praia','60% 60%/cover','E a praia,<br>claro','Falésia, coqueiral e areia clara em Arraial')
cid(5,'arraial-barco','44% 50%/cover','Vamos<br>juntos?','',cartao_('29 de abril a 2 de maio','Quatro dias, saindo de Salvador',y=850)+'<div class="bt" style="top:1024px">Veja tudo no link da bio</div>')
# no perfil, o ícone de carrossel fica no canto de cima: nas duas capas a logo desce para não ser coberta
for n in P:
    if n.endswith('__01'):P[n]=P[n].replace('<img class="lg"','<img class="lg" style="top:212px"')
for n,h in P.items():open(f'{B}/{n}.html','w',encoding='utf8').write(h)
print(len(P),'páginas')
