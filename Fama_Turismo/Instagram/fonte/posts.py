"""Conteúdo de todos os posts. Para mudar preço, data ou foto, edite aqui e rode: python3 posts.py && node render.js build/trabalhos.json"""
import os,json,sys
from modelos import *
import modelos as Md
Md.CRED.update(json.load(open(A+'/creditos_na_arte.json')) if os.path.exists(A+'/creditos_na_arte.json') else {})
OUT=os.path.dirname(A);J=[]
def salva(cam,h,alt=1350):
    b=f'{A}/build/{cam.replace("/","__")}';os.makedirs(A+'/build',exist_ok=True);open(b+'.html','w').write(h);J.append(dict(html=b,out=f'{OUT}/{cam}.jpg',h=alt))
def carrossel(nome,slides):
    n=len(slides)
    for i,s in enumerate(slides):salva(f'02_Carrosseis/{nome}/{i+1:02d}',s(i,n))
tem=lambda f:os.path.exists(f'{A}/fotos/{f}.jpg')
PS=dict(data='<em>29 de abril a 2 de maio</em> de 2027',nome=['Porto Seguro','+ Arraial d’Ajuda'],tipo='Excursão saindo de Salvador',precos=[('por pessoa','799','')],ics=['hospedagem','cafe','onibus','guia','coordenador'])
XI=dict(data='<em>11 a 14 de março</em> de 2027',nome=['Cânions do Xingó','+ Piranhas'],tipo='Excursão saindo de Salvador',precos=[('por pessoa','650','')],ics=['hospedagem','cafe','onibus','guia','coordenador'])
SA=dict(data='<em>21 de fevereiro</em> de 2027, domingo',nome=['Praia do Saco +','Lagoa dos','Tambaquis'],tipo='Bate-volta saindo de Salvador',precos=[('individual','175','')],ics=['onibus','ar_condicionado','translado','guia','pulseira'])
CA=dict(SA,nome=['Praia do Saco','+ Lagoa dos Tambaquis'],precos=[('Individual','175','1 pessoa'),('Casadinha','300','2 pessoas')])
xc,xb='xcan','pir1'
# Fotos ilustrativas: trocar por fotos reais da Praia do Saco assim que os sócios mandarem
s1,s2='litoral-coqueiral','coqueiral-aereo'
VAL=[('porto_seguro',PS,'arraial-praia','ps-casas-cor','50% 40%','40% 60%'),('xingo',XI,xc,xb,'62% 50%','30% 75%'),('praia_do_saco',SA,s1,s2,'50% 60%','50% 60%')]
SELO=dict(porto_seguro='Lançamento',xingo='Reserva com R$ 50',praia_do_saco='Bate-volta')
for n,v,c,b,pc,pb in VAL:
    salva(f'01_Posts_de_valores/{n}',valor(v,c,b,SELO[n],pc=pc,pb=pb))
    salva(f'01_Posts_de_valores/ultimas_vagas/{n}_ultimas_vagas',valor(v,c,b,'Últimas vagas',pc=pc,pb=pb))
    salva(f'04_Stories/{n}',valor(v,c,b,SELO[n],h=1920,pc=pc,pb=pb),1920)
