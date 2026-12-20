"""Desenhos vetoriais: ônibus com envelopamento, camisa polo, ícones e estudos de símbolos."""
import math
from theme import topo_svg, route_svg


# ------------------------------------------------------------------ ÔNIBUS RODOVIÁRIO (vista lateral)
BODY = "M70,95 Q70,70 100,70 L1365,70 Q1408,72 1422,118 L1442,372 Q1444,402 1412,402 L94,402 Q70,402 70,378 Z"


def _inner(svg):
    """remove a tag <svg> externa para embutir os traçados."""
    s = svg.index(">") + 1
    return svg[s:svg.rindex("</svg>")]


def bus_svg(t):
    k = t["key"]
    defs = """<defs><clipPath id="b"><path d="%s"/></clipPath>
<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#36424a"/><stop offset="1" stop-color="#0f1417"/></linearGradient>
<linearGradient id="sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".16"/></linearGradient>
<filter id="blur" x="-20%%" y="-300%%" width="140%%" height="700%%"><feGaussianBlur stdDeviation="14"/></filter></defs>""" % BODY
    if k == "A":
        liv = f"""<rect width="1500" height="520" fill="#FAF8F2"/>
<path d="M0,300 C420,300 820,380 1500,190 L1500,520 L0,520 Z" fill="#173F35"/>
<g clip-path="url(#sw)">{_inner(topo_svg(1500,520,'#75866A',14,9,1.6,.55,[(1250,420),(300,520)]))}</g>
<clipPath id="sw"><path d="M0,300 C420,300 820,380 1500,190 L1500,520 L0,520 Z"/></clipPath>
<path d="M0,284 C420,284 820,364 1500,174" fill="none" stroke="#C6A66B" stroke-width="4"/>
<text x="128" y="290" font-family="DM Serif Display" font-size="50" letter-spacing="4" fill="#173F35">FAMA</text>
<text x="300" y="288" font-family="Manrope" font-weight="600" font-size="15" letter-spacing="8" fill="#75866A">TURISMO</text>
<text x="560" y="385" font-family="Manrope" font-weight="600" font-size="14" letter-spacing="5" fill="#E9DDC8">VIAGENS NACIONAIS E INTERNACIONAIS</text>"""
    elif k == "B":
        liv = f"""<rect width="1500" height="520" fill="#142A43"/>
<path d="M0,246 L540,246 L790,402 L0,402 Z" fill="#2864A5"/>
<path d="M575,246 L605,246 L855,402 L825,402 Z" fill="#E77B59"/>
<path d="M90,372 Q290,250 500,318" fill="none" stroke="#fff" stroke-width="3.5" stroke-dasharray="10 12" stroke-linecap="round"/>
<circle cx="90" cy="372" r="9" fill="#fff"/><circle cx="500" cy="318" r="9" fill="#E77B59"/><circle cx="500" cy="318" r="18" fill="none" stroke="#E77B59" stroke-width="3" opacity=".6"/>
<text x="830" y="296" font-family="Plus Jakarta Sans" font-weight="800" font-size="50" letter-spacing="-2" fill="#fff">fama<tspan font-weight="400" fill="#DCE8F0"> turismo</tspan></text>
<text x="833" y="330" font-family="Inter" font-size="17" fill="#DCE8F0">Seu próximo destino começa aqui.</text>"""
    else:
        liv = f"""<rect width="1500" height="520" fill="#FAF5ED"/>
<circle cx="60" cy="402" r="420" fill="#642F3B"/><circle cx="60" cy="402" r="330" fill="#C46C4D"/><circle cx="60" cy="402" r="240" fill="#DB9361"/><circle cx="60" cy="402" r="150" fill="#EDE0CF"/>
<rect x="520" y="366" width="930" height="7" fill="#642F3B"/><rect x="520" y="378" width="930" height="7" fill="#C46C4D"/><rect x="520" y="390" width="930" height="7" fill="#DB9361"/>
<text x="560" y="318" font-family="Cormorant Garamond Medium" font-style="italic" font-weight="500" font-size="86" fill="#642F3B">Fama</text>
<text x="760" y="314" font-family="Montserrat Medium" font-weight="500" font-size="16" letter-spacing="9" fill="#C46C4D">TURISMO</text>
<text x="563" y="350" font-family="Montserrat" font-size="15" letter-spacing="4" fill="#47372F">VIAJAR É VIVER NOVAS HISTÓRIAS</text>"""
    # vidros
    pillars = "".join(f'<rect x="{x}" y="92" width="9" height="144" fill="{t["dark"] if k=="B" else "#1a2125"}" opacity=".9"/>' for x in range(255, 1180, 156))
    glass = f"""<rect x="96" y="92" width="1090" height="144" rx="12" fill="url(#g)"/>{pillars}
<path d="M96,92 L520,92 L380,236 L96,236 Z" fill="#fff" opacity=".05"/><path d="M640,92 L760,92 L620,236 L500,236 Z" fill="#fff" opacity=".06"/>
<path d="M1272,92 L1362,92 Q1398,95 1410,128 L1428,292 L1300,292 Z" fill="url(#g)"/>
<rect x="1200" y="96" width="62" height="292" rx="6" fill="url(#g)" stroke="#9aa3a8" stroke-width="2"/>
<line x1="1231" y1="100" x2="1231" y2="384" stroke="#9aa3a8" stroke-width="2"/>"""
    bays = "".join(f'<line x1="{x}" y1="268" x2="{x}" y2="388" stroke="#000" stroke-opacity=".13" stroke-width="2"/>' for x in range(520, 1090, 140))

    def wheel(cx):
        sp = "".join(f'<line x1="{cx}" y1="402" x2="{cx+27*math.cos(a):.1f}" y2="{402+27*math.sin(a):.1f}" stroke="#9aa1a6" stroke-width="5"/>' for a in [i * math.pi / 3 for i in range(6)])
        return f'<circle cx="{cx}" cy="404" r="57" fill="#0c0d0e"/><circle cx="{cx}" cy="404" r="53" fill="#0c0d0e"/><circle cx="{cx}" cy="404" r="33" fill="#d7dbde"/>{sp.replace("402","404")}<circle cx="{cx}" cy="404" r="11" fill="#6d757b"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 520" width="1500" height="520">{defs}
