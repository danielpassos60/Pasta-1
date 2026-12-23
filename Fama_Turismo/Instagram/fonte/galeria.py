"""Gera a galeria (index.html) com todas as artes e legendas. Uso: python3 galeria.py PASTA_DE_SAIDA"""
import sys,os,re,json,shutil,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=sys.argv[1]
T=open(R+'/Bio_e_legendas.txt',encoding='utf-8').read()
L=dict(re.findall(r'\n\[([^\]]+)\]\n(.*?)(?=\n\n\[|\Z)',T,re.S));BIO=re.search(r'Biografia:\n(.*?)\n\n',T,re.S)[1]
def cap(k):
    r=[v.strip() for t,v in L.items() if t.startswith(k)];assert r,k;return r[0]
def arq(p):
    r=sorted(os.path.relpath(f,R) for f in glob.glob(f'{R}/{p}'));assert r,p
    for f in r:
        d=f'{O}/{f}';os.makedirs(os.path.dirname(d),exist_ok=True);shutil.copy(f'{R}/{f}',d)
    return r
C='02_Carrosseis/';V='01_Posts_de_valores/'
S=[('perfil','Perfil e bio','Escolha uma foto de perfil. A marinho é a que indico.',[('Fotos de perfil',arq('06_Perfil_e_bio/perfil_*.jpg')[::-1],None),('Prévia do perfil montado',arq('06_Perfil_e_bio/previa*.jpg'),BIO)]),
('valores','Posts de valores','Preço, data e o que está incluso.',[('Porto Seguro',arq(V+'porto_seguro.jpg'),cap('Porto')),('Xingó e Piranhas',arq(V+'xingo.jpg'),cap('Xing')),('Praia do Saco: individual e casadinha',arq(V+'praia*.jpg'),cap('Praia do Saco')),('Agenda 2027',arq(V+'agenda*.jpg'),cap('Agenda')),('Últimas vagas: use só quando for verdade',arq(V+'ultimas_vagas/*.jpg'),None)]),
('carrosseis','Carrosséis','Poste as fotos na ordem em que aparecem.',[(n,arq(C+p+'/*.jpg'),cap(k)) for n,p,k in [('Porto Seguro','porto_seguro','Porto'),('Xingó e Piranhas','xingo_piranhas','Xing'),('Praia do Saco','praia_do_saco','Praia do Saco'),('Próximos destinos','proximos_destinos','Próximos'),('Recife e Porto de Galinhas','em_breve_recife_porto_de_galinhas','Recife'),('Maceió','em_breve_maceio','Maceió'),('Chapada Diamantina','em_breve_chapada_diamantina','Chapada')]]),
('frases','Fotos com frase','Para intercalar com os posts de valores.',[(f'Frase {i}',arq(f'03_Fotos_com_frase/0{i}.jpg'),cap(f'Frase 0{i}')) for i in range(1,7)]),
('stories','Stories e destaques','Capas para os círculos do perfil.',[('Stories de venda',arq('04_Stories/*.jpg'),None),('Capas de destaque',arq('05_Capas_de_destaque/*.jpg'),None)])]
H='''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Instagram da Fama Turismo</title>
<meta name="claude:search" content="Galeria com as artes de Instagram da Fama Turismo: posts de valores, carrosséis de fotos, stories, capas de destaque, fotos de perfil, biografia e legendas prontas para copiar.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Plus+Jakarta+Sans:wght@800&display=swap">
<style>:root{color-scheme:light dark;--bg:light-dark(#fff,#0d1b2b);--ink:light-dark(#142A43,#eef4f9);--sub:light-dark(#4d5965,#b4c2d0);--ln:light-dark(#DCE8F0,#284058)}:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,sans-serif;overflow-x:clip}html{scroll-padding-top:70px}
h1,h2,h3{font-family:"Plus Jakarta Sans",sans-serif;line-height:1.1;letter-spacing:-.02em;margin:0;text-wrap:balance}
header{background:linear-gradient(#0B1B2D99,#0B1B2D22 45%,#0B1B2Ddd),url(02_Carrosseis/xingo_piranhas/02.jpg) center 40%/max(1100px,100%);color:#fff;min-height:400px;padding:48px 20px;display:flex;align-items:end}header div{max-width:1160px;margin:auto auto 0;width:100%}h1{font-size:clamp(34px,7vw,52px)}header p{max-width:56ch;margin:12px 0 0}
nav{position:sticky;top:0;z-index:2;background:#142A43;overflow-x:auto;display:flex;gap:4px;padding:8px 16px}nav a{color:#fff;text-decoration:none;font-weight:600;padding:10px 14px;white-space:nowrap;border-radius:8px;flex:none}nav a:hover{background:#ffffff22}
section{max-width:1200px;margin:auto;padding:52px 20px 8px}h2{font-size:32px}section>p{color:var(--sub);margin:8px 0 0}article{padding:28px 0;border-bottom:1px solid var(--ln)}h3{font-size:20px;margin-bottom:14px}
.t{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:10px}.t img{height:min(430px,96vw);width:auto;flex:none;scroll-snap-align:start;border-radius:10px;background:var(--ln)}
.t img[src*=previa]{height:auto;width:min(420px,100%)}pre{font:inherit;white-space:pre-wrap;overflow-wrap:anywhere;margin:14px 0 12px;max-width:66ch}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(300px,100%),1fr));gap:12px 28px}.g article{display:flex;flex-direction:column}.g video{width:100%;height:auto;border-radius:10px;background:#142A43}.g img{width:100%;height:auto;border-radius:10px;background:var(--ln)}.g pre{font-size:15px;flex:1}.g button{align-self:start}button{font:600 16px Inter,sans-serif;min-height:44px;padding:0 20px;border:0;border-radius:10px;background:#E77B59;color:#142A43;cursor:pointer}:focus-visible{outline:3px solid #E77B59;outline-offset:2px}button:focus-visible{outline-color:var(--ink)}</style></head><body>
<header><div><h1>Instagram da Fama Turismo</h1><p>Para salvar no celular, segure o dedo na imagem. No computador, clique com o botão direito. Copie a legenda no botão de cada post.</p></div></header>
<nav aria-label="Seções">'''
H+=''.join(f'<a href="#{i}">{n}</a>' for i,n in [(x[0],x[1]) for x in S]+[('variados','40 posts variados'),('vendas','10 posts de vendas'),('videos','8 vídeos')])+'</nav><main>'
for i,n,d,A in S:
    H+=f'<section id="{i}"><h2>{n}</h2><p>{d}</p>'
    for t,F,c in A:
        im=''.join(f'<img loading="lazy" src="{f}" width="1080" height="{2760 if "previa" in f else 1080 if "perfil_" in f else 1920 if f[:2] in ("04","05") else 1350}" alt="{t}, imagem {k+1}">' for k,f in enumerate(F))
        H+=f'<article><h3>{t}</h3><div class="t" tabindex="0" role="group" aria-label="{t}">{im}</div>'+(f'<pre>{c}</pre><button>Copiar {"bio" if i=="perfil" else "legenda"}</button>' if c else '')+'</article>'
    H+='</section>'
