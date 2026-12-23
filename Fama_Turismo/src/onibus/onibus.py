# Plotagem do ônibus. Desenha os 4 lados em mm reais, confere colisões e gera SVG/PDF/PNG e a prancha.
# Uso: python3 onibus.py  (depois render.js é chamado sozinho)
import re, json, subprocess, os, base64
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
A = os.path.dirname(os.path.abspath(__file__)); K = os.path.normpath(A + '/../../Identidade_08'); OUT = K + '/05_Plotagem_Onibus'; B = A + '/build'
os.makedirs(B, exist_ok=True)
MAR, COR, AZU, NEV, CIN = '#142A43', '#E77B59', '#2864A5', '#DCE8F0', '#66717D'
SITE, ZAP = 'famaturismooficial.com.br', '71 98112-7676'
AVIAO = 'M29 0C29 -2.8 26.5 -3.6 23 -3.6H8L-7 -23H-13.5L-4 -3.6H-18L-23.5 -11H-28.5L-25.5 0L-28.5 11H-23.5L-18 3.6H-4L-13.5 23H-7L8 3.6H23C26.5 3.6 29 2.8 29 0Z'
F = {n: TTFont(f'{K}/08_Fontes/PlusJakartaSans{n}.ttf') for n in ('Bold', 'ExtraBold', 'SemiBold')}

class Lado:
    def __init__(s, nome, w, obst, borda): s.nome, s.w, s.obst, s.borda, s.arte, s.caixas = nome, w, obst, borda, [], []
    def add(s, x): s.arte.append(x)
    def caixa(s, nome, x0, y0, x1, y1): s.caixas.append((nome, x0, y0, x1, y1))
    def texto(s, t, x, y, corpo, cor, peso='Bold', ancora='start', esp=0, nome=None):
        f = F[peso]; gs, cm, hm = f.getGlyphSet(), f.getBestCmap(), f['hmtx']; e = corpo / f['head'].unitsPerEm
        larg = sum(hm[cm[ord(c)]][0] * e + esp for c in t) - esp
        x0 = x - (larg if ancora == 'end' else larg / 2 if ancora == 'middle' else 0); cx = x0; d = ''
        for c in t:
            g = cm[ord(c)]; p = SVGPathPen(gs, ntos=lambda v: f'{v:.1f}'); gs[g].draw(TransformPen(p, (e, 0, 0, -e, cx, y))); d += p.getCommands(); cx += hm[g][0] * e + esp
        s.add(f'<path d="{d}" fill="{cor}"/>'); desce = .22 if re.search('[gjpqyç]', t) else .02
        s.caixa(nome or t, x0, y - corpo * .74, x0 + larg, y + corpo * desce); return x0, x0 + larg
    def logo(s, arq, x, y, h, centro=False):
        t = open(f'{K}/01_Logos/SVG/{arq}.svg').read(); vx, vy, vw, vh = map(float, re.search(r'viewBox="([^"]+)"', t)[1].split()); e = h / vh
        if centro: x -= vw * e / 2
        s.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({e:.5f}) translate({-vx} {-vy})">{re.search(r"<svg[^>]*>(.*)</svg>", t, re.S)[1]}</g>')
        s.caixa('logo', x, y, x + vw * e, y + h); return x + vw * e
    def aviao(s, x, y, ang, e, esq=False, cor=COR):
        s.add(f'<path d="{AVIAO}" fill="{cor}" transform="translate({x} {y}) scale({-1 if esq else 1} 1) rotate({ang}) scale({e})"/>'); s.caixa('avião', x - 26 * e, y - 21 * e, x + 26 * e, y + 21 * e)
    def confere(s):
        r = []
        for i, (n, a, b, c, d) in enumerate(s.caixas):
            bx = s.borda
            if a < bx[0] or b < bx[1] or c > bx[2] or d > bx[3]: r.append(f'{n} sai da lataria')
            for (o, k) in s.obst:
                if k[0] == 'c': dx, dy = max(a - k[1], 0, k[1] - c), max(b - k[2], 0, k[2] - d); bate = dx * dx + dy * dy < k[3] ** 2
                else: bate = a < k[3] and c > k[1] and b < k[4] and d > k[2]
                if bate: r.append(f'{n} bate em {o}')
            for (m, a2, b2, c2, d2) in s.caixas[i + 1:]:
                if a < c2 and c > a2 and b < d2 and d > b2: r.append(f'{n} encosta em {m}')
        print(s.nome, 'OK' if not r else r); return not r

