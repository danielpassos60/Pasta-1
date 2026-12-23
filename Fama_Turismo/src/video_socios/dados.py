"""Junta os tempos da voz e as legendas em build/dados.js"""
import json,re
W=json.load(open('build/fim.json'));V=json.load(open('build/partes.json'));P=V['partes']
W=[[a,b,t.strip()] for a,b,t in W if t.strip()]
J=[]                                            # junta "e" + "-mail" e afins
for a,b,t in W:
    if t.startswith('-') and J:J[-1]=[J[-1][0],b,J[-1][2]+t]
    else:J.append([a,b,t])
for x in J:
    if x[2]=='10':x[2]='dez'
    if x[2]=='4':x[2]='quatro'
def parte(t):
    r=P[0]['nome']
    for p in P:
        if t>=p['ini']-.2:r=p['nome']
    return r
FIX=[(r'O site do WhatsApp|o site do WhatsApp','o site e o WhatsApp'),(r'chat EPT\.?|chat GPT\.?','ChatGPT.'),(r'Fama Turismo Oficial, pronto para abrir no BR\.','famaturismooficial.com.br'),(r'usam o e-mail','usem o e-mail'),(r'\bPra\b','Para'),(r'\bpra\b','para'),(r'vídeo para','vídeo para'),(r'Do Mercado','do Mercado'),(r'no Google Drive Na','no Google Drive, na'),(r'Turismo Organizados por Assunto','Turismo, organizados por assunto.'),(r'guias dos sócios Que explica','guias dos sócios, que explicam'),(r'site E qualquer','site. E qualquer'),(r'disposição Mas','disposição. Mas'),(r'configurar O site','configurar o site'),(r'Certinho Mas','certinho. Mas'),(r'projeto Precisa','projeto, precisa'),(r'pedir Na mensagem','pedi na mensagem'),(r'destaque Antes','destaque. Antes'),(r'viagem que vocês podem utilizar\b','viagem que vocês podem utilizar.'),(r'cordão Também','cordão. Também'),(r'final Obviamente','final. Obviamente'),(r'com\.br Ele','com.br. Ele'),(r'projeto Precisa','projeto, precisa'),(r'grupo A próxima','grupo. A próxima'),(r'basicamente Ativar','basicamente ativar'),(r'viagem\. no mapa de assentos\. Dá','viagem. No mapa de assentos, dá'),(r'imprimir a gráfica','imprimir, a gráfica'),(r'também está os guias dos sócios, que explicam','também está o guia dos sócios, que explica'),(r'preço, escolhe','preço, escolhe'),(r'passo$','passo.'),(r'fica em destaque','ficam em destaque'),(r'também tem com legendas','também têm legendas'),(r'acima no grupo$','acima, no grupo.')]
SOCIO=next(b[2].strip('.,') for a,b in zip(J,J[1:]) if a[2]=='tempo')
LEG=[]
for p in P:
    ws=[w for w in J if parte((w[0]+w[1])/2)==p['nome']]
    # texto corrigido, com o tempo de cada palavra redistribuído
    s=' '.join(w[2] for w in ws);print(p['nome'],'|',s)
    for a,b in FIX:s=re.sub(a,b,s)
    # cada palavra corrigida pega o tempo da palavra original alinhada
    import difflib
    n=s.split();o=[w[2] for w in ws];m=difflib.SequenceMatcher(None,[x.lower().strip('.,') for x in o],[x.lower().strip('.,') for x in n],False);T=[None]*len(n)
    for op,i1,i2,j1,j2 in m.get_opcodes():
        for j in range(j1,j2):
            i=i1+(j-j1) if op=='equal' else min(i2-1,i1+int((j-j1)*(i2-i1)/max(1,j2-j1))) if i2>i1 else max(0,i1-1)
            T[j]=[ws[i][0],ws[i][1] if op=='equal' else ws[max(i,i2-1) if j==j2-1 else i][1]]
    g=[]
    def fecha():
        if g:LEG.append([T[g[0]][0]-.06,T[g[-1]][1]+.1,' '.join(n[k] for k in g)]);g.clear()
    for k,x in enumerate(n):
        if g and (len(' '.join(n[q] for q in g)+' '+x)>35 or T[k][0]-T[g[-1]][1]>.7):fecha()
        g.append(k)
        if (x[-1] in '.?') or (x[-1]==',' and len(' '.join(n[q] for q in g))>22):fecha()
    fecha()
for a,b in zip(LEG,LEG[1:]):
    if b[0]-a[1]<.35:a[1]=b[0]
LEG=[[round(a,2),round(b,2),t] for a,b,t in LEG]
open('build/dados.js','w').write('const SOCIO=%s,DUR=%s,PARTES=%s,PAL=%s,LEG=%s;'%(json.dumps(SOCIO,ensure_ascii=False),V['dur'],json.dumps(P),json.dumps(J,ensure_ascii=False),json.dumps(LEG,ensure_ascii=False)))
print(V['dur'],len(LEG));[print(*l) for l in LEG]
