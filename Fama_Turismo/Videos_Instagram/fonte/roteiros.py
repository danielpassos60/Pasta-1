"""Os 8 vídeos do contrato (60 s, 1080x1920). Mude aqui textos, preços e fotos.
Uso: python3 roteiros.py && node camadas.js && python3 render.py 1   (número do vídeo)"""
import sys,os,json
AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ+'/../../Instagram/fonte')
from modelos import *
PS=dict(data='<em>29 de abril a 2 de maio</em> de 2027',nome=['Porto Seguro','+ Arraial d’Ajuda'],tipo='Excursão saindo de Salvador',precos=[('por pessoa','799','')],ics=['hospedagem','cafe','onibus','guia','coordenador'])
XI=dict(PS,data='<em>11 a 14 de março</em> de 2027',nome=['Cânions do Xingó','+ Piranhas'],precos=[('por pessoa','650','')])
CA=dict(data='<em>21 de fevereiro</em> de 2027, domingo',nome=['Praia do Saco','+ Lagoa dos Tambaquis'],tipo='Bate-volta saindo de Salvador',precos=[('Individual','175','1 pessoa'),('Casadinha','300','2 pessoas')],ics=['onibus','ar_condicionado','translado','guia','pulseira'])
def el(h,d=0,s=''):return f'<div class="el" data-d="{d}" style="width:fit-content;{s}">{h}</div>'
def tit(l,sub='',selo=None,fs=118):
    """Título em linhas (cada uma entra sozinha), texto de apoio e etiqueta."""
    d=.25;h=''
    if selo:h+=el(f'<div style="background:{C};color:{M};font:800 36px J;padding:15px 32px;border-radius:99px">{selo}</div>',d,'margin-bottom:26px');d+=.2
    for x in l.split('|'):h+=el(f'<h1 style="font-size:{fs}px;line-height:1.08;white-space:nowrap;text-shadow:0 4px 30px #0007">{x}</h1>',round(d,2));d+=.18
    if sub:h+=el(f'<p style="font:600 44px/1.36 I;max-width:900px;text-shadow:0 2px 16px #0009">{sub}</p>',round(d+.12,2),'margin-top:22px')
    return h
def lista(t,itens):
    h=el(f'<h1 style="font-size:92px">{t}</h1>',.2,'margin-bottom:26px')
    for k,(a,b) in enumerate(itens):h+=el(f'<div style="display:flex;gap:30px;align-items:center;width:960px;padding:22px 34px;background:#fffffff2;color:{M};border-radius:26px"><div style="flex:none;min-width:64px">{a}</div><div>{b}</div></div>',round(.6+k*.42,2),'margin-top:16px')
    return h