<ellipse cx="760" cy="468" rx="720" ry="20" fill="#000" opacity=".45" filter="url(#blur)"/>
<g clip-path="url(#b)">{liv}{bays}<circle cx="318" cy="402" r="70" fill="#1b1f22"/><circle cx="448" cy="402" r="70" fill="#1b1f22"/><circle cx="1120" cy="402" r="70" fill="#1b1f22"/></g>
{glass}
<path d="{BODY}" fill="url(#sh)"/>
<rect x="70" y="252" width="10" height="64" rx="3" fill="#b3261e"/>
<path d="M1418,330 L1440,330 L1441,352 L1420,352 Z" fill="#f2f2ee"/>
<path d="M1421,112 C1472,98 1482,142 1474,196 L1464,196 C1470,152 1462,128 1424,128 Z" fill="#1d2326"/>
{wheel(318)}{wheel(448)}{wheel(1120)}
</svg>"""


# ------------------------------------------------------------------ CAMISA POLO
def polo_svg(color, collar, mark_html_svg="", w=500, h=560):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 560" width="{w}" height="{h}">
<defs><linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".16"/><stop offset=".25" stop-color="#000" stop-opacity="0"/><stop offset=".75" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>
<filter id="d"><feGaussianBlur stdDeviation="10"/></filter></defs>
<ellipse cx="250" cy="548" rx="170" ry="10" fill="#000" opacity=".25" filter="url(#d)"/>
<path d="M160,42 L205,28 Q250,52 295,28 L340,42 L468,112 L432,216 L382,192 L384,532 Q250,548 116,532 L118,192 L68,216 L32,112 Z" fill="{color}"/>
<path d="M160,42 L205,28 Q250,52 295,28 L340,42 L468,112 L432,216 L382,192 L384,532 Q250,548 116,532 L118,192 L68,216 L32,112 Z" fill="url(#s)"/>
<path d="M205,28 L250,98 L295,28 L280,22 L250,70 L220,22 Z" fill="{collar}"/>
<rect x="240" y="78" width="20" height="96" fill="{color}" stroke="#000" stroke-opacity=".15"/><circle cx="250" cy="110" r="4" fill="#000" opacity=".35"/><circle cx="250" cy="146" r="4" fill="#000" opacity=".35"/>
<path d="M432,216 L468,112" stroke="{collar}" stroke-width="10"/><path d="M68,216 L32,112" stroke="{collar}" stroke-width="10"/>
{mark_html_svg}</svg>"""


