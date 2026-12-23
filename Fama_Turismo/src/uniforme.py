"""Uniforme da Fama Turismo (identidade 08): artes em tamanho real, camisas e prancha para a gráfica.
Rodar: python3 src/uniforme.py && node src/uniforme_render.js"""
import re, json, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = f"{RAIZ}/Identidade_08"; OUT = f"{ID}/07_Uniforme"
MAR, COR, AZU, NEV, BRA = "#142A43", "#E77B59", "#2864A5", "#DCE8F0", "#FFFFFF"
AVIAO = "M29 0C29 -2.8 26.5 -3.6 23 -3.6H8L-7 -23H-13.5L-4 -3.6H-18L-23.5 -11H-28.5L-25.5 0L-28.5 11H-23.5L-18 3.6H-4L-13.5 23H-7L8 3.6H23C26.5 3.6 29 2.8 29 0Z"
_f = {}
def texto(t, tam, x, y, cor, peso="ExtraBold", fonte="PlusJakartaSans", track=-0.03, ancora="inicio"):
    """Texto já convertido em curvas: a gráfica não precisa ter a fonte."""
    f = _f.setdefault(fonte + peso, TTFont(f"{ID}/08_Fontes/{fonte}{peso}.ttf"))
    gs, cm, e = f.getGlyphSet(), f.getBestCmap(), tam / f["head"].unitsPerEm
    n = [cm[ord(c)] for c in t]; larg = sum(gs[g].width * e + track * tam for g in n) - track * tam
    x -= {"inicio": 0, "meio": larg / 2, "fim": larg}[ancora]
    p = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}")
    for g in n:
        gs[g].draw(TransformPen(p, (e, 0, 0, -e, x, y))); x += gs[g].width * e + track * tam
    return f'<path fill="{cor}" d="{p.getCommands()}"/>', larg

def rastro(cor_p, cor_a, w):
    """Rastro pontilhado em círculos (nada de traço tracejado, que algumas gráficas perdem)."""
    def bez(a, b, c, d, t): return tuple((1-t)**3*a[i]+3*(1-t)**2*t*b[i]+3*(1-t)*t*t*c[i]+t**3*d[i] for i in (0, 1))
    pts = [bez((10,140),(180,140),(270,56),(450,56), k/2000) for k in range(2001)] + [bez((450,56),(495,56),(520,46),(530,42), k/800) for k in range(1, 801)]
    c, ac, ant = [pts[0]], 0, pts[0]
    for q in pts[1:]:
        ac += ((q[0]-ant[0])**2 + (q[1]-ant[1])**2) ** .5; ant = q
        if ac >= 18.2: c.append(q); ac = 0
    c = [q for q in c if q[0] < 522]
    return f'<g transform="scale({w/592:.5f})">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.8" fill="{cor_p}"/>' for x, y in c) + f'<path d="{AVIAO}" fill="{cor_a}" transform="translate(562 36) rotate(-14)"/></g>'

_n = 0
def logo(nome, w):
    global _n; _n += 1
    s = open(f"{ID}/01_Logos/SVG/fama_{nome}.svg").read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    s = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", s, flags=re.S).replace("ko1", f"ko{_n}")
    e = w / vb[2]
    return f'<g transform="scale({e:.5f}) translate({-vb[0]} {-vb[1]})">{s}</g>', vb[3] * e

# ---------- artes (unidade = 1 mm) ----------
LOGO_W, COSTAS_W = 90, 280
def costas(cor_t, cor_p, cor_a):
    linhas, tam = ["A experiência", "começa antes", "do embarque"], 10
    tam = COSTAS_W / max(texto(l, 1, 0, 0, "x")[1] for l in linhas)
    lh, g, y = tam * 1.13, "", tam * .98
    for l in linhas: g += texto(l, tam, -tam * .02, y, cor_t)[0]; y += lh
    y0 = y - lh + tam * .30
    return g + f'<g transform="translate(0 {y0:.2f})">{rastro(cor_p, cor_a, COSTAS_W)}</g>', y0 + 145 * COSTAS_W / 592

CORES = {  # nome: tecido, logo do peito, texto, pontos, avião, traço das costuras
    "marinho": (MAR, "vertical_negativa", BRA, COR, COR, "#0C1C2F"),
    "branca": (BRA, "vertical_positiva", MAR, COR, COR, "#C4CFDA"),
    "nevoa": (NEV, "vertical_positiva", MAR, COR, COR, "#B2C4D2"),
    "coral": (COR, "vertical_mono_branca", BRA, BRA, BRA, "#C65C3B"),
}