def dia(d,t,x):return(f'<b style="font-size:42px;color:#C9532F;display:block;width:{250 if len(d)>5 else 130}px">{d}</b>',f'<b style="font-size:42px;letter-spacing:-.01em">{t}</b><div style="font:500 32px/1.3 I;margin-top:6px;color:#4d5965">{x}</div>')
def inc(i,t):return(f'<img src="{ic(i)}" style="height:66px;width:66px;display:block">',f'<span style="font:600 40px I">{t}</span>')
def passo(n,l,sub=''):return el(f'<div class="j" style="width:150px;height:150px;border-radius:50%;background:{C};color:{M};display:grid;place-items:center;font-size:88px">{n}</div>',.15,'margin-bottom:28px')+tit(l,sub)
def card(v,selo=None):return (el(f'<div style="background:{C};color:{M};font:800 40px J;padding:16px 34px;border-radius:99px">{selo}</div>',.2,'margin:0 auto 34px') if selo else '')+el(cartao(v,0).replace('top:0px;transform:translateY(-50%)','position:static'),.35)
def chat(t,eu,d):return el(f'<div style="max-width:760px;background:{"#D9FDD3" if eu else "#fff"};color:#111b21;font:500 42px/1.35 I;padding:26px 34px;border-radius:34px;border-{"top-right" if eu else "top-left"}-radius:8px;box-shadow:0 8px 24px #0004">{t}</div>',d,f'margin:22px {"0" if eu else "auto"} 0 {"auto" if eu else "0"}')
def zap(t='Reserve pelo WhatsApp',d=1.1,n='(71) 98112-7676'):return el(f'<div style="width:960px;background:{C};color:{M};border-radius:30px;padding:34px 44px;display:flex;align-items:center;gap:32px">{WA.format(100,M)}<div><div style="font:600 36px I">{t}</div><div class="j" style="font-size:68px;letter-spacing:-.01em;margin-top:6px">{n}</div></div></div>',d,'margin-top:36px')
# cena: foto, html, duração, movimento (x0,y0,zoom0,x1,y1,zoom1), sombra ('b' baixo, 't' tudo)
def c(f,h,d=4.6,m=(.3,.5,1.05,.7,.5,1.12),s='b'):return dict(foto=f,html=h,dur=d,mov=m,sombra=s)
IN=(.5,.5,1.0,.5,.5,1.16);OUT=(.5,.5,1.18,.5,.5,1.0);LR=(.1,.5,1.04,.9,.5,1.04);RL=(.9,.5,1.04,.1,.5,1.04);UP=(.5,1,1.1,.5,0,1.1);DN=(.5,0,1.1,.5,1,1.1)
def fim(l='A experiência começa|antes do embarque'):return dict(foto=None,html=el(f'<img src="{LOGO.replace("horizontal","vertical")}" style="height:560px;display:block">',.2,'margin:0 auto')+el(f'<h2 style="font-size:66px;text-align:center;line-height:1.18">{l.replace("|","<br>")}</h2>',.7,'margin:56px auto 0')+el(f'<div style="display:flex;gap:20px;align-items:center;font:700 54px J">{WA.format(68,C)}(71) 98112-7676</div>',1.1,'margin:56px auto 0'),dur=5.5,mov=IN,sombra='')
V={}
V[1]=('porto_seguro','Porto Seguro',[
 c('arraial-praia',tit('Quatro dias|na Bahia','por R$ 799. Olha só o que cabe neles.','Lançamento',128),4.6,IN),
 c('ps-casario',tit('Porto Seguro','Casario colorido e sombra boa.'),4.4,LR),
 c('ps-igreja',tit('Centro|Histórico','Igreja e casario no alto da cidade.'),4.4,UP),
 c('ps-casas-cor',tit('Uma cor|em cada porta',''),4,RL),
 c('arraial-coqueiros',tit('Dia de praia','Areia, coqueiral e mar.'),4.2,IN),
 c('arraial-aerea',tit('Arraial|d’Ajuda','Mar e coqueiral.'),4.4,LR),
 c('arraial-rua',tit('Rua boa|de andar','Lojinha, flor e nenhuma pressa.'),4.4,IN),
 c('arraial-barco',tit('E vento|no rosto',''),4,(.35,.5,1.05,.7,.5,1.15)),
 c('trancoso-aerea',lista('O roteiro',[dia('29/04','Embarque','Saída de Salvador'),dia('30/04','Eco Parque e Arraial','Ingresso do parque à parte'),dia('01/05','Centro Histórico','E Coroa Vermelha'),dia('02/05','Manhã livre','E volta para Salvador')]),7.5,LR,'t'),
 c('ps-casario',lista('Está incluso',[inc('hospedagem','Hotel com café da manhã'),inc('onibus','Ônibus de luxo double deck'),inc('guia','Guia local'),inc('coordenador','Coordenador do grupo')]),6.4,RL,'t'),
 c('arraial-entardecer',card(PS,'Vagas abertas')+zap(d=1.2),6.6,RL,'t'),fim()])