salva('01_Posts_de_valores/praia_do_saco_casadinha',valor(CA,s2,s1,'Vá em dupla e economize R$ 50'))
salva('01_Posts_de_valores/fixar_no_perfil',fixado([(s1,'62% 60%','','21 de fevereiro','Praia do Saco','+ Lagoa dos Tambaquis','175','individual'),(xc,'62% 55%','','11 a 14 de março','Cânions do Xingó','+ Piranhas','650','por pessoa'),('arraial-praia','70% 40%','','29 de abril a 2 de maio','Porto Seguro','+ Arraial d’Ajuda','799','por pessoa')]))
salva('01_Posts_de_valores/agenda_2027',agenda([(s1,'50% 60%','21 de fevereiro','Praia do Saco<br>+ Lagoa','175','individual'),(xc,'62% 55%','11 a 14 de março','Cânions do Xingó<br>+ Piranhas','650','por pessoa'),('arraial-praia','50% 40%','29/04 a 02/05','Porto Seguro<br>+ Arraial','799','por pessoa')]))
carrossel('porto_seguro',[lambda i,n:valor(PS,'arraial-praia','ps-casas-cor','Lançamento',pc='50% 40%',pb='40% 60%',carr=n),
 lambda i,n:lugar('ps-casario','Porto Seguro','Casario colorido e sombra boa no meio da cidade.',i,n,'22% 50%'),
 lambda i,n:lugar('ps-igreja','Centro Histórico','A Cidade Alta, com igreja e casario antigo.',i,n,'50% 60%'),
 lambda i,n:lugar('ps-praia','Praia de Porto Seguro','Mar de água morna e barraca de praia o dia inteiro.',i,n,'12% 50%'),
 lambda i,n:lugar('arraial-aerea','Arraial d’Ajuda','Mar e coqueiral a uma travessia de balsa.',i,n,'50% 100%'),
 lambda i,n:lugar('arraial-rua','Ruas de Arraial','Lojinhas, cores e sombra para passear sem pressa.',i,n,'30% 50%'),
 lambda i,n:lugar('arraial-barco','Mar da Bahia','Vento no rosto e o horizonte inteiro só seu.',i,n,'38% 50%'),
 lambda i,n:roteiro('trancoso-aerea','Roteiro',[('29/04','Embarque','Saída de Salvador rumo a Porto Seguro.'),('30/04','Eco Parque e Arraial','Dia no Eco Parque (ingresso à parte) e visita à igreja de Arraial.'),('01/05','Centro Histórico','Passeio pelo Centro Histórico e por Coroa Vermelha.'),('02/05','Manhã livre e retorno','Volta para Salvador depois do almoço.')],i,n,'50% 30%'),
 lambda i,n:inclui('arraial-coqueiros',[('hospedagem','Hotel com café da manhã'),('onibus','Ônibus de luxo double deck'),('guia','Guia local'),('coordenador','Coordenador de grupo'),('pulseira','Pulseira de identificação')],'ingresso do Eco Parque, almoço, jantar e despesas pessoais.',i,n),
 lambda i,n:final('arraial-entardecer','Bora para<br>Porto Seguro?','R$ 799 por pessoa<br>29 de abril a 2 de maio de 2027',i,n,'85% 50%')])
xs=[lambda i,n:valor(XI,xc,xb,'Reserva com R$ 50',pc='62% 50%',pb='30% 75%',carr=n)]
xs+=[lambda i,n:lugar('xcan','Cânions do Xingó','Paredões vermelhos sobre a água do Velho Chico.',i,n,'62% 50%'),
 lambda i,n:lugar('rio-sao-francisco','Rio São Francisco','Pedra, água calma e silêncio no meio do sertão.',i,n,'12% 50%'),
 lambda i,n:lugar('xcan','Bem de perto','O sol da tarde acende a cor da pedra.',i,n,'100% 40%',1.45),
 lambda i,n:lugar('pir1','Piranhas, Alagoas','Cidade histórica na curva do São Francisco.',i,n,'24% 50%'),
 lambda i,n:lugar('pir1','Casario na beira do rio','Ladeiras e fachadas para andar e fotografar.',i,n,'22% 74%',1.9)]
xs+=[lambda i,n:roteiro('pir1','Roteiro',[('11/03','Embarque','Concentração às 23h na Rodoviária de Salvador.'),('12/03','Cânions do Xingó','Chegada e visita aos cânions do Rio São Francisco.'),('13/03','Piranhas e Cangaço','Centro histórico de Piranhas e Rota do Cangaço.'),('14/03','Retorno','Café da manhã e volta para Salvador.')],i,n,'50% 30%'),
 lambda i,n:inclui(xc,[('hospedagem','Hospedagem em pousada'),('cafe','Café da manhã nos dias 13 e 14'),('onibus','Ônibus semi-leito'),('translado','Transfer para os Cânions e a Rota do Cangaço'),('diversao','Água, suco e um brinde'),('guia','Guia local'),('coordenador','Coordenador e pulseira')],'catamarã, ingressos não citados, almoço, jantar e despesas pessoais.',i,n),
 lambda i,n:final(xb,'Sua vaga<br>por R$ 50','Reserve com R$ 50 por pessoa. Total: R$ 650<br>11 a 14 de março. Até 6 anos: R$ 50',i,n,'70% 50%')]