K=open(R+'/07_Posts_do_contrato/Legendas.txt',encoding='utf-8').read()
for i,n,d,p in (('variados','40 posts variados','Dicas, enquetes, lugares, frases e datas. Os que têm data no título só entram naquele dia.','1_Variados'),('vendas','10 posts de vendas','Com preço, data e WhatsApp para reservar.','2_Vendas')):
    H+=f'<section id="{i}"><h2>{n}</h2><p>{d}</p><div class="g">'
    for k,f in enumerate(arq(f'07_Posts_do_contrato/{p}/*.jpg'),1):
        t,c=re.search(rf'\n\[{p[2:]} {k:02d} · ([^\]]+)\]\n(.*?)(?=\n\n\[|\n\n===|\Z)',K,re.S).groups()
        H+=f'<article><h3>{k:02d} · {t}</h3><img loading="lazy" src="{f}" width="1080" height="1350" alt="Post {k:02d}, {t}"><pre>{c.strip()}</pre><button>Copiar legenda</button></article>'
    H+='</div></section>'
VD=os.path.dirname(R)+'/Videos_Instagram';os.makedirs(O+'/08_Videos',exist_ok=True)
H+='<section id="videos"><h2>8 vídeos de 60 segundos</h2><p>Prontos para Reels, sem música. Para salvar, toque nos três pontinhos do vídeo e escolha baixar.</p><div class="g">'
for f in sorted(glob.glob(VD+'/[1-8]_*.mp4')):
    b=os.path.basename(f)[:-4];shutil.copy(f,O+'/08_Videos/');shutil.copy(f'{VD}/Capas/{b}.jpg',O+'/08_Videos/')
    t,c=re.search(rf'\n\[({b[0]} · [^\]]+)\]\n(.*?)(?=\n\n\[|\Z)',open(VD+'/Legendas_videos.txt',encoding='utf-8').read(),re.S).groups()
    H+=f'<article><h3>{t}</h3><video controls playsinline preload="none" poster="08_Videos/{b}.jpg" src="08_Videos/{b}.mp4" width="1080" height="1920" aria-label="Vídeo {t}"></video><pre>{c.strip()}</pre><button>Copiar legenda</button></article>'
H+='</div></section>'
H+='''</main><div style="height:60px"></div><script>{for(const b of document.querySelectorAll('button')){const t=b.textContent,p=b.previousElementSibling;b.onclick=async()=>{try{await navigator.clipboard.writeText(p.textContent);b.textContent='Copiado'}catch(e){getSelection().selectAllChildren(p);b.textContent='Texto selecionado: copie'}setTimeout(()=>b.textContent=t,2000)}}}</script></body></html>'''
open(O+'/index.html','w',encoding='utf-8').write(H);print(json.dumps([dict(**{'as':os.path.relpath(f,O),'path':f}) for f in sorted(glob.glob(O+'/**/*.*',recursive=True))]))