V[2]=('canions_do_xingo','Cânions do Xingó',[
 c('xcan',tit('Tem um cânion|no meio do sertão','E a gente vai até lá.',None,104),5.2,(.35,.5,1.0,.7,.5,1.14)),
 c('rio-sao-francisco',tit('Rio São|Francisco','Água calma entre paredões.'),5,(.0,.5,1.03,.5,.5,1.05)),
 c('xcan',tit('Pedra|vermelha','O sol da tarde acende a cor.'),5,(1,.4,1.35,.75,.4,1.2)),
 c('pir1',tit('Piranhas,|Alagoas','Cidade histórica na curva do rio.'),5,(.6,.5,1.0,.2,.5,1.06)),
 c('pir1',tit('Ladeira e|casario','Para andar, olhar e fotografar.'),5,(.22,.75,1.75,.25,.6,1.4)),
 c('rio-sao-francisco',tit('Quatro dias|longe de tudo','e perto de quem importa.',None,112),4.6,(.85,.5,1.12,.45,.5,1.0)),
 c('xcan',lista('O roteiro',[dia('11/03','Embarque','23h, Rodoviária de Salvador'),dia('12/03','Cânions do Xingó','Chegada e visita'),dia('13/03','Piranhas','Centro histórico e Rota do Cangaço'),dia('14/03','Retorno','Café da manhã e volta')]),8,(.1,.5,1.1,.5,.5,1.1),'t'),
 c('pir1',lista('Está incluso',[inc('hospedagem','Pousada'),inc('cafe','Café da manhã, dias 13 e 14'),inc('onibus','Ônibus semi-leito'),inc('translado','Transfer para os passeios'),inc('guia','Guia local e coordenador')]),7,(.7,.5,1.05,.35,.5,1.05),'t'),
 c('xcan',tit('Sua vaga|por R$ 50','É a reserva por pessoa.<br>Até 6 anos, a viagem sai por R$ 50.',None,132),5.4,(.6,.5,1.2,.7,.5,1.0)),
 c('rio-sao-francisco',card(XI,'Reserva com R$ 50')+zap(d=1.2)+el('<div style="font:500 32px I">Catamarã, almoço e jantar à parte.</div>',1.6,'margin:24px auto 0'),6.6,(.3,.5,1.05,.7,.5,1.1),'t'),fim()])
V[3]=('praia_do_saco','Praia do Saco',[
 c('coqueiral-aereo',tit('Seu domingo|pode ser assim','',None,112),4.6,IN),
 c('litoral-coqueiral',tit('Praia do Saco','e Lagoa dos Tambaquis, em Sergipe.',None,118),4.8,LR),
 c('trio-sol',tit('Sem dormir|fora','Vai e volta no mesmo dia.'),4.4,(.2,.5,1.05,.5,.5,1.1)),
 c('onibus-janela',tit('Embarque','Saída da Rodoviária de Salvador. Dá para dormir no caminho.','Madrugada'),5.2,LR),
 c('coqueiral-aereo',tit('Praia do|Saco','Banho de mar, caminhada e almoço nas barracas.','Manhã'),5.2,DN),
 c('rede',tit('Lagoa dos|Tambaquis','Transfer até a lagoa para relaxar.','Tarde'),5.2,(.2,.5,1.05,.65,.5,1.08)),
 c('por_do_sol',tit('A volta','Areia no pé e história para contar.','Noite'),4.8,RL),
 c('litoral-coqueiral',lista('Está incluso',[inc('onibus','Ônibus com ar-condicionado'),inc('translado','Transfer para praia e lagoa'),inc('guia','Guia local'),inc('coordenador','Coordenador do grupo')]),6.6,RL,'t'),
 c('casal-mar',tit('Em dupla|sai mais barato','R$ 150 para cada um na casadinha.',None,104),5,IN),
 c('coqueiral-aereo',card(CA,'Domingo, 21/02')+zap(d=1.2),7.2,UP,'t'),fim()])
V[4]=('dica_mala','Dica: mala de 4 dias',[
 c('mala-vermelha',tit('Quatro dias.|Uma mala só','Dá, sim. Olha como.',None,122),5,IN),
 c('mala-moca',tit('Separe tudo|antes','Coloque em cima da cama o que você acha que vai usar.','Primeiro'),5.8,DN),
 c('mala-dobra',passo(1,'Enrole,|não dobre','A roupa ocupa menos espaço<br>e amassa menos.'),6,UP),
 c('mala-praia',passo(2,'Peças que|combinam','Poucas cores, muitas combinações.'),6,LR),
 c('protetor',passo(3,'Líquido no|saquinho','Protetor e xampu bem fechados, longe da roupa.'),6,IN),
 c('chinelo',passo(4,'Sapato no|fundo','O mais pesado vai no pé, na viagem.'),6,UP),
 c('mala-cinto',passo(5,'Deixe um|espaço','A mala sempre volta maior.'),6,LR),
 c('chapeu-areia',lista('Não esqueça',[inc('pulseira','Documento com foto'),inc('diversao','Carregador do celular'),inc('coordenador','Remédio de uso diário')]),6.4,DN,'t'),
 c('mala-aberta',tit('Salve este|vídeo','Você vai lembrar dele na véspera.'),4.8,IN),fim()])