def zap(x, y, h, cor):  # balão com telefone, desenhado em 24x24
    return f'<g transform="translate({x} {y}) scale({h/24})" fill="{cor}"><path d="M12 1.6A10.4 10.4 0 0 0 3 17.2L1.6 22.4 7 21A10.4 10.4 0 1 0 12 1.6Zm0 2.1a8.3 8.3 0 1 1-4.5 15.3l-.4-.3-3 .8.8-2.9-.3-.5A8.3 8.3 0 0 1 12 3.7Z"/><path d="M8.6 7.2c-.3-.5-.5-.5-.8-.5-.6 0-1.8.9-1.8 2.500 0 1.5 1.1 3 2.100 4.200 1.500 1.800 3.500 3.300 6 3.500 1.500 0 2.700-.9 2.900-2 .1-.6 0-.8-.3-1l-2-1c-.3-.1-.5-.1-.7.2l-.9 1.100c-.2.200-.4.200-.7.100-1.500-.7-2.700-1.700-3.500-3.100-.2-.3-.1-.5.1-.7l.6-.8c.1-.2.2-.4.1-.6Z"/></g>'

# ---------- laterais (14.000 mm). Medidas da lataria no lado direito; o esquerdo é espelhado.
RODAS = [2300, 3600, 11650]; TOPO, FUNDO, SAIA = 250, 3450, 2930
def esp(x, dir): return x if dir else 14000 - x
def lateral(dir):
    P = lambda *v: ' '.join(f'{esp(a, dir)} {b}' for a, b in v)
    ob = [(f'roda', ('c', esp(r, dir), 3300, 660)) for r in RODAS] + [('janela', ('r', 100, 480, 13950, 1610))]
    if dir: ob.append(('porta', ('r', 12340, 1700, 13060, 3400)))
    else: ob.append(('janela do motorista', ('r', 60, 470, 950, 1920)))
    L = Lado('lateral_direita' if dir else 'lateral_esquerda', 14000, ob, (100, 250, 13900, 3450))
    # onda: coral, azul e marinho, subindo para a traseira; saia marinho por baixo
    L.add(f'<path d="M{P((0,1660),(0,1660),(100,1660))} C{P((1900,1660),(2900,2750),(6300,SAIA-120))} L{P((14000,SAIA-120),(14000,3500),(0,3500))}Z" fill="{COR}"/>')
    L.add(f'<path d="M{P((0,1890),(0,1890),(100,1890))} C{P((1700,1890),(2700,2830),(5600,SAIA-55))} L{P((14000,SAIA-55),(14000,3500),(0,3500))}Z" fill="{AZU}"/>')
    L.add(f'<path d="M{P((0,2010),(0,2010),(100,2010))} C{P((1600,2010),(2600,2880),(5100,SAIA))} L{P((14000,SAIA),(14000,3500),(0,3500))}Z" fill="{MAR}"/>')
    x = 4980 if dir else 3260; lx = L.logo('fama_horizontal_positiva', x, 1690, 1030)
    tx = lx + 330
    L.texto('A experiência começa', tx, 2030, 290, MAR, 'ExtraBold', esp=-5); a, b = L.texto('antes do embarque.', tx, 2370, 290, MAR, 'ExtraBold', esp=-5)
    if dir: L.add(f'<path d="M{tx+60} 2620C{tx+1700} 2700 {tx+2700} 2640 11020 2270" fill="none" stroke="{COR}" stroke-width="66" stroke-linecap="round" stroke-dasharray="0.1 178"/>'); L.aviao(11620, 2060, -20, 17)
    else: L.add(f'<path d="M11150 1900C10850 1930 10600 1990 10330 2050" fill="none" stroke="{COR}" stroke-width="66" stroke-linecap="round" stroke-dasharray="0.1 178"/>'); L.aviao(9760, 2080, -4, 17, True)
    e0, e1 = (4480, 10800) if dir else (3200, 9520)
    L.texto(SITE, e0, 3290, 268, '#fff', nome='site'); n0, _ = L.texto(ZAP, e1, 3290, 268, '#fff', ancora='end', nome='WhatsApp'); L.add(zap(n0 - 350, 3060, 270, COR)); L.caixa('ícone WhatsApp', n0 - 350, 3060, n0 - 80, 3330)
    return L