# ---------- camisa desenhada em escala real (corpo com 54 cm de largura, tamanho G) ----------
CORPO = "M-92 6C-140 22 -190 36 -232 52C-262 66 -276 92 -292 128L-362 276C-364 282 -362 286 -357 289L-282 322C-277 324 -273 322 -271 317L-256 262C-258 420 -262 590 -264 742C-264 748 -261 751 -255 752C-90 762 90 762 255 752C261 751 264 748 264 742C262 590 258 420 256 262L271 317C273 322 277 324 282 322L357 289C362 286 364 282 362 276L292 128C276 92 262 66 232 52C190 36 140 22 92 6"
def camisa(cor, verso):
    global _n; _n += 1; k = f"c{_n}"
    tec, lg, ct, cp, ca, cost = CORES[cor]
    gola = "C58 24 -58 24 -92 6Z" if verso else "C70 92 -70 92 -92 6Z"
    escuro = cor in ("marinho",)
    s_op, l_op = (.34, .05) if escuro else ((.13, .14) if cor == 'coral' else (.11, .5))
    dobras = ["M-250 262C-214 310 -190 350 -186 420", "M250 262C214 310 190 350 186 420", "M-258 560C-200 590 -150 660 -140 756", "M258 540C206 590 168 660 160 756",
              "M-234 60C-226 120 -236 200 -256 262", "M234 60C226 120 236 200 256 262", "M-40 640C-30 690 -36 730 -30 756", "M66 610C58 670 70 720 64 756"]
    luz = ["M-222 330C-196 420 -206 560 -222 700", "M214 330C190 440 196 580 214 720", "M-318 180C-310 220 -316 262 -324 296", "M318 180C310 220 316 262 324 296"]
    arte, h = costas(ct, cp, ca) if verso else (None, 0)
    marca = f'<g transform="translate({-COSTAS_W/2} 112)">{arte}</g>' if verso else f'<g transform="translate(72 132)">{logo(lg, LOGO_W)[0]}</g>'
    if verso:
        g = f'<path d="M-92 6C-58 24 58 24 92 6L80 -4C48 10 -48 10 -80 -4Z" fill="{tec}"/><path d="M-92 6C-58 24 58 24 92 6" fill="none" stroke="{cost}" stroke-width="1.6"/><path d="M-80 -4C-48 10 48 10 80 -4" fill="none" stroke="{cost}" stroke-width="1.2"/>'
        dentro = ""
    else:
        dentro = f'<path d="M-92 6C-58 -10 58 -10 92 6C70 92 -70 92 -92 6Z" fill="{tec}"/><path d="M-92 6C-58 -10 58 -10 92 6C70 92 -70 92 -92 6Z" fill="#000" opacity="{.42 if escuro else .16}"/>'
        g = f'<path d="M-92 6C-70 92 70 92 92 6L106 11C82 116 -82 116 -106 11Z" fill="{tec}"/><path d="M-106 11C-82 116 82 116 106 11M-92 6C-70 92 70 92 92 6" fill="none" stroke="{cost}" stroke-width="1.6"/>'
    return f'''<g><defs><clipPath id="{k}"><path d="{CORPO}{gola}"/></clipPath>
<filter id="{k}b" filterUnits="userSpaceOnUse" x="-420" y="-60" width="840" height="900"><feGaussianBlur stdDeviation="20"/></filter><filter id="{k}s" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="16"/></filter></defs>
<path d="{CORPO}{gola}" transform="translate(0 20)" fill="#0B1827" opacity=".28" filter="url(#{k}s)"/>
{dentro}<path d="{CORPO}{gola}" fill="{tec}"/>{marca}
<g clip-path="url(#{k})">
<g filter="url(#{k}b)" fill="none" stroke-linecap="round"><g stroke="#000" stroke-width="26" opacity="{s_op}">{"".join(f'<path d="{d}"/>' for d in dobras)}</g><g stroke="#fff" stroke-width="34" opacity="{l_op}">{"".join(f'<path d="{d}"/>' for d in luz)}</g></g></g>
<g fill="none" stroke="{cost}" stroke-width="1.5"><path d="M-232 52C-222 120 -236 200 -256 262M232 52C222 120 236 200 256 262"/><path d="M-354 270L-275 305M354 270L275 305M-262 736C-90 746 90 746 262 736" stroke-dasharray="5 3"/></g>
{g}<path d="{CORPO}" fill="none" stroke="{cost}" stroke-width="1.4"/></g>'''

def svg(w, h, corpo, vb=None, un="mm"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}{un}" height="{h}{un}" viewBox="{vb or f"0 0 {w} {h}"}">{corpo}</svg>'

