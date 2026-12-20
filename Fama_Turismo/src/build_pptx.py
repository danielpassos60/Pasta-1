"""Monta Apresentacao_Fama_Turismo.pptx (editável: textos, paletas, diagramas e preços são objetos nativos)."""
import os, sys
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

sys.path.insert(0, os.path.dirname(__file__))
from theme import T, DECK, ROOT, MOCK, FOTOS

REF = os.path.join(ROOT, "Referencias_Visuais_Fama_Turismo", "concorrentes")
OVL = os.path.join(ROOT, "src", "build", "overlays"); os.makedirs(OVL, exist_ok=True)
W, H, M = 13.333, 7.5, 0.62
SERIF, SANS = DECK["disp"], DECK["text"]
SANS_L, SANS_M, SANS_SB = "Inter Tight Light", "Inter Tight Medium", "Inter Tight SemiBold"
INK, MUTED, LINE, BG, PAPER, DARK = DECK["ink"], DECK["muted"], DECK["line"], DECK["bg"], DECK["paper"], DECK["dark"]

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(W), Inches(H)
BLANK = prs.slide_layouts[6]
STATE = {"n": 0, "section": ""}


def rgb(h):
    h = h.lstrip("#"); return RGBColor(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16))


# ---------------------------------------------------------------- primitivas
def new(bg=BG, chrome=True, dark=False):
    s = prs.slides.add_slide(BLANK)
    STATE["n"] += 1
    rect(s, 0, 0, W, H, bg)
    if chrome:
        c = "#8C877F" if not dark else "#7C7A75"
        text(s, M, 0.36, 6, 0.25, "FAMA TURISMO  ·  PROJETO DE TRANSFORMAÇÃO DE MARCA", SANS_M, 7.5, c, sp=1.6)
        text(s, W - M - 4, 0.36, 4, 0.25, STATE["section"].upper(), SANS_M, 7.5, c, sp=1.6, align="r")
        text(s, M, H - 0.5, 5, 0.25, "DANIEL PASSOS  ·  ESTÚDIO DIGITAL", SANS_M, 7.5, c, sp=1.6)
        text(s, W - M - 1, H - 0.5, 1, 0.25, f"{STATE['n']:02d}", SANS_M, 7.5, c, sp=1.2, align="r")
    return s


def rect(s, x, y, w, h, fill=None, line=None, lw=0.75, shape=MSO_SHAPE.RECTANGLE):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill: r.fill.solid(); r.fill.fore_color.rgb = rgb(fill)
    else: r.fill.background()
    if line: r.line.color.rgb = rgb(line); r.line.width = Pt(lw)
    else: r.line.fill.background()
    st = r._element.find(qn("p:style"))
    if st is not None: r._element.remove(st)
    return r


def hline(s, x, y, w, color=LINE, lw=0.75):
    return rect(s, x, y, w, lw / 72, color)


def text(s, x, y, w, h, t, font=SANS, size=12, color=INK, bold=False, italic=False, align="l", sp=0, ls=None, anchor="t", after=0):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    paras = t if isinstance(t, list) else [t]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
        if ls: para.line_spacing = ls
        if after: para.space_after = Pt(after)
        runs = p if isinstance(p, tuple) and isinstance(p[0], tuple) else ((p, {}),) if isinstance(p, str) else (p,)
        import re as _re
        split = []
        for rt, opt in runs:
            for part in _re.split(r"([→↗›])", rt):
                if not part: continue
                split.append((part, dict(opt, font="DejaVu Sans") if part in "→↗›" else opt))
        for rt, opt in split:
            r = para.add_run(); r.text = rt
            f = r.font; f.name = opt.get("font", font); f.size = Pt(opt.get("size", size))
            f.color.rgb = rgb(opt.get("color", color)); f.bold = opt.get("bold", bold); f.italic = opt.get("italic", italic)
            spc = opt.get("sp", sp)
            if spc: r._r.get_or_add_rPr().set("spc", str(int(spc * 100)))
    return tb


def eyebrow(s, x, y, t, color=MUTED, w=6):
    return text(s, x, y, w, 0.3, t.upper(), SANS_SB, 8, color, sp=2.6)


def title(s, x, y, w, t, size=44, color=INK, h=1.6, ls=0.92, font=SERIF, italic=False, align="l"):
    return text(s, x, y, w, h, t, font, size, color, ls=ls, italic=italic, align=align)


def img_size(p):
    with Image.open(p) as im: return im.size


CACHE = os.path.join(ROOT, "src", "build", "img"); os.makedirs(CACHE, exist_ok=True)


def prep(p, bw, bh, cover, pos, dpi=200):
    import hashlib
    key = hashlib.md5(f"{p}{bw:.3f}{bh:.3f}{cover}{pos}".encode()).hexdigest()[:16]
    im = Image.open(p); im.load()
    alpha = im.mode in ("RGBA", "LA", "P") and im.convert("RGBA").getextrema()[3][0] < 255
    out = os.path.join(CACHE, key + (".png" if alpha else ".jpg"))
    if os.path.exists(out): return out
    im = im.convert("RGBA" if alpha else "RGB")
    if cover:
        iw, ih = im.size; ar, br = iw / ih, bw / bh
        if ar > br:
            nw = ih * br; x0 = (iw - nw) * pos[0]; im = im.crop((int(x0), 0, int(x0 + nw), ih))
        else:
            nh = iw / br; y0 = (ih - nh) * pos[1]; im = im.crop((0, int(y0), iw, int(y0 + nh)))
    tw = int(bw * dpi)
    if im.width > tw: im = im.resize((tw, int(im.height * tw / im.width)), Image.LANCZOS)
    if alpha: im.save(out, optimize=True)
    else: im.save(out, quality=84, optimize=True, progressive=True)
    return out


def pic(s, p, x, y, w=None, h=None, cover=False, pos=(0.5, 0.5)):
    iw, ih = img_size(p)
    if cover and w and h:
        return s.shapes.add_picture(prep(p, w, h, True, pos), Inches(x), Inches(y), Inches(w), Inches(h))
    if w and h:
        r = min(w / iw, h / ih); ww, hh = iw * r, ih * r
        return s.shapes.add_picture(prep(p, ww, hh, False, pos), Inches(x + (w - ww) / 2), Inches(y + (h - hh) / 2), Inches(ww), Inches(hh))
    if w:
        return s.shapes.add_picture(prep(p, w, w * ih / iw, False, pos), Inches(x), Inches(y), width=Inches(w))
    return s.shapes.add_picture(prep(p, h * iw / ih, h, False, pos), Inches(x), Inches(y), height=Inches(h))


def _unused(s, p, x, y, w=None, h=None, cover=False, pos=(0.5, 0.5)):
    iw, ih = img_size(p)
    if cover and w and h:
        ar, br = iw / ih, w / h
        sh = s.shapes.add_picture(p, Inches(x), Inches(y), Inches(w), Inches(h))
        if ar > br:
            c = 1 - br / ar; sh.crop_left = c * pos[0]; sh.crop_right = c * (1 - pos[0])
        else:
            c = 1 - ar / br; sh.crop_top = c * pos[1]; sh.crop_bottom = c * (1 - pos[1])
        return sh
    if w and h:  # contain, centralizado
        r = min(w / iw, h / ih); ww, hh = iw * r, ih * r
        return s.shapes.add_picture(p, Inches(x + (w - ww) / 2), Inches(y + (h - hh) / 2), Inches(ww), Inches(hh))
    if w: return s.shapes.add_picture(p, Inches(x), Inches(y), width=Inches(w))
    return s.shapes.add_picture(p, Inches(x), Inches(y), height=Inches(h))


def F(k): return os.path.join(FOTOS, k + ".jpg")
def MK(k): return os.path.join(MOCK, k + ".png")
def RF(k): return os.path.join(REF, k + ".png")


def overlay(s, x, y, w, h, color="#000000", a0=0.0, a1=0.8, direction="v", name=None):
    """degradê com transparência pré-renderizado (PNG)."""
    name = name or f"{color[1:]}_{a0}_{a1}_{direction}"
    p = os.path.join(OVL, name + ".png")
    if not os.path.exists(p):
        n = 512; c = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))
        im = Image.new("RGBA", (n if direction == "h" else 8, 8 if direction == "h" else n))
        for i in range(n):
            a = int(255 * (a0 + (a1 - a0) * (i / (n - 1)) ** 1.25))
            for j in range(8):
                im.putpixel((i, j) if direction == "h" else (j, i), c + (a,))
        im.save(p)
    return s.shapes.add_picture(p, Inches(x), Inches(y), Inches(w), Inches(h))


def swatch_row(s, x, y, w, h, t, gap=0.06, labels=True):
    n = len(t["colors"]); cw = (w - gap * (n - 1)) / n
    for i, (nm, hx) in enumerate(t["colors"]):
        r = rect(s, x + i * (cw + gap), y, cw, h, hx, line="#D9D4CA" if hx.upper() in ("#FFFFFF", "#FAF8F2", "#FAF5ED") else None)
        if labels:
            lum = sum(int(hx[i:i + 2], 16) for i in (1, 3, 5)) / 3
            c = "#FFFFFF" if lum < 150 else t["ink"]
            text(s, x + i * (cw + gap) + 0.12, y + h - 0.55, cw - 0.2, 0.5, [nm, hx.upper()], SANS_M, 8, c, ls=1.15)