def corpo_lateral(dir):
    m = '' if dir else 'transform="translate(14000 0) scale(-1 1)"'
    return f'<path {m} d="M250 250H13300Q13850 250 13900 900L13950 3300Q13950 3450 13800 3450H200Q100 3450 100 3300V400Q100 250 250 250Z" CAMADA/>'
def cenario_lateral(dir):
    m = '' if dir else 'transform="translate(14000 0) scale(-1 1)"'; j = ''.join(f'<rect x="{x}" y="480" width="26" height="1120" fill="#3A506B"/>' for x in range(1980, 12800, 1550))
    r = ''.join(f'<circle cx="{x}" cy="3300" r="620" fill="#0B1623"/><circle cx="{x}" cy="3300" r="500" fill="#22262B"/><circle cx="{x}" cy="3300" r="300" fill="#AEB9C3"/><circle cx="{x}" cy="3300" r="215" fill="#D5DDE3"/><circle cx="{x}" cy="3300" r="80" fill="#8794A0"/>' + ''.join(f'<circle cx="{x+150*c:.0f}" cy="{3300+150*q:.0f}" r="20" fill="#5D6975"/>' for c, q in [(1,0),(.5,.87),(-.5,.87),(-1,0),(-.5,-.87),(.5,-.87)]) for x in RODAS)
    porta = '<rect x="12380" y="1640" width="640" height="1730" rx="40" fill="none" stroke="#8FA0B0" stroke-width="16"/><rect x="12440" y="1700" width="520" height="900" rx="24" fill="#1C3350"/>' if dir else ''
    return f'<g {m}><rect x="300" y="480" width="12650" height="1120" rx="90" fill="#1C3350"/>{j}<path d="M700 560H1500L1050 1520H700ZM5400 560H5800L5350 1520H4950Z" fill="#fff" opacity=".07"/><path d="M13080 470H13560Q13840 520 13880 1100L13900 1900H13080Z" fill="#1C3350"/>{porta}{r}<rect x="13860" y="2280" width="85" height="280" rx="24" fill="#FFE3A8"/><rect x="104" y="2300" width="60" height="330" rx="20" fill="#C43D3D"/></g>'

# ---------- traseira e frente (2.550 mm)
CORPO_T = '<path d="M150 250H2400Q2500 250 2500 350V3300Q2500 3450 2350 3450H200Q50 3450 50 3300V350Q50 250 150 250Z" CAMADA/>'
def traseira():
    L = Lado('traseira', 2550, [('vidro', ('r', 250, 420, 2300, 1300)), ('lanterna', ('r', 100, 2920, 400, 3260)), ('lanterna', ('r', 2150, 2920, 2450, 3260)), ('placa', ('r', 1045, 3150, 1505, 3320))], (120, 250, 2430, 3400))
    for c, y in ((COR, 0), (AZU, 95), (MAR, 150)): L.add(f'<path d="M0 {2060+y}H50C700 {2060+y} 1500 {2290+y} 2500 {1980+y}H2550V3500H0Z" fill="{c}"/>')
    L.logo('fama_horizontal_positiva', 1275, 1390, 620, True)
    n0, n1 = L.texto(ZAP, 1275 + 130, 2640, 235, '#fff', 'ExtraBold', 'middle', nome='WhatsApp'); L.add(zap(n0 - 270, 2448, 215, COR)); L.caixa('ícone WhatsApp', n0 - 270, 2448, n0 - 55, 2663)
    L.texto(SITE, 1275, 2860, 148, '#fff', 'Bold', 'middle', nome='site'); L.texto('A experiência começa', 1275, 3015, 86, NEV, 'SemiBold', 'middle'); L.texto('antes do embarque.', 1275, 3115, 86, NEV, 'SemiBold', 'middle', nome='lema 2'); return L