if __name__ == "__main__":
    for d in ("Arte_grafica", "Mockups"): os.makedirs(f"{OUT}/{d}", exist_ok=True)
    jobs = []
    def salva(nome, s, w, h, png=None, pdf=True):
        open(f"{OUT}/{nome}.svg", "w").write(s); jobs.append({"nome": nome, "w": w, "h": h, "png": png, "pdf": pdf})
    # artes para impressão, fundo transparente, tamanho final em mm
    for cor, (tec, lg, ct, cp, ca, _) in CORES.items():
        if cor == "nevoa": continue
        nome = {"marinho": "camisa_marinho", "branca": "camisa_branca_ou_nevoa", "coral": "camisa_coral"}[cor]
        l, h = logo(lg, LOGO_W); h = round(h, 1); salva(f"Arte_grafica/peito_90mm_{nome}", svg(LOGO_W, h, l), LOGO_W, h, 12)
        c, h = costas(ct, cp, ca); h = round(h + 2, 1); salva(f"Arte_grafica/costas_280mm_{nome}", svg(COSTAS_W, h, c), COSTAS_W, h, 12)
    # mockups
    for cor in CORES:
        fundo = NEV if cor != "nevoa" else BRA
        s = svg(1600, 1000, f'<rect width="1600" height="1000" fill="{fundo}"/><g transform="translate(415 118)">{camisa(cor, 0)}</g><g transform="translate(1185 118)">{camisa(cor, 1)}</g>', un="px")
        salva(f"Mockups/camisa_{cor}", s, 1600, 1000, 2, False)
    # prancha A3 para a gráfica (420 x 297 mm)
    T = lambda t, tam, x, y, c=MAR, p="SemiBold", f="Inter", a="inicio", k=0: texto(t, tam, x, y, c, p, f, k, a)[0]
    e = .162
    b = f'<rect width="420" height="297" fill="#fff"/>'
    l, _ = logo("horizontal_positiva", 44); b += f'<g transform="translate(16 13)">{l}</g>'
    b += T("Camisa da equipe", 11, 404, 26, p="ExtraBold", f="PlusJakartaSans", a="fim", k=-.03)
    b += f'<rect x="16" y="44" width="250" height="196" rx="6" fill="{NEV}"/>'
    b += f'<g transform="translate(79.5 74) scale({e})">{camisa("marinho",0)}</g><g transform="translate(202.5 74) scale({e})">{camisa("marinho",1)}</g>'

    b += T("Frente: logo no peito, lado do coração", 4.2, 79.5, 222, a="meio") + T("Costas: lema da marca", 4.2, 202.5, 222, a="meio")
    x = 280
    b += T("Medidas", 6.5, x, 51, p="ExtraBold", f="PlusJakartaSans", k=-.02)
    _, hl = logo("vertical_positiva", LOGO_W); hc = costas(MAR, COR, COR)[1]
    cm = lambda v: f"{v/10:.1f}".replace(".", ",").replace(",0", "")
    for k, (t, d) in enumerate([("Peito", f"{cm(LOGO_W)} x {cm(hl)} cm. Topo a 7 cm abaixo da costura do ombro."), ("Costas", f"{cm(COSTAS_W)} x {cm(hc)} cm, no centro. Topo a 11 cm da gola."), ("Tamanhos P e infantil", "Reduza a arte das costas para 24 cm."), ("Tamanhos XG em diante", "Mantenha 28 cm nas costas e 9 cm no peito.")]):
        b += T(t, 4, x, 61 + k*13, p="Bold") + T(d, 3.7, x, 66.5 + k*13, "#4A5A6A", p="Medium")
    b += T("Cores de impressão", 6.5, x, 121, p="ExtraBold", f="PlusJakartaSans", k=-.02)
    for k, (n, c, o) in enumerate([("Marinho", MAR, "RGB 20 42 67"), ("Coral", COR, "RGB 231 123 89"), ("Azul", AZU, "RGB 40 100 165"), ("Névoa", NEV, "RGB 220 232 240")]):
        xx, yy = x + (k % 2) * 62, 127 + (k // 2) * 19
        b += f'<rect x="{xx}" y="{yy}" width="13" height="13" rx="3" fill="{c}"/>' + T(f"{n} {c}", 3.6, xx+16, yy+5.4, p="Bold") + T(o, 3.4, xx+16, yy+10.4, "#4A5A6A", p="Medium")
    b += T("Técnica", 6.5, x, 177, p="ExtraBold", f="PlusJakartaSans", k=-.02)
    for k, t in enumerate(["DTF ou silk. O avião e os pontos do logo são pequenos:", "peça um teste no peito antes de produzir tudo.", "No bordado, use só o peito, na versão de uma cor.", "Peça prova de cor: a tela muda o tom do coral.", "Artes em curvas: não precisa instalar fonte."]):
        b += T(t, 3.7, x, 185 + k*6, "#4A5A6A", p="Medium")
    b += T("Outras cores de tecido", 6.5, x, 226, p="ExtraBold", f="PlusJakartaSans", k=-.02)
    b += f'<rect x="{x}" y="232" width="124" height="52" rx="5" fill="#C9D9E5"/>'
    for k, c in enumerate(("branca", "nevoa", "coral")): b += f'<g transform="translate({x+21+k*41} 237) scale(.054)">{camisa(c,1)}</g>'
    b += T("Arquivos desta pasta: Arte_grafica (PDF e SVG em tamanho real, PNG com fundo transparente). Lema: “A experiência começa antes do embarque”.", 3.7, 16, 256, "#4A5A6A", p="Medium")
    b += T("Fama Turismo Negócios e Eventos Ltda · Desenvolvido por Daniel Passos · Estúdio Digital", 3.7, 16, 263, "#4A5A6A", p="Medium")
    salva("Prancha_Uniforme_A3", svg(420, 297, b), 420, 297, 5)
    json.dump(jobs, open(f"{RAIZ}/src/build/uniforme.json", "w"))
    print(len(jobs), "arquivos; logo", round(hl, 1), "costas", round(hc, 1))