def divider(num, ttl, sub, photo, pos=(0.5, 0.5)):
    STATE["section"] = ttl
    s = new(DARK, chrome=False)
    pic(s, F(photo), W * 0.5, 0, W * 0.5, H, cover=True, pos=pos)
    overlay(s, W * 0.5, 0, 2.2, H, "#111111", 0.9, 0.0, "h")
    text(s, M, 0.5, 5, 0.3, "FAMA TURISMO  ·  PROJETO DE TRANSFORMAÇÃO DE MARCA", SANS_M, 7.5, "#7C7A75", sp=1.6)
    text(s, M, 1.55, 4, 1.6, num, SERIF, 120, "#3A3936")
    long_ = len(ttl) > 34
    if long_: text(s, M, 1.55, 4, 1.6, "", SERIF, 10)
    title(s, M, 3.2 if long_ else 3.55, 5.6, ttl, 40 if long_ else 46, "#F2EFE9", h=2.2)
    text(s, M, 5.55, 5.0, 1, sub, SANS_L, 12.5, "#A8A49C", ls=1.3)
    return s


def bullets(s, x, y, w, items, size=11, color=INK, gap=0.42, num=False, lc=LINE, title_font=SANS_SB, col2=None):
    for i, it in enumerate(items):
        yy = y + i * gap
        hline(s, x, yy, w, lc)
        if isinstance(it, tuple):
            a, b = it
            text(s, x, yy + 0.09, w * 0.42, gap, a, title_font, size, color)
            text(s, x + w * 0.42, yy + 0.09, w * 0.58, gap, b, SANS_L, size, col2 or color, ls=1.15)
        else:
            text(s, x, yy + 0.09, w, gap, ((f"{i+1:02d}   ", {"font": SANS_M, "color": MUTED}), (it, {})) if num else it, SANS, size, color)


# ================================================================== CAPA
STATE["section"] = "Capa"
s = new(DARK, chrome=False)
pic(s, F("vale"), 0, 0, W, H, cover=True, pos=(0.5, 0.6))
overlay(s, 0, 0, 8.4, H, "#0E0E0E", 0.92, 0.0, "h")
overlay(s, 0, 4.5, W, 3.0, "#0E0E0E", 0.0, 0.75, "v")
text(s, M, 0.62, 5, 0.3, "DANIEL PASSOS", SANS_SB, 10, "#F2EFE9", sp=4)
text(s, M, 0.92, 6, 0.3, "ESTÚDIO DIGITAL  ·  SITES E POSICIONAMENTO", SANS_M, 8, "#B9B4AA", sp=2.4)
hline(s, M, 1.36, 0.5, "#C9C3B8")
eyebrow(s, M, 2.45, "Projeto de transformação de marca", "#D8D2C7")
title(s, M - 0.04, 2.75, 8, "FAMA TURISMO", 92, "#F5F2EC", h=1.6)
text(s, M, 4.25, 5.6, 1.2, "Uma nova identidade. Uma presença mais forte. Novas oportunidades para crescer.", SERIF, 22, "#E4DFD6", italic=True, ls=1.05)
text(s, M, H - 0.75, 6, 0.3, "PROPOSTA DE REBRANDING E CRESCIMENTO DIGITAL  ·  2026", SANS_M, 7.5, "#9E998F", sp=1.8)
text(s, W - M - 4, H - 0.75, 4, 0.3, "CONFIDENCIAL  ·  APRESENTAÇÃO AO CLIENTE", SANS_M, 7.5, "#9E998F", sp=1.8, align="r")

# ================================================================== MANIFESTO
STATE["section"] = "Introdução"
s = new(DARK, dark=True)
eyebrow(s, M, 1.35, "O ponto de partida", "#8C877F")
title(s, M, 1.7, 12, "Não estamos propondo um logotipo novo.", 46, "#F2EFE9", h=0.9)
title(s, M, 2.55, 11.4, "Estamos propondo uma nova forma de a Fama Turismo se apresentar, comunicar, divulgar e vender suas viagens.", 46, "#8C877F", h=2.6)
for i, (a, b) in enumerate([("Apresentar", "Uma marca que transmite confiança no primeiro olhar."), ("Comunicar", "Conteúdo que desperta desejo e responde dúvidas."), ("Vender", "Um caminho claro do interesse até a reserva.")]):
    x = M + i * 4.1
    hline(s, x, 5.55, 3.7, "#3A3936")
    text(s, x, 5.7, 3.7, 0.4, a, SERIF, 22, "#F2EFE9")
    text(s, x, 6.15, 3.6, 0.6, b, SANS_L, 10.5, "#A8A49C", ls=1.25)

# ================================================================== OBJETIVOS
s = new()
eyebrow(s, M, 0.95, "Objetivos do projeto")
title(s, M, 1.25, 7, "O que a nova Fama precisa conquistar.", 40)
objs = ["Atrair novos passageiros", "Aumentar a procura pelos pacotes", "Melhorar a apresentação dos roteiros", "Conquistar novos clientes",
        "Transmitir confiança e profissionalismo", "Fortalecer a presença no Instagram", "Diferenciar-se dos concorrentes", "Ter um site profissional",
        "Organizar o atendimento comercial", "Facilitar a captação de interessados", "Transformar seguidores em oportunidades de venda"]
pic(s, F("amigos"), 9.15, 0.95, 3.56, 2.35, cover=True, pos=(0.5, 0.35))
cw = (W - 2 * M - 0.3 * 3) / 4
for i, o in enumerate(objs):
    c, r = i % 4, i // 4
    x, y = M + c * (cw + 0.3), 3.55 + r * 1.0
    hline(s, x, y, cw, INK if i == 10 else LINE)
    text(s, x, y + 0.12, 0.6, 0.3, f"{i+1:02d}", SANS_M, 9, MUTED)
    text(s, x, y + 0.38, cw - 0.1, 0.6, o, SERIF, 17, INK if i != 10 else "#8A6A3A", ls=0.98)

# ================================================================== SUMÁRIO
s = new(PAPER)
eyebrow(s, M, 0.95, "Roteiro da apresentação")
title(s, M, 1.25, 5, "Nesta apresentação", 40)
chap = ["Onde estamos e onde podemos chegar", "Posicionamento e conceito", "Três direções de identidade", "Estudos visuais de símbolos",
        "Aplicações da identidade", "Novo Instagram", "Estratégia para atrair passageiros", "Novo site", "Automações e tecnologia",
        "Plano de implantação", "Investimento e contratação"]
for i, c in enumerate(chap):
    y = 2.35 + i * 0.4
    hline(s, M, y, 5.9)
    text(s, M, y + 0.08, 0.6, 0.3, f"{i+1:02d}", SANS_M, 9, MUTED)
    text(s, M + 0.65, y + 0.05, 5.2, 0.35, c, SERIF, 16.5)
for i, (k, p) in enumerate([("praia", (0.5, 0.5)), ("cachoeira2", (0.5, 0.4)), ("lisboa", (0.5, 0.5))]):
    pic(s, F(k), 7.25 + i * 1.86, 0.95, 1.74, 5.6, cover=True, pos=p)

# ================================================================== 01 MERCADO
divider("01", "Onde estamos e onde podemos chegar", "Uma leitura visual de como o mercado de excursões e viagens se comunica hoje no Instagram.", "estrada")

s = new()
eyebrow(s, M, 0.95, "Como o mercado se comunica")
title(s, M, 1.25, 8, "Quatro perfis, uma mesma conversa.", 40)
text(s, 8.9, 1.33, 3.8, 0.8, "Prints reais de perfis públicos enviados como referência. Análise apenas qualitativa: não avaliamos resultados, faturamento ou desempenho.", SANS_L, 9.5, MUTED, ls=1.3)
cards = [("anselmo_perfil", "Anselmo Turismo"), ("larissa_perfil", "Larissa Phasseios"), ("azevedo_perfil", "Azevedo Turismo"), ("maxtur_perfil", "MaxTur Viagens")]
cw = (W - 2 * M - 0.35 * 3) / 4
for i, (f, n) in enumerate(cards):
    x = M + i * (cw + 0.35)
    rect(s, x, 2.3, cw, 4.15, "#E6E1D8")
    pic(s, RF(f), x + 0.15, 2.42, cw - 0.3, 3.92)
    text(s, x, 6.55, cw, 0.3, n, SERIF, 15)


def competitor(name, prints, rows, verdict, tone="#E6E1D8"):
    s = new()
    eyebrow(s, M, 0.95, "Análise de concorrente")
    title(s, M, 1.22, 6, name, 40, h=0.8)
    n = len(prints); pw = 6.9 / n
    for i, p in enumerate(prints):
        x = M + i * pw
        rect(s, x, 2.15, pw - 0.15, 4.45, tone)
        pic(s, RF(p), x + 0.08, 2.23, pw - 0.31, 4.29)
    x0 = 7.85; w0 = W - M - x0
    for i, (a, b) in enumerate(rows):
        y = 1.0 + i * 0.68
        hline(s, x0, y, w0)
        text(s, x0, y + 0.1, 1.5, 0.3, a.upper(), SANS_SB, 7.5, MUTED, sp=1.4)
        text(s, x0 + 1.5, y + 0.08, w0 - 1.5, 0.6, b, SANS, 10, INK, ls=1.18)
    y = 1.0 + len(rows) * 0.68 + 0.12
    rect(s, x0, y, w0, H - 0.85 - y, "#1B1B1A")
    text(s, x0 + 0.25, y + 0.2, w0 - 0.5, 0.3, "OPORTUNIDADE PARA A FAMA", SANS_SB, 7.5, "#C9B48A", sp=1.8)
    text(s, x0 + 0.25, y + 0.5, w0 - 0.5, 1.2, verdict, SERIF, 15, "#F2EFE9", ls=1.05)


