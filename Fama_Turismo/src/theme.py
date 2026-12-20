"""Tokens de design: direções criativas A/B/C e o sistema visual da própria apresentação."""
import math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOTOS = os.path.join(ROOT, "Assets", "fotos")
MOCK = os.path.join(ROOT, "Assets", "mockups")
SIMB = os.path.join(ROOT, "Assets", "simbolos")

# Sistema visual da apresentação (neutro em relação às três direções)
DECK = dict(bg="#F2EFE9", paper="#FAF8F4", ink="#151515", muted="#6F6A62", line="#D8D2C7",
            dark="#111111", dark2="#1C1C1B", disp="Instrument Serif", text="Inter Tight")

T = {
    "A": dict(key="A", name="Explorer Premium", concept="Natureza, descoberta, sofisticação e liberdade.",
              dark="#173F35", mid="#75866A", light="#E9DDC8", accent="#C6A66B", bg="#FAF8F2", ink="#252B29",
              colors=[("Verde profundo", "#173F35"), ("Verde oliva", "#75866A"), ("Areia", "#E9DDC8"),
                      ("Champagne", "#C6A66B"), ("Off-white", "#FAF8F2"), ("Grafite", "#252B29")],
              disp="DM Serif Display", text="Manrope", textb="Manrope SemiBold", textl="Manrope Light",
              feel="Premium · Elegante · Natural · Contemporânea"),
    "B": dict(key="B", name="Global Travel", concept="Conexão, confiança, movimento e destinos internacionais.",
              dark="#142A43", mid="#2864A5", light="#DCE8F0", accent="#E77B59", bg="#FFFFFF", ink="#142A43", grey="#66717D",
              colors=[("Azul-marinho", "#142A43"), ("Azul royal", "#2864A5"), ("Azul gelo", "#DCE8F0"),
                      ("Coral", "#E77B59"), ("Branco", "#FFFFFF"), ("Cinza", "#66717D")],
              disp="Plus Jakarta Sans", text="Inter", textb="Inter SemiBold", textl="Inter Light",
              feel="Internacional · Tecnológica · Moderna · Comercial"),
    "C": dict(key="C", name="Sunset Experience", concept="Experiências, cultura, destinos e memórias.",
              dark="#642F3B", mid="#C46C4D", light="#EDE0CF", accent="#DB9361", bg="#FAF5ED", ink="#47372F",
              colors=[("Vinho", "#642F3B"), ("Terracota", "#C46C4D"), ("Laranja queimado", "#DB9361"),
                      ("Bege", "#EDE0CF"), ("Creme", "#FAF5ED"), ("Marrom", "#47372F")],
              disp="Cormorant Garamond", text="Montserrat", textb="Montserrat SemiBold", textl="Montserrat Light",
              feel="Emocional · Calorosa · Sofisticada · Editorial"),
}


def foto(k):
    return "file://" + os.path.join(FOTOS, k + ".jpg")


# ---------------------------------------------------------------- padrões gráficos exclusivos
def topo_svg(w, h, color, n=16, seed=3, sw=1.2, op=0.55, centers=None):
    """Curvas de nível (Direção A): mapa topográfico abstrato."""
    rnd = random.Random(seed)
    centers = centers or [(w * 0.78, h * 0.35), (w * 0.2, h * 0.85)]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice"><g fill="none" stroke="{color}" stroke-width="{sw}" opacity="{op}">']
    for ci, (cx, cy) in enumerate(centers):
        ph = [rnd.uniform(0, 6.28) for _ in range(4)]
        for i in range(1, n + 1):
            r0 = i * max(w, h) / (n * 1.5)
            pts = []
            for s in range(0, 181):
                a = s / 180 * 2 * math.pi
                r = r0 * (1 + 0.16 * math.sin(3 * a + ph[0] + i * .05) + 0.09 * math.sin(5 * a + ph[1]) + 0.05 * math.sin(9 * a + ph[2] + i * .1))
                pts.append(f"{cx + r * math.cos(a) * 1.25:.1f},{cy + r * math.sin(a) * .8:.1f}")
            out.append('<polyline points="' + " ".join(pts) + '"/>')
    out.append("</g></svg>")
    return "".join(out)


def route_svg(w, h, line="#FFFFFF", dot="#E77B59", op=0.9, seed=5, grid=True, gridc="#FFFFFF"):
    """Rotas e trajetórias (Direção B)."""
    rnd = random.Random(seed)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice">']
    if grid:
        o.append(f'<g stroke="{gridc}" stroke-width="1" opacity=".09">')
        step = max(w, h) / 14
        x = 0
        while x < w:
            o.append(f'<line x1="{x:.0f}" y1="0" x2="{x:.0f}" y2="{h}"/>'); x += step
        y = 0
        while y < h:
            o.append(f'<line x1="0" y1="{y:.0f}" x2="{w}" y2="{y:.0f}"/>'); y += step
        o.append("</g>")
    pts = [(w * .08, h * .78), (w * .38, h * .42), (w * .66, h * .62), (w * .9, h * .2)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        mx, my = (x1 + x2) / 2, min(y1, y2) - h * .22
        o.append(f'<path d="M{x1:.0f},{y1:.0f} Q{mx:.0f},{my:.0f} {x2:.0f},{y2:.0f}" fill="none" stroke="{line}" stroke-width="{max(w,h)/420:.1f}" stroke-dasharray="{max(w,h)/160:.0f} {max(w,h)/140:.0f}" stroke-linecap="round" opacity="{op}"/>')
    for i, (x, y) in enumerate(pts):
        r = max(w, h) / 120
        c = dot if i in (0, len(pts) - 1) else line
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*2.2:.0f}" fill="none" stroke="{c}" stroke-width="{r/3:.1f}" opacity=".5"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{c}"/>')
    o.append("</svg>")
    return "".join(o)


def sun_svg(w, h, cols=("#642F3B", "#C46C4D", "#DB9361", "#EDE0CF"), cx=None, cy=None, rings=4, sw=None):
    """Sol nascente em arcos concêntricos (Direção C)."""
    cx = w / 2 if cx is None else cx
    cy = h if cy is None else cy
    R = min(w, h * 2) / 2
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    for i in range(rings):
        r = R * (1 - i / rings)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="{cols[i % len(cols)]}"/>')
    o.append("</svg>")
    return "".join(o)


def stripes_svg(w, h, cols=("#642F3B", "#C46C4D", "#DB9361"), gap=.5):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">']
    n = len(cols); sh = h / (n + (n - 1) * gap)
    for i, c in enumerate(cols):
        o.append(f'<rect x="0" y="{i*sh*(1+gap):.1f}" width="{w}" height="{sh:.1f}" fill="{c}"/>')
    o.append("</svg>")
    return "".join(o)