carrossel('xingo_piranhas',xs[:20])
ss=[lambda i,n:valor(CA,s1,s2,'Bate-volta',carr=n)]
ss+=[lambda i,n:frase('coqueiral-aereo','Um domingo<br>diferente','Mar, coqueiral e lagoa no mesmo dia.',tr=(i,n)),lambda i,n:frase('litoral-coqueiral','Vai e volta<br>no mesmo dia','Sai de Salvador de madrugada e volta à noite.',tr=(i,n))]
ss+=[lambda i,n:roteiro(s1,'Como é o dia',[('Madrugada','Embarque','Saída do Terminal Rodoviário de Salvador.'),('Manhã','Praia do Saco','Banho de mar, caminhada e almoço nas barracas.'),('Tarde','Lagoa dos Tambaquis','Transfer até a lagoa para relaxar.'),('Noite','Retorno','Volta para Salvador.')],i,n),
 lambda i,n:inclui('coqueiral-aereo',[('onibus','Ônibus executivo'),('ar_condicionado','Ar-condicionado'),('translado','Transfer para a praia e para a lagoa'),('guia','Guia local'),('coordenador','Coordenador de grupo'),('pulseira','Pulseira de identificação')],'alimentação, bebidas e despesas pessoais.',i,n),
 lambda i,n:final(s2,'Chama a dupla<br>e vem','Casadinha: R$ 300 para 2 pessoas<br>Individual: R$ 175. Domingo, 21 de fevereiro',i,n)]
carrossel('praia_do_saco',ss)
def dest(nome,capa,sub,ls,f):carrossel(nome,[lambda i,n:breve(capa[0],capa[1],'',i,n,capa[2],sub)]+[lambda i,n,l=l:lugar(l[0],l[1],l[2],i,n,*l[3:]) for l in ls]+[lambda i,n:final(f[0],'Quer ir<br>com a gente?','Ainda sem data. Mande “eu quero”<br>e avisamos você primeiro.',i,n,f[1])])
dest('em_breve_recife_porto_de_galinhas',('pg-piscina','Porto de<br>Galinhas','70% 50%'),'e mais Recife e Praia dos Carneiros',[('pg-jangadas','Porto de Galinhas','Jangadas coloridas e mar transparente.'),('carneiros-igreja','Praia dos Carneiros','A igrejinha entre o coqueiral e o mar.','60% 50%'),('pg-coqueiro','Areia e azul','Piscinas naturais que aparecem na maré baixa.'),('recife-casario','Recife','Fachadas coloridas na beira do rio.','45% 50%'),('pg-aerea','Vista de cima','Quilômetros de praia para escolher seu canto.')],('pg-entardecer','60% 50%'))
dest('em_breve_maceio',('maceio-banco','Maceió','50% 50%'),'Piscinas naturais e mar verde-esmeralda',[('maceio-pajucara','Piscinas de Pajuçara','As jangadas levam você até o meio do mar.','50% 50%'),('maceio-coqueiro','Sombra e água fresca','O escritório ideal para uma segunda-feira.'),('maceio-guarda-sol','Só você e o mar','Guarda-sol, cadeira e mais nada na agenda.'),('maceio-recife','Recifes de coral','O desenho do mar visto lá de cima.','60% 50%'),('maceio-jangadas','Passeio de jangada','A cidade fica ainda mais bonita vista da água.','66% 50%')],('maceio-velas','60% 50%'))
dest('em_breve_chapada_diamantina',('chapada-vale','Chapada<br>Diamantina','50% 50%'),'O coração da Bahia, de cima da pedra',[('chapada-pai-inacio','Morro do Pai Inácio','O pôr do sol mais famoso da Chapada.'),('chapada-mirante','Mirantes','Aquele silêncio que só existe lá em cima.'),('chapada-trilha','Trilhas','Caminhar também faz parte da viagem.','60% 50%'),('chapada-rio','Rios cor de chá','Água escura e limpa entre as pedras.'),('chapada-morro','Paredões','Montanhas para todos os lados.')],('chapada-tarde','50% 50%'))
carrossel('proximos_destinos',[lambda i,n:breve('buzios','Para onde<br>vamos depois?','',i,n,'50% 50%','Passe para o lado e escolha o próximo destino')]+[lambda i,n,l=l:lugar(l[0],l[1],l[2],i,n,*l[3:]) for l in [('prado','Prado e Alcobaça','Bahia. Falésias e praias tranquilas.'),('natal','Natal','Rio Grande do Norte. Dunas e Ponta Negra.','30% 50%'),('pg-piscina','Porto de Galinhas','Pernambuco. Com Recife e Carneiros.','70% 50%'),('arraial-cabo','Arraial do Cabo','Rio de Janeiro. Com Cabo Frio e Búzios.'),('vitoria','Vitória e Vila Velha','Espírito Santo. Praia e Convento da Penha.'),('chapada-vale','Chapada Diamantina','Bahia. Trilhas, grutas e mirantes.'),('maceio-banco','Maceió','Alagoas. Piscinas naturais.')]]+[lambda i,n:final('pipa','Qual vai ser<br>o seu?','E mais: Caldas Novas, Beach Park e Aracaju.<br>Comente qual você quer primeiro.',i,n,'60% 50%')])
for k,(f,a,b,p) in enumerate([('pg-coqueiro','Você precisa<br>pisar aqui','Porto de Galinhas, Pernambuco'),('chapada-mirante','A foto não<br>mostra tudo','Chapada Diamantina, Bahia'),('ps-igreja','Onde o Brasil<br>começou','Porto Seguro, Bahia'),('maceio-guarda-sol','Reunião<br>importante','Maceió, Alagoas'),('arraial-aerea','Marca aquela<br>pessoa','que vive falando “vamos marcar”'),('prado','A experiência<br>começa antes<br>do embarque','')][i]+('50% 50%',) for i in range(6)):
    salva(f'03_Fotos_com_frase/{k+1:02d}',frase(f,a,b,p))