competitor("Anselmo Turismo", ["anselmo_perfil", "anselmo_feed", "anselmo_story_04"], [
    ("Identidade", "Amarelo e azul royal, logotipo com pin de localização. Cores fortes e reconhecíveis."),
    ("Feed", "Artes promocionais com vários destinos, tabelas de preço e parcelas, alternadas com vídeos do guia."),
    ("Linguagem", "Direta e promocional: “Aqui é fácil viajar!”, “Reserve já sua vaga!”."),
    ("Fotografia", "Registros reais de viagens e selfies da equipe uniformizada, que geram proximidade."),
    ("Destaques", "Feedbacks, roteiros e destinos organizados em capas próprias."),
    ("Ponto forte", "Rosto humano e presença constante da equipe."),
], "Mais respiro e hierarquia: um destino por vez, com a experiência à frente do preço.")

competitor("Larissa Phasseios", ["larissa_perfil", "larissa_feed", "larissa_site"], [
    ("Identidade", "Vermelho com acentos amarelos e verdes tropicais. Assinatura “A diferenciada!”."),
    ("Feed", "Agendas mensais com muitos destinos e preços na mesma arte, promoções e sorteios."),
    ("Linguagem", "Comercial e de urgência: “Poucas vagas”, “Promoção”, “Compre no site 24hs”."),
    ("Estrutura", "Site com venda on-line e botão de WhatsApp: a jornada de compra existe."),
    ("Consistência", "Estilos de arte variam entre posts; o nome aparece com grafias diferentes nas peças."),
    ("Ponto forte", "Canal de venda estruturado além do Instagram."),
], "Unir o que ela tem de estrutura comercial a uma identidade visual coesa e elegante.")

competitor("Azevedo Turismo", ["azevedo_perfil", "azevedo_feed", "azevedo_story_04"], [
    ("Identidade", "Logotipo com montanhas e sol; paleta natural. Visual mais limpo do grupo analisado."),
    ("Feed", "Fotografia grande como protagonista e um cartão branco padronizado com data, destino e valor."),
    ("Linguagem", "Emocional e leve: “transformando ‘vamos?’ em ‘partiu!’”, “Agenda 2027 liberada!”."),
    ("Stories", "Narrativa da viagem acontecendo, com localização e frases de experiência."),
    ("Destaques", "Organizados por destino e agenda."),
    ("Ponto forte", "Sistema visual consistente e foco no desejo de viajar."),
], "Esse é o patamar de referência. A Fama pode ir além, com identidade própria, site e atendimento integrados.")

competitor("MaxTur Viagens", ["maxtur_perfil"], [
    ("Nicho", "Bate-volta Espírito Santo × São Paulo, com foco em compras e saídas semanais."),
    ("Identidade", "Fundo preto com símbolo em degradê magenta e azul."),
    ("Feed", "Vídeos do proprietário falando direto para a câmera e artes de preço com foto de modelo."),
    ("Linguagem", "Transparência como argumento: “Preço de verdade! Não é promoção!”."),
    ("Destaques", "Clientes, depoimentos, promoções e comunicados."),
    ("Ponto forte", "A pessoa por trás da marca como prova de confiança."),
], "Confiança se constrói com gente real. A Fama pode mostrar equipe, bastidores e passageiros com padrão visual.")

s = new(DARK, dark=True)
eyebrow(s, M, 0.95, "O que se repete entre os concorrentes", "#8C877F")
title(s, M, 1.25, 9, "Quando todos falam alto, quem fala com clareza é ouvido.", 40, "#F2EFE9", h=1.4)
pats = [("Preço como protagonista", "Valores e parcelas são o maior elemento da maioria das artes."), ("Muitos destinos na mesma peça", "Agendas e tabelas que exigem esforço para ler."),
        ("Cores saturadas competindo", "Amarelo, vermelho e azul intensos disputam atenção no feed."), ("WhatsApp como único caminho", "Toda a venda depende da conversa individual."),
        ("Pouco sobre a experiência", "O antes, o durante e o depois da viagem aparecem pouco."), ("O rosto do dono como garantia", "A confiança vem da pessoa, não do sistema da marca.")]