CEN_T = '<rect x="250" y="420" width="2050" height="880" rx="80" fill="#1C3350"/><path d="M420 480H980L660 1240H420Z" fill="#fff" opacity=".07"/><rect x="120" y="2940" width="260" height="300" rx="40" fill="#C43D3D"/><rect x="120" y="3150" width="260" height="90" rx="30" fill="#F2A33A"/><rect x="2170" y="2940" width="260" height="300" rx="40" fill="#C43D3D"/><rect x="2170" y="3150" width="260" height="90" rx="30" fill="#F2A33A"/><rect x="1075" y="3170" width="400" height="130" rx="14" fill="#F4F7FA" stroke="#8794A0" stroke-width="6"/>'
def frente():
    L = Lado('frente', 2550, [('para-brisa', ('r', 180, 700, 2370, 2020)), ('farol', ('r', 130, 2790, 600, 3040)), ('farol', ('r', 1950, 2790, 2420, 3040)), ('placa', ('r', 1045, 3150, 1505, 3320))], (120, 250, 2430, 3400))
    for c, y in ((COR, 0), (AZU, 60), (MAR, 100)): L.add(f'<path d="M0 {2500+y}H50C600 {2660+y} 1950 {2660+y} 2500 {2500+y}H2550V3500H0Z" fill="{c}"/>')
    L.logo('fama_horizontal_positiva', 1275, 2075, 480, True); L.texto('FAMA TURISMO', 1275, 545, 175, MAR, 'ExtraBold', 'middle', 26, 'nome no alto'); L.texto(SITE, 1275, 2960, 96, '#fff', 'Bold', 'middle', nome='site'); return L
CEN_F = '<path d="M180 730H2370L2330 2010H220Z" fill="#1C3350"/><path d="M330 790H900L620 1900H300Z" fill="#fff" opacity=".07"/><path d="M700 1985L1180 1930M1400 1985L1880 1930" stroke="#0B1623" stroke-width="22"/><rect x="150" y="2810" width="430" height="210" rx="90" fill="#F4F7FA"/><circle cx="265" cy="2915" r="70" fill="#C9D9E6"/><circle cx="450" cy="2915" r="70" fill="#C9D9E6"/><rect x="1970" y="2810" width="430" height="210" rx="90" fill="#F4F7FA"/><circle cx="2100" cy="2915" r="70" fill="#C9D9E6"/><circle cx="2285" cy="2915" r="70" fill="#C9D9E6"/><rect x="1075" y="3170" width="400" height="130" rx="14" fill="#F4F7FA" stroke="#8794A0" stroke-width="6"/>'

LADOS = [(lateral(True), corpo_lateral(True), cenario_lateral(True)), (lateral(False), corpo_lateral(False), cenario_lateral(False)), (traseira(), CORPO_T, CEN_T), (frente(), CORPO_T, CEN_F)]
if __name__ == '__main__':
    ok = all([l.confere() for l, _, _ in LADOS]); J = []; sim = {}
    for l, corpo, cen in LADOS:
        i = l.nome; clip = f'<clipPath id="c_{i}">{corpo.replace("CAMADA", "")}</clipPath>'; arte = ''.join(l.arte)
        v = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 200 {l.w} 3300" width="{l.w/10}mm" height="330mm">'
        so = f'{v}{arte}</svg>'
        sim[i] = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 130 {l.w} 3720"><defs>{clip}</defs><ellipse cx="{l.w/2}" cy="3800" rx="{l.w*.48}" ry="{45}" fill="#142A43" opacity=".13"/>' + ('' if 'lateral' in i else '<rect x="250" y="3300" width="380" height="500" rx="60" fill="#22262B"/><rect x="1920" y="3300" width="380" height="500" rx="60" fill="#22262B"/>') + corpo.replace('CAMADA', 'fill="#fff"') + f'<g clip-path="url(#c_{i})">{arte}</g>{cen}' + corpo.replace('CAMADA', 'fill="none" stroke="#B4C1CC" stroke-width="14"') + '</svg>'
        open(f'{B}/{i}_arte.svg', 'w').write(so); open(f'{B}/{i}_sim.svg', 'w').write(sim[i])
        if ok: open(f'{OUT}/onibus_{i}.svg', 'w').write(so)
    json.dump({l.nome: {'w': l.w, 'caixas': l.caixas} for l, _, _ in LADOS}, open(B + '/medidas.json', 'w'), ensure_ascii=False)
    print('tudo livre' if ok else 'HÁ COLISÕES, artes finais não gravadas')