# cada destaque com a sua praia, na cor natural da foto, como nos posts
for n,f,i,p in [('01_destaques','guarda-sol-limpo','destaque','62% 50%'),('02_viagens','maceio-jangadas','aviao','70% 50%'),('03_natureza','coqueiral-aereo','coqueiro','50% 50%'),('04_momentos','por_do_sol','camera','30% 50%'),('05_agenda_2027','maceio-coqueiro','agenda','40% 50%'),('06_como_reservar','chinelo','reservar','50% 50%'),('07_depoimentos','rede','estrela','50% 50%'),('08_duvidas','pg-coqueiro','duvida','50% 50%'),('09_contato','salvador-itapua','zap','72% 50%'),('10_a_fama','prado','simbolo','30% 50%'),('11_porto_seguro','arraial-praia','coqueiro','60% 50%'),('12_xingo',xc,'canion','62% 50%'),('13_praia_do_saco',s1,'onda','50% 50%'),('14_em_breve','pg-aerea','mapa','60% 50%')]:
    salva(f'05_Capas_de_destaque/{n}',destaque(f,i,p),1920)
for m in ('marinho','branco','foto'):salva(f'06_Perfil_e_bio/perfil_{m}',perfil(m),1080)
BIO='🧳 A experiência começa antes do embarque\nVocê faz a mala, a gente organiza a viagem\n✈️ Excursões e bate-volta\n👇 Clique no site e reserve sua vaga'
assert len(BIO)<=150,len(BIO)
salva('06_Perfil_e_bio/previa_do_perfil',previa(BIO,[('01_destaques','Destaques'),('02_viagens','Viagens'),('03_natureza','Natureza'),('04_momentos','Momentos'),('05_agenda_2027','Agenda')],['01_Posts_de_valores/fixar_no_perfil','02_Carrosseis/porto_seguro/01','03_Fotos_com_frase/01','03_Fotos_com_frase/02','02_Carrosseis/xingo_piranhas/01','02_Carrosseis/em_breve_maceio/01','02_Carrosseis/praia_do_saco/01','03_Fotos_com_frase/04','02_Carrosseis/proximos_destinos/01','02_Carrosseis/em_breve_recife_porto_de_galinhas/01','03_Fotos_com_frase/06','02_Carrosseis/em_breve_chapada_diamantina/01']),2760)
json.dump(J,open(A+'/build/trabalhos.json','w'));print(len(J))