V[5]=('dica_bate_volta','Dica: bolsa do bate-volta',[
 c('passarela',tit('O que levar|no bate-volta','6 coisas que salvam o seu dia de praia.',None,116),5,IN),
 c('protetor',passo(1,'Protetor|solar','Reaplique a cada duas horas e depois do mar.'),5.6,LR),
 c('crianca-chapeu',passo(2,'Chapéu|ou boné','Para os grandes e para os pequenos.'),5.6,(.5,.1,1.0,.5,.3,1.14)),
 c('coco',passo(3,'Muita água','E água de coco também conta.'),5.6,IN),
 c('chinelo',passo(4,'Chinelo e|toalha','Areia quente não perdoa.'),5.6,UP),
 c('familia-beira',passo(5,'Roupa seca','Para a volta ficar confortável.'),5.6,IN),
 c('onibus-janela',passo(6,'Casaco leve','O ar do ônibus esfria.'),5.6,RL),
 c('chapeu-areia',tit('E uma|sacolinha','O lixo volta com você. A praia agradece.','Extra'),5.4,DN),
 c('amigos-abraco',tit('Marque|a sua dupla','Quem esquece sempre alguma coisa?'),5,(.4,.4,1.0,.5,.4,1.12)),fim()])
V[6]=('proximos_destinos','Próximos destinos',[
 c('buzios',tit('Para onde|vamos depois?','Assista até o fim e escolha o seu.','Em breve',118),4.6,IN),
 c('prado',tit('Prado e|Alcobaça','Bahia'),3.7,LR),c('natal',tit('Natal','Rio Grande do Norte'),3.7,RL),
 c('recife-casario',tit('Recife','Pernambuco'),3.7,LR),c('carneiros-igreja',tit('Praia dos|Carneiros','Pernambuco'),3.7,(.4,.5,1.0,.65,.5,1.1)),
 c('pg-piscina',tit('Porto de|Galinhas','Pernambuco'),3.7,(.35,.5,1.02,.75,.5,1.05)),c('arraial-cabo',tit('Arraial|do Cabo','Rio de Janeiro, com Cabo Frio e Búzios'),3.9,(.2,.5,1.05,.6,.5,1.1)),
 c('vitoria',tit('Vitória e|Vila Velha','Espírito Santo'),3.7,UP),c('chapada-mirante',tit('Chapada|Diamantina','Bahia'),3.7,IN),c('chapada-tarde',tit('Olha esse|fim de tarde','Ainda na Chapada',None,112),3.5,LR),
 c('maceio-pajucara',tit('Maceió','Alagoas'),3.7,RL),c('maceio-banco',tit('Mar dos|dois lados','Também em Maceió'),3.5,IN),
 c('maceio-guarda-sol',tit('E tem mais','Caldas Novas, Beach Park e Aracaju.'),4.4,OUT),
 c('pg-jangadas',tit('Qual vai ser|o seu?','Comente aqui. As datas ainda serão definidas.'),5,UP),fim()])