cw = (W - 2 * M - 0.4 * 2) / 3
for i, (a, b) in enumerate(pats):
    x, y = M + (i % 3) * (cw + 0.4), 3.0 + (i // 3) * 1.85
    hline(s, x, y, cw, "#3A3936")
    text(s, x, y + 0.15, 0.6, 0.3, f"{i+1:02d}", SANS_M, 9, "#7C7A75")
    text(s, x, y + 0.45, cw, 0.5, a, SERIF, 22, "#F2EFE9")
    text(s, x, y + 0.95, cw - 0.3, 0.6, b, SANS_L, 10.5, "#A8A49C", ls=1.25)

s = new()
eyebrow(s, M, 0.95, "Oportunidades de diferenciação")
title(s, M, 1.25, 8, "Onde estamos e onde podemos chegar.", 40)
pairs = [("Gritar o preço", "Despertar o desejo pelo destino"), ("Artes lotadas de informação", "Um destino por vez, com hierarquia"), ("Cores e estilos variando", "Um sistema visual próprio e reconhecível"),
         ("Venda só pela conversa", "Instagram, site e WhatsApp trabalhando juntos"), ("Divulgar a viagem", "Mostrar a experiência completa"), ("Acumular seguidores", "Gerar oportunidades de venda")]
text(s, M, 2.35, 4.5, 0.3, "O MERCADO HOJE", SANS_SB, 7.5, MUTED, sp=1.8)
text(s, 6.4, 2.35, 4.5, 0.3, "A NOVA FAMA", SANS_SB, 7.5, "#8A6A3A", sp=1.8)
for i, (a, b) in enumerate(pairs):
    y = 2.72 + i * 0.66
    hline(s, M, y, W - 2 * M, LINE if i else INK)
    text(s, M, y + 0.14, 5, 0.4, a, SANS_L, 15, MUTED)
    text(s, 5.55, y + 0.1, 0.5, 0.4, "→", SANS_L, 16, "#8A6A3A")
    text(s, 6.4, y + 0.1, 6.3, 0.45, b, SERIF, 21, INK)

# mapa de posicionamento qualitativo
s = new(PAPER)
eyebrow(s, M, 0.95, "Leitura de posicionamento")
title(s, M, 1.25, 4.4, "Um espaço livre para a Fama ocupar.", 38, h=1.8)
text(s, M, 3.2, 3.9, 1.5, "Mapa qualitativo construído a partir dos prints analisados. Indica a percepção visual da comunicação, não o tamanho ou o resultado de cada empresa.", SANS_L, 10, MUTED, ls=1.35)
cx0, cy0, cw0, ch0 = 5.6, 1.0, 7.1, 5.65
rect(s, cx0, cy0, cw0, ch0, "#FFFFFF", line=LINE)
hline(s, cx0, cy0 + ch0 / 2, cw0, LINE); rect(s, cx0 + cw0 / 2, cy0, 0.01, ch0, LINE)
text(s, cx0 + 0.15, cy0 + ch0 / 2 + 0.08, 2, 0.3, "PROMOCIONAL", SANS_SB, 7, MUTED, sp=1.6)
text(s, cx0 + cw0 - 2.15, cy0 + ch0 / 2 + 0.08, 2, 0.3, "EXPERIENCIAL", SANS_SB, 7, MUTED, sp=1.6, align="r")
text(s, cx0 + cw0 / 2 + 0.1, cy0 + 0.12, 2.5, 0.3, "VISUAL EDITORIAL", SANS_SB, 7, MUTED, sp=1.6)
text(s, cx0 + cw0 / 2 + 0.1, cy0 + ch0 - 0.32, 2.5, 0.3, "VISUAL SATURADO", SANS_SB, 7, MUTED, sp=1.6)
for n, fx, fy, c in [("Larissa Phasseios", .14, .84, "#B9B4AA"), ("Anselmo Turismo", .25, .73, "#B9B4AA"), ("MaxTur Viagens", .32, .58, "#B9B4AA"), ("Azevedo Turismo", .64, .36, "#B9B4AA")]:
    x, y = cx0 + cw0 * fx, cy0 + ch0 * fy
    rect(s, x - 0.09, y - 0.09, 0.18, 0.18, c, shape=MSO_SHAPE.OVAL)
    text(s, x + 0.17, y - 0.12, 2.2, 0.3, n, SANS_M, 9.5, MUTED)
x, y = cx0 + cw0 * .83, cy0 + ch0 * .16
rect(s, x - 0.32, y - 0.32, 0.64, 0.64, None, line=INK, lw=0.75, shape=MSO_SHAPE.OVAL)
rect(s, x - 0.13, y - 0.13, 0.26, 0.26, INK, shape=MSO_SHAPE.OVAL)
text(s, x - 2.6, y - 0.2, 2.2, 0.5, "Fama Turismo", SERIF, 19, INK, align="r")
text(s, x - 2.6, y + 0.18, 2.2, 0.3, "ONDE PODEMOS CHEGAR", SANS_SB, 7, "#8A6A3A", sp=1.4, align="r")

# ================================================================== 02 POSICIONAMENTO
divider("02", "Posicionamento e conceito", "Quem a Fama Turismo quer ser na mente de quem está escolhendo a próxima viagem.", "lago")
s = new()
eyebrow(s, M, 0.95, "Novo posicionamento")
title(s, M, 1.35, 11.4, "Uma empresa de turismo contemporânea, confiável, acolhedora e comercialmente forte, especializada em conectar pessoas a destinos e experiências.", 36, h=2.4, ls=1.0)
attrs = ["Descoberta", "Liberdade", "Confiança", "Organização", "Conforto", "Experiência", "Movimento", "Profissionalismo"]
cw = (W - 2 * M) / 4
for i, a in enumerate(attrs):
    x, y = M + (i % 4) * cw, 4.35 + (i // 4) * 1.05
    hline(s, x, y, cw - 0.25, INK if i % 4 == 0 else LINE)
    text(s, x, y + 0.14, 0.5, 0.3, f"{i+1:02d}", SANS_M, 8.5, MUTED)
    text(s, x + 0.5, y + 0.08, cw - 0.8, 0.5, a, SERIF, 25)

STATE["section"] = "Conceito criativo"
s = new(DARK, chrome=False)
pic(s, F("onibus_noite"), 0, 0, W, H, cover=True, pos=(0.5, 0.55))
overlay(s, 0, 0, W, H, "#0B0B0B", 0.15, 0.85, "v")
eyebrow(s, M, 0.6, "Conceito criativo", "#D8D2C7")
title(s, M, 3.05, 11.5, "A experiência começa antes do embarque.", 66, "#F5F2EC", h=2.2)
text(s, M, 5.55, 7.8, 1, "Do primeiro post ao retorno para casa: cada contato com a Fama faz parte da viagem. A marca, o conteúdo, o site e o atendimento passam a contar a mesma história.", SANS_L, 12.5, "#D3CEC5", ls=1.35)

s = new(PAPER)
eyebrow(s, M, 0.95, "Frases institucionais e assinaturas")
title(s, M, 1.25, 6, "Outras formas de dizer a mesma promessa.", 38, h=1.4)
tags = ["Viajar é viver novas histórias.", "Seu próximo destino começa aqui.", "Mais que viagens, experiências.", "Novos destinos. Novas histórias.", "O mundo é maior quando você decide explorá-lo."]
for i, t_ in enumerate(tags):
    y = 2.75 + i * 0.78
    hline(s, M, y, 7.3)
    text(s, M, y + 0.2, 0.6, 0.3, f"{i+1:02d}", SANS_M, 9, MUTED)
    text(s, M + 0.7, y + 0.1, 6.6, 0.6, t_, SERIF, 25, italic=(i % 2 == 1))
pic(s, F("passarela"), 8.4, 0.95, 4.31, 5.6, cover=True, pos=(0.5, 0.5))
rect(s, 8.4, 5.55, 4.31, 1.0, "#151515")
text(s, 8.65, 5.72, 3.9, 0.7, ("Assinatura principal: ", {"font": SANS_SB, "size": 9, "color": "#C9B48A"}), SANS, 9, "#F2EFE9")
text(s, 8.65, 5.97, 3.9, 0.5, "A experiência começa antes do embarque.", SERIF, 15, "#F2EFE9")

# ================================================================== 03 DIREÇÕES
divider("03", "Três direções de identidade", "Três personalidades possíveis para a nova Fama. Cada uma é uma marca diferente, não a mesma marca com outras cores.", "rua")
s = new()
eyebrow(s, M, 0.95, "Visão geral")
title(s, M, 1.25, 12, "Escolha o caminho que mais se parece com a Fama.", 34)
cw = (W - 2 * M - 0.35 * 2) / 3
for i, (k, ph) in enumerate([("A", "cachoeira2"), ("B", "aviao"), ("C", "baloes")]):
    t = T[k]; x = M + i * (cw + 0.35)
    pic(s, F(ph), x, 2.15, cw, 2.6, cover=True)
    swatch_row(s, x, 4.75, cw, 0.32, t, gap=0, labels=False)
    text(s, x, 5.25, 3, 0.3, f"PROPOSTA {k}", SANS_SB, 7.5, MUTED, sp=1.6)
    text(s, x, 5.5, cw, 0.5, t["name"], {"A": t["disp"], "B": "Plus Jakarta Sans ExtraBold", "C": "Cormorant Garamond Medium"}[k], 26, t["dark"], italic=(k == "C"))
    text(s, x, 6.05, cw, 0.5, t["concept"], SANS_L, 10.5, MUTED, ls=1.25)

DISP = {"A": ("DM Serif Display", False), "B": ("Plus Jakarta Sans ExtraBold", False), "C": ("Cormorant Garamond Medium", True)}
SEC = {"A": "Manrope", "B": "Inter", "C": "Montserrat"}
PH = {"A": ("cachoeira2", "floresta"), "B": ("aeroporto", "rio"), "C": ("rua", "por_do_sol")}


def direction(k):
    t = T[k]; df, it = DISP[k]
    STATE["section"] = f"Proposta {k} · {t['name']}"
    # --- prancha
    s = new(t["bg"])
    pic(s, F(PH[k][0]), 0, 0, 4.6, H, cover=True)
    x0 = 5.05
    eyebrow(s, x0, 0.95, f"Proposta {k}  ·  Prancha de identidade", t["mid"])
    text(s, x0, 1.22, 7.5, 0.9, t["name"], df, 44, t["dark"], italic=it)
    text(s, x0, 2.05, 7.5, 0.4, t["concept"] + "  " + t["feel"], SANS_L, 10.5, t["ink"])
    swatch_row(s, x0, 2.6, W - M - x0, 1.45, t)
    # tipografia
    text(s, x0, 4.35, 2.2, 1.6, "Aa", df, 96, t["dark"], italic=it, ls=0.9)
    text(s, x0 + 2.0, 4.42, 2.4, 0.3, "TÍTULOS", SANS_SB, 7.5, t["mid"], sp=1.6)
    text(s, x0 + 2.0, 4.65, 2.6, 0.5, t["disp"], df, 20, t["dark"], italic=it)
    text(s, x0 + 2.0, 5.15, 2.4, 0.3, "TEXTOS", SANS_SB, 7.5, t["mid"], sp=1.6)
    text(s, x0 + 2.0, 5.38, 2.6, 0.5, t["text"], SEC[k], 17, t["ink"])
    text(s, x0 + 2.0, 5.85, 2.6, 0.8, "ABCDEFGHIJ abcdefghij 0123456789", SEC[k], 9.5, t["ink"], ls=1.3)
    pic(s, MK(f"elementos_{k}"), 10.05, 4.35, 2.65, 2.65)
    text(s, x0, 6.75, 5, 0.3, "ELEMENTOS GRÁFICOS EXCLUSIVOS  →", SANS_SB, 7.5, t["mid"], sp=1.6)
    # --- digital
    s = new(t["light"] if k != "B" else t["light"])
    eyebrow(s, M, 0.95, f"Proposta {k}  ·  Presença digital", t["mid"])
    text(s, M, 1.22, 6, 0.8, "Site e Instagram", df, 36, t["dark"], italic=it)
    pic(s, MK(f"site_{k}"), M - 0.2, 1.85, 8.6, 5.3)
    pic(s, MK(f"post_{k}"), 9.0, 1.0, 3.7, 4.63)
    text(s, 9.0, 5.8, 3.7, 0.3, "POST PARA O FEED", SANS_SB, 7.5, t["mid"], sp=1.6)
    text(s, 9.0, 6.05, 3.7, 0.6, "Página inicial com roteiros em destaque e post com fotografia protagonista.", SANS_L, 9.5, t["ink"], ls=1.25)
    # --- físico
    s = new("#E9E5DE")
    eyebrow(s, M, 0.95, f"Proposta {k}  ·  Aplicações físicas", t["mid"])
    text(s, M, 1.22, 7.2, 0.6, "Na estrada e nas mãos do passageiro", df, 26, t["dark"], italic=it)
    pic(s, MK(f"onibus_{k}"), M - 0.1, 1.95, 7.6, 2.63)
    pic(s, MK(f"cartoes_{k}"), 7.75, 1.0, 5.1, 3.28)
    pic(s, MK(f"embarque_{k}"), M - 0.15, 4.55, 6.9, 2.97)
    text(s, 7.9, 4.75, 4.6, 0.3, "ÔNIBUS  ·  CARTÕES  ·  CARTÃO DE EMBARQUE", SANS_SB, 7.5, t["mid"], sp=1.6)
    text(s, 7.9, 5.05, 4.6, 1.3, "Mockups ilustrativos com identificação provisória “Fama Turismo”. O logotipo definitivo será desenvolvido após a escolha da direção.", SANS_L, 10, t["ink"], ls=1.3)


for k in "ABC":
    direction(k)

STATE["section"] = "Frota"
s = new("#E9E5DE")
eyebrow(s, M, 0.95, "Comparativo")
title(s, M, 1.25, 5, "Imagine a frota com a nova identidade.", 36, h=1.4)
for i, k in enumerate("ABC"):
    y = 0.95 + i * 2.1
    pic(s, MK(f"onibus_{k}"), 5.45, y, 7.3, 2.53)
    text(s, M, 3.25 + i * 1.0, 4, 0.3, f"PROPOSTA {k}", SANS_SB, 7.5, MUTED, sp=1.6)
    text(s, M, 3.5 + i * 1.0, 4.5, 0.5, T[k]["name"], DISP[k][0], 20, T[k]["dark"], italic=DISP[k][1])

# ================================================================== 04 SÍMBOLOS
STATE["section"] = "Estudos visuais"
s = new(PAPER)
text(s, M, 0.95, 4.4, 0.5, ["ESTUDOS VISUAIS —", "CAMINHOS PARA A NOVA IDENTIDADE"], SANS_SB, 8, MUTED, sp=2.6, ls=1.3)
title(s, M, 1.5, 4.3, "Doze pontos de partida para o símbolo.", 34, h=1.6)
text(s, M, 2.95, 3.9, 2, "Estudos ilustrativos para descobrir quais formas combinam com a Fama. Não são logotipos: o símbolo definitivo será desenhado por Daniel Passos depois da aprovação do conceito.", SANS_L, 10, MUTED, ls=1.35)
rect(s, M, 4.75, 3.9, 0.62, None, line=INK)
text(s, M, 4.75, 3.9, 0.62, "ESTUDOS — NÃO É O LOGOTIPO FINAL", SANS_SB, 8, INK, sp=1.6, align="c", anchor="m")
names = ["Bússola", "Rota", "Estrada", "Movimento", "Ônibus", "Horizonte", "Sol nascente", "Montanhas", "Mapa", "Trajetória aérea", "Geométrico", "Monograma de rota"]
keys = ["01_bussola", "02_rota", "03_estrada", "04_movimento", "05_onibus", "06_horizonte", "07_sol", "08_montanhas", "09_mapa", "10_aviao", "11_geometrico", "12_monograma"]
cs = 1.68
for i, (kk, nm) in enumerate(zip(keys, names)):
    x, y = 5.3 + (i % 4) * (cs + 0.2), 0.95 + (i // 4) * (cs + 0.38)
    rect(s, x, y, cs, cs, "#FFFFFF", line=LINE)
    pic(s, MK(f"simbolo_{kk}"), x + 0.24, y + 0.24, cs - 0.48, cs - 0.48)
    text(s, x, y + cs + 0.06, cs, 0.3, f"{i+1:02d}  {nm}", SANS_M, 8.5, MUTED)

s = new()
eyebrow(s, M, 0.95, "Estudos visuais — referências por família")
title(s, M, 1.25, 9, "Qual linguagem combina com a Fama?", 36)
fam = [("Geométricos", ["g1_arco", "g2_losango", "g3_circulos"]), ("Monogramas abstratos", ["m1_f_arco", "m2_f_faixas", "m3_f_circulo"]),
       ("Ícones de movimento", ["v3_onda", "v1_setas", "v2_velocidade"]), ("Elementos de viagem", ["t1_mala", "t2_passaporte", "t3_ticket"])]
cat = {"A": ["g1_arco", "m1_f_arco", "t1_mala", "v3_onda"], "B": ["g2_losango", "m2_f_faixas", "t2_passaporte", "v1_setas"], "C": ["g3_circulos", "m3_f_circulo", "t3_ticket", "v2_velocidade"]}
owner = {n: k for k, l in cat.items() for n in l}
cw = (W - 2 * M - 0.3 * 3) / 4
for i, (fn, lst) in enumerate(fam):
    x = M + i * (cw + 0.3)
    hline(s, x, 2.2, cw, INK)
    text(s, x, 2.3, cw, 0.4, fn, SERIF, 18)
    for j, n in enumerate(lst):
        y = 2.85 + j * 1.3
        pic(s, MK(f"simbolo_{owner[n]}_{n}"), x, y, 1.18, 1.18)
        text(s, x + 1.35, y + 0.42, cw - 1.4, 0.4, f"Tom da proposta {owner[n]}", SANS_L, 9, MUTED)
text(s, M, H - 0.85, 9, 0.3, "Na reunião: marque os estudos de que mais gostou e os que não combinam com a empresa.", SANS_M, 9, "#8A6A3A")

# ================================================================== 05 APLICAÇÕES
divider("05", "Aplicações da identidade", "Como cada direção funcionaria no dia a dia da empresa: equipe, passageiros, documentos e divulgação.", "amigos", (0.5, 0.4))


def app_slide(ttl, sub, key, ratio, bg="#E9E5DE", note=""):
    s = new(bg)
    eyebrow(s, M, 0.95, sub)
    title(s, M, 1.25, 9, ttl, 34)
    cw = (W - 2 * M - 0.3 * 2) / 3
    for i, k in enumerate("ABC"):
        x = M + i * (cw + 0.3)
        pic(s, MK(f"app_{key}_{k}"), x, 2.05, cw, 4.3)
        text(s, x, 6.45, cw, 0.3, f"PROPOSTA {k}  ·  {T[k]['name'].upper()}", SANS_SB, 7.5, T[k]["mid"], sp=1.4, align="c")
    if note: text(s, W - M - 4.5, 1.38, 4.5, 0.6, note, SANS_L, 9.5, MUTED, ls=1.3, align="r")
    return s


app_slide("Uniformes e camisas da equipe", "Aplicações · Uniformes", "polo", 1, note="Bordado da identificação no peito e cores de acabamento na gola e mangas.")
app_slide("Crachás para guias e coordenadores", "Aplicações · Crachás", "cracha", 1, note="Identificação clara da equipe durante embarques e passeios.")
app_slide("Etiquetas de bagagem", "Aplicações · Etiquetas", "etiqueta", 1, note="Organização no embarque e lembrança da marca durante toda a viagem.")
app_slide("Pasta de viagem e voucher", "Aplicações · Materiais de embarque", "pasta", 1, note="Itinerário, contatos e orientações entregues com cuidado.")
s = new(PAPER)
eyebrow(s, M, 0.95, "Aplicações · Comunicação")
title(s, M, 1.25, 9, "Assinatura de e-mail", 34)
for k, (x, y) in zip("ABC", [(M - 0.15, 1.9), (6.85, 1.9), (6.85, 4.4)]):
    pic(s, MK(f"app_email_{k}"), x, y, 5.4, None)
    text(s, x + 0.3, y + 2.4, 4, 0.3, f"PROPOSTA {k}  ·  {T[k]['name'].upper()}", SANS_SB, 7.5, T[k]["mid"], sp=1.4)
text(s, M, 4.75, 5, 1.2, "Cada mensagem enviada reforça a marca, transmite profissionalismo e facilita o contato com o atendimento.", SERIF, 20, INK, ls=1.05)
app_slide("Materiais promocionais", "Aplicações · Divulgação", "flyer", 1, note="Panfletos e cartazes com o mesmo padrão do Instagram e do site.")

# ================================================================== 06 INSTAGRAM
divider("06", "Novo Instagram", "Um perfil que se explica sozinho, desperta desejo e leva o seguidor até o atendimento.", "praia_aerea")
STATE["section"] = "Instagram"
s = new("#E9E5DE")
eyebrow(s, M, 0.95, "Perfil reposicionado  ·  demonstração na Proposta A")
title(s, M, 1.25, 5.6, "Um perfil que vende antes mesmo da conversa.", 36, h=1.4)
pic(s, MK("ig_perfil"), 6.0, 0.55, 3.45, 6.65)
notes = [("Foto de perfil", "Identificação legível em tamanho pequeno."), ("Biografia", "Quem somos, o que vendemos e o próximo passo."), ("Botões de contato", "Mensagem e WhatsApp sempre à vista."),
         ("Destaques", "Nacionais, internacionais, próximas viagens, pacotes, depoimentos, galeria, dúvidas e contato."), ("Feed", "Sistema visual com fotografia protagonista e um destino por post.")]
for i, (a, b) in enumerate(notes):
    y = 2.85 + i * 0.72
    hline(s, M, y, 5.0)
    text(s, M, y + 0.1, 1.7, 0.3, a.upper(), SANS_SB, 7.5, INK, sp=1.2)
    text(s, M + 1.75, y + 0.08, 3.25, 0.65, b, SANS_L, 10, INK, ls=1.2)
text(s, 9.95, 2.85, 2.8, 2.5, "Os conteúdos, nomes e números exibidos são ilustrativos. O perfil segue a direção visual escolhida pelo cliente.", SANS_L, 9.5, MUTED, ls=1.35)

s = new(PAPER)
eyebrow(s, M, 0.95, "Feed com nove publicações")
title(s, M, 1.25, 4.2, "Um feed que parece uma revista de viagem.", 34, h=1.8)
text(s, M, 3.1, 3.8, 1.8, "Ritmo entre fotografia, frases e conteúdo útil. Nenhuma arte compete com a outra: juntas, formam a marca.", SANS_L, 10.5, MUTED, ls=1.35)
feed = [f"ig_{i:02d}" for i in range(1, 10)]
gw, gh, g = 1.62, 2.03, 0.05
for i, f in enumerate(feed):
    pic(s, MK(f), 5.5 + (i % 3) * (gw + g), 0.62 + (i // 3) * (gh + g), gw, gh, cover=True)
text(s, 10.6, 0.95, 2.1, 5.5, ["LINHA EDITORIAL NO FEED", "", "Destinos", "Experiências", "Pacotes", "Dicas", "Bastidores", "Depoimentos"], SANS_M, 9, MUTED, ls=1.5)

s = new("#E9E5DE")
eyebrow(s, M, 0.95, "Capas de destaques e stories")
title(s, M, 1.25, 8, "Organização que responde antes da pergunta.", 32)
pic(s, MK("ig_destaques"), M - 0.1, 2.0, W - 2 * M + 0.2, 1.5)
pic(s, MK("ig_stories"), 3.2, 3.55, 6.9, 3.6)
text(s, M, 4.0, 2.4, 2.5, ["STORIES", "", "Próximo embarque com link", "Bastidores do planejamento", "Enquetes para descobrir desejos"], SANS_M, 9, MUTED, ls=1.5)

s = new()
eyebrow(s, M, 0.95, "Linha editorial")
title(s, M, 1.25, 8, "Seis categorias, um objetivo: vender viagens.", 34)
ed = [("Destinos", "Despertar o desejo de viajar.", "ig_04"), ("Pacotes", "Apresentar ofertas e vender viagens.", "ig_07"), ("Experiências", "Mostrar momentos e histórias.", "ig_06"),
      ("Bastidores", "Transmitir confiança.", "ig_02"), ("Depoimentos", "Construir credibilidade.", "ig_09"), ("Dicas", "Atrair novos públicos.", "ig_05")]
cw = (W - 2 * M - 0.25 * 5) / 6
for i, (a, b, f) in enumerate(ed):
    x = M + i * (cw + 0.25)
    pic(s, MK(f), x, 2.1, cw, cw * 1.25, cover=True)
    text(s, x, 2.15 + cw * 1.25 + 0.15, 0.5, 0.3, f"{i+1:02d}", SANS_M, 8.5, MUTED)
    text(s, x, 2.15 + cw * 1.25 + 0.42, cw, 0.4, a, SERIF, 19)
    text(s, x, 2.15 + cw * 1.25 + 0.82, cw, 0.6, b, SANS_L, 9.5, MUTED, ls=1.25)
text(s, M, H - 0.85, 10, 0.3, "Depoimentos e bastidores serão produzidos com fotos e falas reais de passageiros e da equipe, mediante autorização.", SANS_L, 8.5, MUTED)

s = new("#1B1B1A", dark=True)
eyebrow(s, M, 0.95, "Exemplos de publicações", "#8C877F")
title(s, M, 1.25, 8, "Artes completas, não apenas frases.", 32, "#F2EFE9")
ex = ["ig_01", "ig_03", "ig_04", "ig_06", "ig_05", "ig_07"]
cw = (W - 2 * M - 0.18 * 5) / 6
for i, f in enumerate(ex):
    pic(s, MK(f), M + i * (cw + 0.18), 2.35, cw, cw * 1.25)
text(s, M, 2.35 + cw * 1.25 + 0.3, W - 2 * M, 0.4, "Seu próximo destino começa aqui  ·  Imagine acordar com essa vista  ·  Existem lugares que precisamos conhecer  ·  Mais uma viagem, mais histórias  ·  5 coisas antes de viajar  ·  Seu próximo embarque tem destino certo", SANS_L, 8.5, "#8C877F", align="c")

s = new(PAPER)
eyebrow(s, M, 0.95, "Carrossel informativo")
title(s, M, 1.25, 8, "Conteúdo útil que é salvo e compartilhado.", 32)
pic(s, MK("ig_carrossel"), M, 2.45, W - 2 * M, None)
text(s, M, 5.55, 7, 0.9, "Carrosséis de dicas atraem quem ainda não conhece a Fama e posicionam a empresa como especialista em organizar viagens.", SANS_L, 10.5, MUTED, ls=1.35)

# ================================================================== 07 ESTRATÉGIA
divider("07", "Estratégia para atrair mais passageiros", "Transformar a comunicação digital em uma estrutura que gera oportunidades comerciais todos os meses.", "baloes")
s = new()
eyebrow(s, M, 0.95, "Frentes de marketing")
title(s, M, 1.25, 9, "Dez frentes para gerar procura de forma organizada.", 34)
st = [("Calendário de destinos", "Divulgação organizada dos próximos embarques."), ("Lançamento de pacotes", "Campanhas com antecipação, prévia e abertura de vagas."),
      ("Conteúdos sazonais", "Férias, feriados, Réveillon e alta temporada."), ("Vídeos curtos", "Reels de destinos, roteiros e chegada aos lugares."),
      ("Depoimentos", "Passageiros reais contando a própria experiência."), ("Acervo de viagens", "Fotografias das viagens anteriores como prova."),
      ("Indicação", "Campanhas para passageiros indicarem amigos e família."), ("Nacionais e internacionais", "Linhas de roteiros com apresentação própria."),
      ("Captação pelo Instagram", "Link, formulário e respostas rápidas para interessados."), ("Integração de canais", "Instagram, site e WhatsApp com o mesmo discurso.")]
cw = (W - 2 * M - 0.3 * 4) / 5
for i, (a, b) in enumerate(st):
    x, y = M + (i % 5) * (cw + 0.3), 2.3 + (i // 5) * 2.15
    hline(s, x, y, cw, INK)
    text(s, x, y + 0.15, 0.6, 0.3, f"{i+1:02d}", SANS_M, 9, MUTED)
    text(s, x, y + 0.45, cw, 0.8, a, SERIF, 19, ls=0.98)
    text(s, x, y + 1.2, cw - 0.1, 0.8, b, SANS_L, 9.5, MUTED, ls=1.3)

s = new(DARK, dark=True)
eyebrow(s, M, 0.95, "Jornada do passageiro", "#8C877F")
title(s, M, 1.25, 10, "Do primeiro olhar à próxima indicação.", 36, "#F2EFE9")
steps = [("Descoberta", "Reels, posts e indicações", "Instagram"), ("Interesse", "Destaques, roteiro e fotos", "Instagram + site"), ("Consulta", "Formulário ou botão de WhatsApp", "Site"),
         ("Atendimento", "Conversa com dados já organizados", "WhatsApp"), ("Reserva", "Confirmação e informações", "WhatsApp"), ("Viagem", "Experiência, fotos e stories", "Equipe + Instagram"), ("Indicação", "Depoimento e campanha de indicação", "Instagram")]
cw = (W - 2 * M) / 7
hline(s, M + 0.15, 3.25, W - 2 * M - cw + 0.0, "#4A4844", 1)
for i, (a, b, c) in enumerate(steps):
    x = M + i * cw
    rect(s, x + 0.05, 3.15, 0.2, 0.2, "#C9B48A" if i in (0, 6) else "#F2EFE9", shape=MSO_SHAPE.OVAL)
    text(s, x, 2.6, cw, 0.3, f"{i+1:02d}", SANS_M, 9, "#7C7A75")
    text(s, x, 3.6, cw - 0.1, 0.5, a, SERIF, 21, "#F2EFE9")
    text(s, x, 4.15, cw - 0.2, 0.8, b, SANS_L, 9.5, "#A8A49C", ls=1.3)
    text(s, x, 5.1, cw - 0.1, 0.3, c.upper(), SANS_SB, 7, "#C9B48A", sp=1.2)
text(s, M, 6.15, 11, 0.4, "Objetivo: cada etapa empurra a seguinte. A comunicação deixa de ser só divulgação e passa a ser uma estrutura comercial.", SANS_L, 10.5, "#D3CEC5")

s = new("#E9E5DE")
eyebrow(s, M, 0.95, "Ecossistema digital")
title(s, M, 1.25, 4.5, "Cada canal com uma função.", 34, h=1.4)
cols = [("Instagram", "Atrai e desperta desejo", "ig_perfil", 2.2), ("Site", "Apresenta roteiros e capta interessados", "site_A", 4.6), ("WhatsApp", "Atende, tira dúvidas e fecha a reserva", None, 0)]
pic(s, MK("ig_perfil"), 5.25, 0.75, 2.4, 4.62)
pic(s, MK("site_A"), 7.75, 1.25, 5.1, 3.49)
for i, (a, b, *_ ) in enumerate(cols):
    x = M + i * 4.1
    hline(s, x, 5.75, 3.7, INK)
    text(s, x, 5.88, 3.7, 0.4, a, SERIF, 22)
    text(s, x, 6.3, 3.7, 0.4, b, SANS_L, 10, MUTED)
    if i < 2: text(s, x + 3.45, 5.88, 0.5, 0.4, "→", SANS_L, 18, "#8A6A3A")
text(s, M, 2.65, 4.2, 2.5, "O seguidor descobre a Fama no Instagram, encontra o roteiro completo no site e chega ao WhatsApp já sabendo o que quer: menos perguntas repetidas, mais conversas com intenção de compra.", SANS_L, 10.5, INK, ls=1.4)

# ================================================================== 08 SITE
divider("08", "Novo site", "Uma vitrine comercial que transmite profissionalismo, segurança e facilidade para encontrar uma viagem.", "ilhas")
STATE["section"] = "Site"


def site_slide(ttl, sub, mk, items, bg="#E9E5DE"):
    s = new(bg)
    eyebrow(s, M, 0.95, sub)
    title(s, M, 1.25, 3.9, ttl, 32, h=1.6)
    for i, it in enumerate(items):
        y = 3.0 + i * 0.4
        hline(s, M, y, 3.6)
        text(s, M, y + 0.08, 3.6, 0.35, it, SANS, 10)
    pic(s, MK(mk), 4.4, 0.75, 8.55, 5.84)
    return s


site_slide("Página inicial", "Site · Desktop", "site_A", ["Banner com fotografia de destino", "Frase institucional", "Botão “Conheça nossos roteiros”", "Viagens nacionais e internacionais", "Próximos embarques", "Depoimentos e diferenciais"])
site_slide("Página de destinos", "Site · Desktop", "site_destinos", ["Fotografias de cada destino", "Categorias e filtros", "Descrição curta", "Acesso aos roteiros disponíveis"])
site_slide("Página de pacote", "Site · Desktop", "site_pacote", ["Destino, datas e duração", "Itinerário dia a dia", "O que está incluso", "Valores e condições", "Disponibilidade", "Consulta pelo WhatsApp"])
s = new("#E9E5DE")
eyebrow(s, M, 0.95, "Site · Institucional e contato")
title(s, M, 1.25, 8, "Quem somos e como falar com a gente.", 32)
pic(s, MK("site_institucional"), M - 0.15, 2.0, 6.25, 4.27)
pic(s, MK("site_contato"), 6.75, 2.0, 6.25, 4.27)
text(s, M, 6.35, 5.8, 0.6, "História, empresa, diferenciais e compromisso com os passageiros.", SANS_L, 10, MUTED)
text(s, 6.9, 6.35, 5.8, 0.6, "WhatsApp, Instagram e formulário de interesse por destino.", SANS_L, 10, MUTED)
s = new(PAPER)
eyebrow(s, M, 0.95, "Site · Mobile")
title(s, M, 1.25, 3.6, "Pensado primeiro para o celular.", 32, h=1.6)
text(s, M, 3.0, 3.4, 2, "A maior parte dos seguidores chega pelo Instagram, no celular. Por isso, cada página é desenhada para leitura rápida e contato em um toque.", SANS_L, 10.5, MUTED, ls=1.4)
pic(s, MK("site_mobile"), 4.2, 0.85, 8.6, 5.71)
text(s, 4.6, 6.6, 8, 0.3, "Início  ·  Página de pacote  ·  Contato", SANS_M, 9, MUTED, align="c")

# ================================================================== 09 AUTOMAÇÕES
divider("09", "Automações e tecnologia", "Atendimento organizado: menos informação perdida, mais oportunidades acompanhadas até a reserva.", "aeroporto")
s = new()
eyebrow(s, M, 0.95, "Fluxo de atendimento")
title(s, M, 1.25, 9, "Do interesse à reserva, sem perder ninguém pelo caminho.", 34)
flow = [("Instagram / Site", "O interessado encontra o roteiro."), ("Formulário de interesse", "Destino, datas e número de pessoas."), ("Captação dos dados", "Informações chegam completas."),
        ("Planilha ou CRM", "Contatos organizados por destino."), ("Atendimento comercial", "Conversa com contexto no WhatsApp."), ("Reserva e acompanhamento", "Confirmação, lembretes e pós-viagem.")]
cw = (W - 2 * M - 0.25 * 5) / 6
for i, (a, b) in enumerate(flow):
    x = M + i * (cw + 0.25)
    r = rect(s, x, 2.45, cw, 2.6, "#1B1B1A" if i in (0, 5) else "#FFFFFF", line=None if i in (0, 5) else LINE)
    c = "#F2EFE9" if i in (0, 5) else INK
    text(s, x + 0.2, 2.65, 0.6, 0.3, f"{i+1:02d}", SANS_M, 9, "#8C877F")
    text(s, x + 0.2, 3.25, cw - 0.4, 0.9, a, SERIF, 16.5, c, ls=0.98)
    text(s, x + 0.2, 4.2, cw - 0.4, 0.8, b, SANS_L, 9.5, "#B9B4AA" if i in (0, 5) else MUTED, ls=1.25)
    if i < 5: text(s, x + cw - 0.02, 3.55, 0.3, 0.4, "›", SANS_L, 20, MUTED, align="c")
text(s, M, 5.55, 11, 0.6, "Recursos e integrações adicionais dependem de escopo e contratação. Ferramentas de terceiros (CRM, plataformas e serviços pagos) não estão incluídas.", SANS_L, 10, MUTED, ls=1.3)

s = new(PAPER)
eyebrow(s, M, 0.95, "Possibilidades")
title(s, M, 1.25, 5, "Tecnologia a serviço do atendimento.", 34, h=1.4)
pos_ = ["Formulário de interesse por destino", "Botão de WhatsApp personalizado", "Catálogo digital de viagens", "Organização de contatos", "Respostas para perguntas frequentes",
        "Integração com ferramentas externas", "Lembretes de embarque", "Comunicação autorizada sobre novas viagens", "Pesquisa de satisfação"]
for i, p in enumerate(pos_):
    x, y = 5.9 + (i % 2) * 3.5, 1.0 + (i // 2) * 0.95
    if i == 8: x = 5.9
    hline(s, x, y, 3.2, INK if i < 2 else LINE)
    text(s, x, y + 0.12, 0.6, 0.3, f"{i+1:02d}", SANS_M, 8.5, MUTED)
    text(s, x + 0.5, y + 0.09, 2.7, 0.7, p, SERIF, 16, ls=1.0)
rect(s, M, 4.3, 4.6, 1.75, "#1B1B1A")
text(s, M + 0.3, 4.5, 4.0, 0.3, "IMPORTANTE", SANS_SB, 7.5, "#C9B48A", sp=1.8)
text(s, M + 0.3, 4.8, 4.0, 1.2, "Recursos e integrações adicionais dependem de escopo e contratação, e são orçados conforme complexidade e ferramentas envolvidas.", SANS_L, 10.5, "#E4DFD6", ls=1.35)

# ================================================================== 10 IMPLANTAÇÃO
STATE["section"] = "Plano de implantação"
s = new()
eyebrow(s, M, 0.95, "10  ·  Plano de implantação")
title(s, M, 1.25, 9, "Seis fases, uma entrega de cada vez.", 36)
ph = [("Diagnóstico", "Análise da marca, concorrentes e posicionamento."), ("Direção criativa", "Aprovação das cores, fontes, conceitos e símbolos."), ("Identidade", "Desenvolvimento da identidade visual definitiva."),
      ("Presença digital", "Repaginação do Instagram e desenvolvimento do site."), ("Estrutura comercial", "Integrações, formulários e automações contratadas."), ("Entrega", "Apresentação dos materiais e orientações de utilização.")]
cw = (W - 2 * M) / 6
for i, (a, b) in enumerate(ph):
    x = M + i * cw
    rect(s, x, 2.6, cw - 0.06, 0.1, INK if i == 0 else ("#8A6A3A" if i == 1 else "#CFC8BC"))
    text(s, x, 2.95, cw, 0.3, f"FASE {i+1:02d}", SANS_SB, 7.5, MUTED, sp=1.6)
    text(s, x, 3.25, cw - 0.2, 0.9, a, SERIF, 22, ls=0.98)
    text(s, x, 4.15, cw - 0.3, 1.0, b, SANS_L, 10, MUTED, ls=1.3)
text(s, M, 5.75, 7, 0.4, "Hoje estamos aqui  →  Fase 02: escolha da direção criativa.", SANS_M, 10.5, "#8A6A3A")
text(s, M, 6.15, 10, 0.4, "Os prazos de cada fase serão definidos na proposta aprovada.", SANS_L, 10, MUTED)

# ================================================================== 11 INVESTIMENTO
divider("11", "Investimento e possibilidades de contratação", "Valores do portfólio Daniel Passos — Estúdio Digital. O escopo definitivo é fechado após a escolha da direção criativa.", "mapa")
STATE["section"] = "Investimento"


def price_row(s, x, y, w, name, price, note="", unit=""):
    hline(s, x, y, w)
    text(s, x, y + 0.1, w * 0.56, 0.35, name, SANS_M, 11)
    if note: text(s, x, y + 0.36, w * 0.58, 0.3, note, SANS_L, 8.5, MUTED)
    text(s, x + w * 0.5, y + 0.05, w * 0.5, 0.4, ((price, {}), (unit, {"font": SANS_L, "size": 9, "color": MUTED})), SERIF, 19, INK, align="r")


s = new()
eyebrow(s, M, 0.95, "Investimento  ·  Pagamento único")
title(s, M, 1.25, 7, "Sites e Instagram", 36)
text(s, 8.0, 1.33, 4.7, 0.6, "Valores publicados no portfólio. Serviços com “a partir de” têm o valor final definido conforme o escopo.", SANS_L, 9.5, MUTED, ls=1.3, align="r")
cx, cw2 = M, 5.75
text(s, cx, 2.25, 4, 0.3, "SITES", SANS_SB, 8, "#8A6A3A", sp=2)
price_row(s, cx, 2.6, cw2, "Essencial", "R$ 499,99", "Página institucional em seções")
price_row(s, cx, 3.3, cw2, "Profissional", "R$ 899,99", "Até 5 páginas e identidade visual digital")
price_row(s, cx, 4.0, cw2, "Personalizado", "a partir de R$ 1.499,99", "Catálogos, configuradores, integrações")
hline(s, cx, 4.7, cw2)
cx2 = 6.95
text(s, cx2, 2.25, 4, 0.3, "INSTAGRAM E POSICIONAMENTO", SANS_SB, 8, "#8A6A3A", sp=2)
price_row(s, cx2, 2.6, cw2, "Repaginação com identidade existente", "R$ 799,99", "Para quem já tem logotipo utilizável")
price_row(s, cx2, 3.3, cw2, "Repaginação completa sem logotipo", "R$ 999,99", "Inclui identidade visual básica para redes")
price_row(s, cx2, 4.0, cw2, "Consultoria de posicionamento", "a partir de R$ 299,99", "Diagnóstico com recomendações práticas")
price_row(s, cx2, 4.7, cw2, "Edição de Reels", "a partir de R$ 149,99", "Por vídeo · material enviado pelo cliente")
hline(s, cx2, 5.4, cw2)
rect(s, M, 5.85, W - 2 * M, 0.8, "#E6E1D8")
text(s, M + 0.3, 5.85, W - 2 * M - 0.6, 0.8, "Repaginação completa inclui identidade visual básica para redes sociais, não um branding corporativo completo.", SANS, 10, INK, anchor="m")

s = new()
eyebrow(s, M, 0.95, "Investimento  ·  Mensalidades")
title(s, M, 1.25, 7, "Serviços recorrentes", 36)
text(s, 8.0, 1.33, 4.7, 0.6, "Cobrados mensalmente, separados dos serviços de pagamento único.", SANS_L, 9.5, MUTED, ls=1.3, align="r")
mens = [("Gestão mensal de conteúdo", "a partir de R$ 499,99", "/mês", ["Até 8 publicações", "Até 4 conjuntos de stories (até 3 telas cada)", "Planejamento, legendas e design", "Calendário de publicação", "1 rodada de ajustes por lote"]),
        ("Gestão mensal ampliada", "a partir de R$ 799,99", "/mês", ["Até 12 publicações", "Até 8 conjuntos de stories", "Planejamento e legendas", "Orientação de posicionamento", "Relatório mensal simples"]),
        ("Manutenção mensal do site", "a partir de R$ 99,99", "/mês", ["Atualizações e ajustes", "Dentro de um escopo definido"])]
cw = (W - 2 * M - 0.35 * 2) / 3
for i, (a, p, u, its) in enumerate(mens):
    x = M + i * (cw + 0.35)
    rect(s, x, 2.25, cw, 4.35, "#1B1B1A" if i == 1 else PAPER, line=None if i == 1 else LINE)
    c = "#F2EFE9" if i == 1 else INK; mc = "#A8A49C" if i == 1 else MUTED
    text(s, x + 0.3, 2.5, cw - 0.6, 0.5, a, SERIF, 21, c)
    text(s, x + 0.3, 3.1, cw - 0.6, 0.6, ((p, {}), (u, {"font": SANS_L, "size": 10, "color": mc})), SERIF, 24, c)
    for j, it in enumerate(its):
        hline(s, x + 0.3, 3.95 + j * 0.42, cw - 0.6, "#3A3936" if i == 1 else LINE)
        text(s, x + 0.3, 4.03 + j * 0.42, cw - 0.6, 0.35, it, SANS_L, 9.5, c)

s = new(PAPER)
eyebrow(s, M, 0.95, "Investimento  ·  Combos de pagamento único")
title(s, M, 1.25, 7, "Combos publicados", 36)
combos = [("Presença Digital", "R$ 1.299,99", "Para quem já tem logotipo", ["Site Essencial", "Repaginação do Instagram", "Até 9 peças iniciais para o feed", "Organização da identidade visual digital"], False),
          ("Marca Completa", "R$ 1.499,99", "Para começar do zero", ["Site Essencial", "Repaginação do Instagram", "Logotipo básico para uso digital", "Paleta de cores e tipografia", "Organização dos destaques", "Até 9 peças iniciais para o feed"], True)]
for i, (a, p, tg, its, d) in enumerate(combos):
    x = M + i * 4.1; cw = 3.8
    rect(s, x, 2.2, cw, 4.45, "#1B1B1A" if d else "#FFFFFF", line=None if d else LINE)
    c = "#F2EFE9" if d else INK; mc = "#A8A49C" if d else MUTED
    text(s, x + 0.3, 2.42, cw, 0.3, tg.upper(), SANS_SB, 7.5, "#C9B48A" if d else MUTED, sp=1.6)
    text(s, x + 0.3, 2.72, cw, 0.5, a, SERIF, 24, c)
    text(s, x + 0.3, 3.25, cw, 0.6, p, SERIF, 30, c)
    for j, it in enumerate(its):
        hline(s, x + 0.3, 4.0 + j * 0.42, cw - 0.6, "#3A3936" if d else LINE)
        text(s, x + 0.3, 4.08 + j * 0.42, cw - 0.6, 0.35, it, SANS_L, 9.5, c)
rect(s, 8.95, 2.2, 3.76, 4.45, "#E6E1D8")
text(s, 9.2, 2.42, 3.3, 0.3, "ATENÇÃO AO ESCOPO", SANS_SB, 7.5, "#8A6A3A", sp=1.6)
text(s, 9.2, 2.78, 3.3, 3.8, ["Os combos não incluem um branding corporativo completo.", "", "A transformação pedida pela Fama (identidade definitiva, aplicações físicas, frota, site com pacotes e automações) pode envolver serviços e entregáveis diferentes dos combos.", "", "Por isso, a proposta final será montada a partir da direção escolhida, com escopo e valores por escrito."], SANS, 10, INK, ls=1.3)

s = new()
eyebrow(s, M, 0.95, "Investimento  ·  Funcionalidades adicionais")
title(s, M, 1.25, 8, "Somadas ao plano de site escolhido", 34)
ad = [("Botão de WhatsApp personalizado", "a partir de R$ 79,99", ""), ("Formulário personalizado", "a partir de R$ 149,99", ""), ("Catálogo digital", "a partir de R$ 199,99", ""), ("Configurador de pedidos", "a partir de R$ 199,99", ""),
      ("Agendamento personalizado", "a partir de R$ 249,99", ""), ("Integração com ferramenta externa", "a partir de R$ 299,99", ""), ("Automação personalizada", "sob consulta", ""), ("Manutenção mensal", "a partir de R$ 99,99", "/mês")]
for i, (a, p, u) in enumerate(ad):
    x, y = M + (i % 2) * 6.2, 2.3 + (i // 2) * 0.88
    price_row(s, x, y, 5.85, a, p, "", u)
text(s, M, 5.95, 11.5, 0.5, "Funcionalidades com APIs, serviços pagos ou ferramentas externas são orçadas considerando esses custos.", SANS_L, 10, MUTED)

s = new(DARK, dark=True)
eyebrow(s, M, 0.95, "Condições", "#8C877F")
title(s, M, 1.25, 10, "Transparência antes de começar.", 38, "#F2EFE9")
cond = [("Escopo definitivo", "Definido após a escolha da direção criativa, com páginas, entregas, ajustes e prazos por escrito."),
        ("Pagamentos separados", "Serviços de pagamento único e mensalidades sempre apresentados separadamente."),
        ("Custos de terceiros", "Domínio, hospedagem, ferramentas pagas e anúncios não estão incluídos, salvo contratação expressa."),
        ("Sem promessas vazias", "Nenhuma garantia de número de vendas, seguidores ou passageiros. O compromisso é com a estrutura e a qualidade.")]
for i, (a, b) in enumerate(cond):
    x, y = M + (i % 2) * 6.2, 2.55 + (i // 2) * 1.75
    hline(s, x, y, 5.8, "#3A3936")
    text(s, x, y + 0.15, 5.8, 0.4, a, SERIF, 22, "#F2EFE9")
    text(s, x, y + 0.65, 5.5, 0.9, b, SANS_L, 10.5, "#A8A49C", ls=1.35)
text(s, M, 6.25, 11, 0.4, "Próximo passo: escolher a direção criativa (A, B ou C) e receber a proposta com o escopo completo.", SANS_M, 10.5, "#C9B48A")

# ================================================================== ENCERRAMENTO
STATE["section"] = "Encerramento"
s = new(DARK, chrome=False)
pic(s, F("nevoa"), 0, 0, W, H, cover=True, pos=(0.5, 0.5))
overlay(s, 0, 0, W, H, "#0B0B0B", 0.25, 0.88, "v")
overlay(s, 0, 0, 7, H, "#0B0B0B", 0.6, 0.0, "h")
title(s, M, 1.2, 9, ["Uma nova marca.", "Novas possibilidades.", "Novos destinos."], 58, "#F5F2EC", h=3.2, ls=1.0)
text(s, M, 4.25, 4, 0.3, "FAMA TURISMO", SANS_SB, 9, "#C9B48A", sp=3)
text(s, M, 4.6, 8, 0.6, "Vamos construir o próximo capítulo dessa história?", SERIF, 24, "#E4DFD6", italic=True)
hline(s, M, 5.75, 3.0, "#5A5853")
text(s, M, 5.9, 5, 0.4, "Daniel Passos", SERIF, 22, "#F5F2EC", italic=True)
text(s, M, 6.35, 6, 0.3, "ESTÚDIO DIGITAL  ·  SITES E POSICIONAMENTO", SANS_M, 8, "#A8A49C", sp=2.2)

# ================================================================== CRÉDITOS
STATE["section"] = "Notas"
s = new(PAPER)
eyebrow(s, M, 0.95, "Notas e créditos")
title(s, M, 1.25, 6, "Sobre os materiais desta apresentação", 28)
notes = [("Mockups", "Todas as aplicações são ilustrativas. “Fama Turismo” aparece como identificação provisória; não há logotipo final nesta etapa."),
         ("Estudos de símbolos", "Caminhos criativos para aprovação estética. O desenvolvimento definitivo será feito por Daniel Passos após a escolha do conceito."),
         ("Concorrentes", "Prints de perfis públicos fornecidos pelo cliente, usados apenas para análise qualitativa da comunicação visual."),
         ("Fotografias", "Imagens do banco Unsplash (Licença Unsplash), usadas como referência. A versão final usará fotos licenciadas ou próprias da empresa."),
         ("Tipografia", "Instrument Serif, Inter Tight, DM Serif Display, Manrope, Plus Jakarta Sans, Inter, Cormorant Garamond e Montserrat (Google Fonts, licença OFL)."),
         ("Conteúdos", "Destinos, roteiros, nomes e contatos nos mockups são exemplos. Valores de viagem não são exibidos: dependem da operação da Fama.")]
for i, (a, b) in enumerate(notes):
    x, y = M + (i % 2) * 6.2, 2.35 + (i // 2) * 1.3
    hline(s, x, y, 5.8)
    text(s, x, y + 0.12, 5.8, 0.3, a.upper(), SANS_SB, 7.5, INK, sp=1.6)
    text(s, x, y + 0.42, 5.7, 0.8, b, SANS_L, 10, MUTED, ls=1.3)

out = os.path.join(ROOT, "Apresentacao_Fama_Turismo.pptx")
prs.save(out)
print("slides:", len(prs.slides), out)