# ------------------------------------------------------------------ ÍCONES DE LINHA (destaques, elementos)
ICONS = {
    "compass": '<circle cx="24" cy="24" r="19"/><path d="M24 9 L28 24 L24 39 L20 24 Z" fill="currentColor" stroke="none" opacity=".9"/><circle cx="24" cy="24" r="2.2" fill="#fff" stroke="none"/>',
    "plane": '<path d="M6 27 L42 14 M42 14 L22 37 L20 27 L6 27 M20 27 L42 14"/>',
    "pin": '<path d="M24 43 C14 31 10 25 10 19 a14 14 0 0 1 28 0 c0 6 -4 12 -14 24z"/><circle cx="24" cy="19" r="5"/>',
    "globe": '<circle cx="24" cy="24" r="18"/><ellipse cx="24" cy="24" rx="8" ry="18"/><path d="M6 24 H42 M9 15 H39 M9 33 H39"/>',
    "calendar": '<rect x="8" y="11" width="32" height="29" rx="4"/><path d="M8 20 H40 M16 7 V14 M32 7 V14"/><circle cx="18" cy="29" r="1.6" fill="currentColor"/><circle cx="24" cy="29" r="1.6" fill="currentColor"/><circle cx="30" cy="29" r="1.6" fill="currentColor"/>',
    "bag": '<rect x="9" y="15" width="30" height="25" rx="4"/><path d="M18 15 V10 a2 2 0 0 1 2 -2 h8 a2 2 0 0 1 2 2 V15 M17 15 V40 M31 15 V40"/>',
    "star": '<path d="M24 7 L29 18 L41 19 L32 27 L35 39 L24 33 L13 39 L16 27 L7 19 L19 18 Z"/>',
    "camera": '<rect x="6" y="14" width="36" height="26" rx="4"/><circle cx="24" cy="27" r="7.5"/><path d="M17 14 L20 9 H28 L31 14"/>',
    "question": '<circle cx="24" cy="24" r="18"/><path d="M18.5 19 a5.5 5.5 0 1 1 7.5 5 c-1.6 .8 -2 1.8 -2 3.6"/><circle cx="24" cy="33.5" r="1.4" fill="currentColor"/>',
    "chat": '<path d="M8 12 h32 a3 3 0 0 1 3 3 v17 a3 3 0 0 1 -3 3 H20 l-8 7 v-7 H8 a3 3 0 0 1 -3 -3 V15 a3 3 0 0 1 3 -3z"/><path d="M14 22 H34 M14 28 H27"/>',
    "bus": '<rect x="7" y="9" width="34" height="27" rx="5"/><path d="M7 22 H41 M11 9 V22 M37 9 V22"/><circle cx="15" cy="38" r="3.5"/><circle cx="33" cy="38" r="3.5"/>',
    "mountain": '<path d="M4 39 L18 17 L26 29 L31 22 L44 39 Z"/><circle cx="35" cy="12" r="4"/>',
    "sun": '<path d="M6 34 H42"/><path d="M13 34 a11 11 0 0 1 22 0"/><path d="M24 15 V9 M11 21 L7 17 M37 21 L41 17"/>',
    "heart": '<path d="M24 40 C10 30 6 23 6 17 a9 9 0 0 1 18 -3 a9 9 0 0 1 18 3 c0 6 -4 13 -18 23z"/>',
    "route": '<circle cx="11" cy="37" r="4"/><circle cx="37" cy="11" r="4"/><path d="M14 35 C30 31 14 18 34 13" stroke-dasharray="3 4"/>',
}