V[7]=('como_reservar','Como reservar',[
 c('casal-van',tit('Quer viajar|com a gente?','É mais simples do que arrumar a mala.',None,116),5,(.0,.5,1.02,.35,.5,1.08)),
 c('maceio-coqueiro',passo(1,'Escolha|a viagem','A agenda de 2027 já está aberta.'),4.8,UP),
 c('arraial-praia',lista('Agenda 2027',[dia('21/02','Praia do Saco + Lagoa','R$ 175, ou R$ 300 a dupla'),dia('11/03','Xingó + Piranhas','4 dias, R$ 650'),dia('29/04','Porto Seguro + Arraial','4 dias, R$ 799')]),7.4,IN,'t'),
 c('selfie',passo(2,'Chame no|WhatsApp','(71) 98112-7676'),4.8,(.3,.4,1.0,.45,.4,1.1)),
 c('por_do_sol',chat('Oi! Quero ir para Porto Seguro 😍',1,.3)+chat('Que bom! São 4 dias, de 29/04 a 02/05, por R$ 799 por pessoa. Quantas pessoas vão?',0,1.5)+chat('Duas! Eu e minha mãe',1,3.0)+chat('Perfeito! Vou te passar como garantir as vagas ✈️',0,4.2)+el('<div style="font:500 30px I">Conversa ilustrativa</div>',4.6,'margin:26px auto 0'),8.4,LR,'t'),
 c('casal-mar',passo(3,'Garanta|a sua vaga','No Xingó, você reserva com R$ 50.'),5,IN),
 c('mala-aberta',passo(4,'Arrume|a mala','Os dias até o embarque também são gostosos.'),4.8,LR),
 c('onibus-dentro',tit('E embarque','Guia local e coordenador vão com o grupo.',None,124),4.8,UP),
 c('pelourinho-moca',tit('Ficou com|dúvida?','Fale direto com o guia.')+zap('Dúvidas sobre a viagem',.9,'(71) 99101-2641'),5.6,UP,'t'),
 c('volei',tit('Agora é|com você')+zap('Reservas pelo WhatsApp',.9),5,(.35,.5,1.0,.65,.5,1.06),'t'),fim()])
V[8]=('a_fama','A Fama Turismo',[
 c('pg-coqueiro',tit('Toda viagem|começa antes',''),5,IN),
 c('maos-sol',tit('Começa num|“bora?”',''),4.8,UP),
 c('casal-van',tit('Num convite|sem pensar muito','',None,96),4.8,(.0,.5,1.02,.3,.5,1.1)),
 c('mala-moca',tit('Na mala aberta|em cima da cama','',None,100),4.8,DN),
 c('onibus-janela',tit('Na janela|do ônibus','quando ainda está escuro.'),5,LR),
 c('trio-areia',tit('Aí a estrada|vira praia',''),4.8,DN),
 c('xcan',tit('Vira cânion',''),4.4,(.4,.5,1.0,.75,.5,1.12)),
 c('pelourinho',tit('Vira ladeira,|cor e música',''),4.6,(.75,.5,1.02,.4,.5,1.05)),
 c('familia-maos',tit('E a companhia|vira história','',None,108),4.8,(.35,.5,1.02,.65,.5,1.05)),
 c('amigos-por-do-sol',tit('A gente cuida|do caminho','Você cuida das lembranças.',None,108),5,RL),
 c('por_do_sol',tit('Fama Turismo','Excursões saindo de Salvador.',None,118),4.8,LR),fim()])
ILUS={3}
if __name__=='__main__':
    os.makedirs(AQ+'/build',exist_ok=True);J=[]
    css=f'<!doctype html><meta charset="utf-8"><style>:root{{--h:1920px}}{BASE}html,body{{background:transparent!important}}.p{{position:absolute;left:60px;width:960px;bottom:470px}}.p.m{{bottom:auto;top:50%;transform:translateY(-50%)}}.el .card{{left:auto;box-shadow:none}}</style>'
    for n,(arq,nome,cs) in V.items():
        k=60/sum(x['dur'] for x in cs)
        for i,x in enumerate(cs):
            x['dur']=round(x['dur']*k,3);h=x.pop('html');b=f'{AQ}/build/v{n}_{i:02d}';open(b+'.html','w').write(css+f'<div class="p {"m" if not x["foto"] else ""}">{h}</div>');x['base']=b
        J.append(dict(n=n,arq=arq,cenas=cs,ilus=n in ILUS))
    open(AQ+'/build/fixos.html','w').write(css+f'<img id="logo" src="{LOGO}" style="position:absolute;left:60px;top:212px;height:104px"><svg id="av" style="position:absolute;left:400px;top:600px" width="160" height="160" viewBox="-40 -40 80 80"><path d="{AV}" fill="{C}"/></svg><div id="ilus" style="position:absolute;left:60px;top:1560px;font:500 28px I;text-shadow:0 1px 6px #000a">Fotos ilustrativas</div>')
    json.dump(J,open(AQ+'/build/videos.json','w'));print([(j['n'],len(j['cenas'])) for j in J])