def icon(name, color, size=48, sw=1.6, raw=False):
    if name == "seal":
        r = 92
        txt = "FAMA TURISMO · NOVOS DESTINOS · NOVAS HISTÓRIAS · "
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" width="{size}" height="{size}">
<defs><path id="c" d="M120,120 m-{r},0 a{r},{r} 0 1,1 {2*r},0 a{r},{r} 0 1,1 -{2*r},0"/></defs>
<circle cx="120" cy="120" r="112" fill="none" stroke="{color}" stroke-width="{sw}"/><circle cx="120" cy="120" r="72" fill="none" stroke="{color}" stroke-width="{sw}"/>
<text font-family="Montserrat Medium" font-size="13.2" letter-spacing="3.1" fill="{color}"><textPath href="#c">{txt}</textPath></text>
<path d="M80,138 a40,40 0 0 1 80,0 Z" fill="{color}"/><path d="M68,140 H172" stroke="{color}" stroke-width="{sw}"/><path d="M84,150 H156 M100,160 H140" stroke="{color}" stroke-width="{sw}"/></svg>'''
        return svg
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="{size}" height="{size}" style="color:{color}" fill="none" stroke="{color}" stroke-width="{sw*48/size*1.8 if not raw else sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'
    return svg


# ------------------------------------------------------------------ ESTUDOS DE SÍMBOLOS (não são logotipos)
def symbols(ink="#151515", acc="#151515"):
    S = {}
    sw = 'fill="none" stroke="%s" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"' % ink
    S["01_bussola"] = f'<circle cx="200" cy="200" r="130" {sw}/><path d="M200,62 L226,200 L200,338 L174,200 Z" fill="{ink}"/><path d="M62,200 L200,186 L338,200 L200,214 Z" fill="{ink}" opacity=".35"/><circle cx="200" cy="200" r="9" fill="#fff"/>'
    S["02_rota"] = f'<path d="M80,320 C80,220 320,260 320,160 C320,110 280,80 240,80" {sw} stroke-dasharray="4 26"/><circle cx="80" cy="320" r="22" fill="{ink}"/><path d="M240,40 c-30,0 -48,22 -48,46 c0,34 48,84 48,84 s48,-50 48,-84 c0,-24 -18,-46 -48,-46z" fill="{ink}"/><circle cx="240" cy="86" r="16" fill="#fff"/>'
    S["03_estrada"] = f'<circle cx="200" cy="200" r="140" {sw}/><path d="M150,336 L196,90 M250,336 L204,90" {sw}/><path d="M200,300 V270 M200,230 V205 M200,172 V155 M200,130 V120" {sw} stroke-width="8"/><path d="M62,200 H338" {sw} stroke-width="6" opacity=".4"/>'
    S["04_movimento"] = f'<path d="M60,250 C140,250 170,150 340,150" {sw} stroke-width="22"/><path d="M60,300 C160,300 200,200 340,200" {sw} stroke-width="22" opacity=".55"/><path d="M60,200 C120,200 140,100 340,100" {sw} stroke-width="22" opacity=".25"/>'
    S["05_onibus"] = f'<rect x="60" y="120" width="280" height="150" rx="34" fill="{ink}"/><rect x="88" y="146" width="160" height="56" rx="10" fill="#fff"/><path d="M262,146 h34 q16,0 18,20 l4,36 h-56 z" fill="#fff"/><circle cx="120" cy="276" r="28" fill="#fff"/><circle cx="120" cy="276" r="18" fill="{ink}"/><circle cx="284" cy="276" r="28" fill="#fff"/><circle cx="284" cy="276" r="18" fill="{ink}"/><path d="M40,320 H360" {sw}/>'
    S["06_horizonte"] = f'<circle cx="200" cy="200" r="140" {sw}/><path d="M140,200 a60,60 0 0 1 120,0 Z" fill="{ink}"/><path d="M60,200 H340" {sw}/><path d="M120,236 H280 M150,266 H250 M180,296 H220" {sw} stroke-width="9"/>'
    S["07_sol"] = f'<path d="M70,260 H330" {sw}/><path d="M120,260 a80,80 0 0 1 160,0" fill="{ink}"/><path d="M200,140 V100 M128,170 L100,142 M272,170 L300,142 M90,230 L52,220 M310,230 L348,220" {sw}/><path d="M110,300 H290 M150,334 H250" {sw} stroke-width="8" opacity=".5"/>'
    S["08_montanhas"] = f'<path d="M40,310 L160,120 L230,230 L270,170 L360,310 Z" fill="{ink}"/><path d="M160,120 L190,168 L170,160 L150,176 L132,165 Z" fill="#fff"/><circle cx="290" cy="100" r="30" {sw}/>'
    S["09_mapa"] = f'<path d="M60,110 L150,80 L250,110 L340,80 V290 L250,320 L150,290 L60,320 Z" {sw}/><path d="M150,80 V290 M250,110 V320" {sw} stroke-width="6" opacity=".45"/><path d="M200,150 c-26,0 -42,19 -42,40 c0,30 42,74 42,74 s42,-44 42,-74 c0,-21 -16,-40 -42,-40z" fill="{ink}"/><circle cx="200" cy="190" r="14" fill="#fff"/>'
    S["10_aviao"] = f'<path d="M60,330 C120,200 220,150 300,120" {sw} stroke-dasharray="2 24"/><g transform="translate(300,112) rotate(-28)"><path d="M-46,0 L40,0 Q56,0 56,8 Q56,16 40,16 L-46,16 Z" fill="{ink}"/><path d="M-4,4 L-34,-42 L-16,-42 L26,4 Z M-4,12 L-34,58 L-16,58 L26,12 Z M-44,4 L-58,-18 L-48,-18 L-30,4 Z" fill="{ink}"/></g><circle cx="60" cy="330" r="16" fill="{ink}"/>'
    S["11_geometrico"] = f'<rect x="70" y="70" width="260" height="260" {sw}/><path d="M70,330 A260,260 0 0 1 330,70 L330,330 Z" fill="{ink}"/><circle cx="140" cy="140" r="34" fill="{ink}"/>'
    S["12_monograma"] = f'<path d="M120,330 V90 H300" {sw} stroke-width="34"/><path d="M120,200 C180,200 210,170 270,170" {sw} stroke-width="34"/><circle cx="300" cy="90" r="34" fill="{ink}"/><circle cx="290" cy="170" r="22" fill="#fff" stroke="{ink}" stroke-width="10"/>'
    # Variações por categoria (prancha 2)
    S["g1_arco"] = f'<path d="M80,330 V200 a120,120 0 0 1 240,0 V330 Z" fill="{ink}"/><path d="M130,330 V210 a70,70 0 0 1 140,0 V330" fill="none" stroke="#fff" stroke-width="10"/><path d="M80,330 H320" {sw}/>'
    S["g2_losango"] = f'<path d="M200,50 L350,200 L200,350 L50,200 Z" {sw}/><path d="M200,120 L280,200 L200,280 L120,200 Z" fill="{ink}"/><path d="M50,200 H350" stroke="#fff" stroke-width="10"/>'
    S["g3_circulos"] = f'<circle cx="160" cy="200" r="110" {sw}/><circle cx="240" cy="200" r="110" fill="{ink}" opacity=".9"/><path d="M200,105 A110,110 0 0 1 200,295 A110,110 0 0 1 200,105" fill="#fff" opacity=".6"/>'
    S["m1_f_arco"] = f'<path d="M110,340 V180 a90,90 0 0 1 180,0" {sw} stroke-width="30"/><path d="M110,240 H230" {sw} stroke-width="30"/>'
    S["m2_f_faixas"] = f'<rect x="90" y="80" width="220" height="44" rx="22" fill="{ink}"/><rect x="90" y="168" width="160" height="44" rx="22" fill="{ink}" opacity=".7"/><rect x="90" y="256" width="44" height="80" rx="22" fill="{ink}" opacity=".45"/><rect x="90" y="80" width="44" height="256" rx="22" fill="{ink}"/>'
    S["m3_f_circulo"] = f'<circle cx="200" cy="200" r="140" fill="{ink}"/><path d="M160,300 V120 H270 M160,205 H240" fill="none" stroke="#fff" stroke-width="28" stroke-linecap="square"/>'
    S["v1_setas"] = f'<path d="M80,300 L300,80 M180,80 H300 V200" {sw} stroke-width="26"/><path d="M80,200 L180,100" {sw} stroke-width="14" opacity=".4"/>'
    S["v2_velocidade"] = f'<circle cx="250" cy="200" r="90" fill="{ink}"/><path d="M50,160 H170 M80,200 H160 M50,240 H170" {sw} stroke-width="16"/>'
    S["v3_onda"] = f'<path d="M50,240 C110,140 170,140 200,200 S290,260 350,160" {sw} stroke-width="22"/><circle cx="350" cy="160" r="22" fill="{ink}"/>'
    S["t1_mala"] = f'<rect x="100" y="130" width="200" height="200" rx="26" {sw}/><path d="M160,130 V96 a12,12 0 0 1 12,-12 h56 a12,12 0 0 1 12,12 V130" {sw}/><path d="M100,200 H300" {sw}/><circle cx="140" cy="346" r="12" fill="{ink}"/><circle cx="260" cy="346" r="12" fill="{ink}"/>'
    S["t2_passaporte"] = f'<rect x="110" y="70" width="180" height="260" rx="18" fill="{ink}"/><circle cx="200" cy="180" r="50" fill="none" stroke="#fff" stroke-width="8"/><ellipse cx="200" cy="180" rx="22" ry="50" fill="none" stroke="#fff" stroke-width="6"/><path d="M150,180 H250 M160,270 H240" stroke="#fff" stroke-width="8"/>'
    S["t3_ticket"] = f'<path d="M60,130 H340 V170 a30,30 0 0 0 0,60 V270 H60 V230 a30,30 0 0 0 0,-60 Z" {sw}/><path d="M250,130 V270" {sw} stroke-dasharray="8 14"/><path d="M100,180 H200 M100,220 H170" {sw}/>'
    return S


def symbol_svg(body, size=400, bg=None):
    b = f'<rect width="400" height="400" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="{size}" height="{size}">{b}{body}</svg>'
