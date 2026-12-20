"""Gera as páginas HTML de todos os mockups e a lista de renderização (jobs.json)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from theme import T, DECK, foto, topo_svg, route_svg, sun_svg, stripes_svg, MOCK, ROOT
from svgs import bus_svg, polo_svg, icon

BUILD = os.path.join(ROOT, "src", "build")
os.makedirs(BUILD, exist_ok=True)
JOBS = []


def uri(svg):
    import urllib.parse
    return "data:image/svg+xml;utf8," + urllib.parse.quote(svg)


def page(name, body, w, h, css="", bg="transparent"):
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{width:{w}px;height:{h}px;background:{bg};overflow:hidden;-webkit-font-smoothing:antialiased}}
.ph{{background-size:cover;background-position:center}}
.abs{{position:absolute}} .rel{{position:relative}} .flex{{display:flex}} .col{{flex-direction:column}}
.caps{{text-transform:uppercase}}
{css}</style></head><body>{body}</body></html>"""
    p = os.path.join(BUILD, name + ".html")
    open(p, "w").write(html)
    JOBS.append(dict(html=p, out=os.path.join(MOCK, name + ".png"), w=w, h=h))


# ------------------------------------------------------------------ marca provisória (não é logotipo)
def wm(t, color, size=1.0, stack=False, sub=None):
    k = t["key"]; s = size
    sub = sub if sub is not None else color
    if k == "A":
        return (f'<div style="display:inline-flex;flex-direction:{"column" if stack else "row"};align-items:{"flex-start" if stack else "baseline"};gap:{10*s}px;color:{color}">'
                f'<span style="font:{34*s}px \'DM Serif Display\';letter-spacing:.06em">FAMA</span>'
                f'<span style="font:600 {11*s}px Manrope;letter-spacing:.55em;color:{sub}">TURISMO</span></div>')
    if k == "B":
        return (f'<div style="display:inline-flex;align-items:baseline;gap:{8*s}px;color:{color};font-family:\'Plus Jakarta Sans\'">'
                f'<span style="font-weight:800;font-size:{32*s}px;letter-spacing:-.04em">fama</span>'
                f'<span style="font-weight:400;font-size:{32*s}px;letter-spacing:-.03em;color:{sub}">turismo</span></div>')
    return (f'<div style="display:inline-flex;flex-direction:{"column" if stack else "row"};align-items:{"center" if stack else "baseline"};gap:{8*s}px;color:{color}">'
            f'<span style="font:italic 500 {40*s}px \'Cormorant Garamond Medium\';letter-spacing:.01em">Fama</span>'
            f'<span style="font:500 {10.5*s}px \'Montserrat Medium\';letter-spacing:.5em;color:{sub}">TURISMO</span></div>')


# ------------------------------------------------------------------ POSTS 1080x1350
def post(name, t, ph, head, kicker="", layout="full", cta="Conheça o roteiro", extra=""):
    k = t["key"]; W, H = 1080, 1350
    if k == "A":
        if layout == "full":
            body = f"""<div class="rel ph" style="width:{W}px;height:{H}px;background-image:url({foto(ph)})">
<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(23,63,53,0) 35%,rgba(23,63,53,.55) 62%,#173F35 96%)"></div>
<div class="abs" style="left:0;right:0;bottom:0;height:520px;opacity:.5;-webkit-mask:linear-gradient(transparent,#000)"><img src="{uri(topo_svg(1080,520,'#C6A66B',12,7,1.4,.5,[(900,420),(150,600)]))}"></div>
<div class="abs" style="left:84px;top:80px;right:84px;display:flex;justify-content:space-between;align-items:center">{wm(t,'#FAF8F2',1.15,sub='#E9DDC8')}
<span style="font:600 19px Manrope;letter-spacing:.32em;color:#FAF8F2;opacity:.9">{kicker}</span></div>
<div class="abs" style="left:84px;right:120px;bottom:210px;color:#FAF8F2;font:104px/1.02 'DM Serif Display';letter-spacing:-.01em">{head}</div>
<div class="abs" style="left:84px;right:84px;bottom:96px;display:flex;align-items:center;gap:24px;color:#E9DDC8;font:600 22px Manrope;letter-spacing:.24em">
<span style="width:72px;height:2px;background:#C6A66B"></span>{cta.upper()}</div></div>"""
        elif layout == "quote":
            body = f"""<div class="rel" style="width:{W}px;height:{H}px;background:#173F35;overflow:hidden">
<img class="abs" style="left:0;top:0" src="{uri(topo_svg(1080,1350,'#75866A',18,11,1.3,.45,[(820,300),(200,1100)]))}">
<div class="abs" style="left:96px;top:96px;font:600 19px Manrope;letter-spacing:.32em;color:#C6A66B">{kicker}</div>
<div class="abs" style="left:96px;right:110px;top:360px;color:#FAF8F2;font:112px/1.0 'DM Serif Display'">{head}</div>
<div class="abs" style="left:96px;bottom:96px">{wm(t,'#FAF8F2',1.15,sub='#C6A66B')}</div>
<div class="abs" style="right:96px;bottom:100px;width:120px;height:120px;border-radius:60px;border:2px solid #C6A66B;display:flex;align-items:center;justify-content:center;color:#C6A66B;font:40px Manrope">→</div></div>"""
        elif layout == "split":
            body = f"""<div class="rel" style="width:{W}px;height:{H}px;background:#E9DDC8">
<div class="abs ph" style="left:0;top:0;width:{W}px;height:800px;background-image:url({foto(ph)})"></div>
<div class="abs" style="left:84px;top:80px">{wm(t,'#FAF8F2',1.1,sub='#FAF8F2')}</div>
<div class="abs" style="left:84px;top:860px;font:600 19px Manrope;letter-spacing:.32em;color:#75866A">{kicker}</div>
<div class="abs" style="left:84px;right:84px;top:910px;color:#173F35;font:84px/1.04 'DM Serif Display'">{head}</div>
<div class="abs" style="left:84px;right:84px;bottom:84px;display:flex;justify-content:space-between;align-items:center;border-top:2px solid #173F35;padding-top:28px;font:600 21px Manrope;letter-spacing:.22em;color:#173F35"><span>{cta.upper()}</span><span>→</span></div></div>"""
        elif layout == "list":
            items = extra
            lis = "".join(f'<div style="display:flex;gap:34px;align-items:baseline;border-top:1.5px solid rgba(23,63,53,.25);padding:26px 0"><span style="font:44px \'DM Serif Display\';color:#C6A66B;width:56px">{i+1:02d}</span><span style="font:500 36px/1.25 Manrope;color:#173F35">{x}</span></div>' for i, x in enumerate(items))
            body = f"""<div class="rel" style="width:{W}px;height:{H}px;background:#FAF8F2;padding:96px">
<div style="font:600 19px Manrope;letter-spacing:.32em;color:#75866A">{kicker}</div>
<div style="margin:34px 0 50px;color:#173F35;font:88px/1.02 'DM Serif Display'">{head}</div>{lis}
<div class="abs" style="left:96px;bottom:84px">{wm(t,'#173F35',1.0,sub='#75866A')}</div></div>"""
        elif layout == "photo_frame":
            body = f"""<div class="rel" style="width:{W}px;height:{H}px;background:#FAF8F2">
<div class="abs ph" style="left:84px;right:84px;top:84px;height:860px;border-radius:430px 430px 0 0;background-image:url({foto(ph)})"></div>
<div class="abs" style="left:84px;right:84px;top:990px;text-align:center;color:#173F35;font:76px/1.04 'DM Serif Display'">{head}</div>
<div class="abs" style="left:0;right:0;bottom:70px;text-align:center;font:600 18px Manrope;letter-spacing:.32em;color:#75866A">{kicker}</div></div>"""
    elif k == "B":
        body = f"""<div class="rel" style="width:{W}px;height:{H}px;background:#FFFFFF">
<div class="abs ph" style="left:48px;right:48px;top:48px;height:820px;border-radius:36px;background-image:url({foto(ph)});overflow:hidden">
<div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(20,42,67,.35),rgba(20,42,67,0) 40%)"></div>
<img class="abs" style="inset:0;width:100%;height:100%;opacity:.9" src="{uri(route_svg(984,820,'#FFFFFF','#E77B59',.85,grid=False))}">
<div class="abs" style="left:44px;top:40px">{wm(t,'#FFFFFF',1.1,sub='#FFFFFF')}</div>
<div class="abs" style="right:40px;top:40px;background:#E77B59;color:#fff;font:700 20px 'Plus Jakarta Sans';letter-spacing:.06em;padding:14px 24px;border-radius:40px">{kicker}</div></div>
<div class="abs" style="left:80px;right:80px;top:920px;color:#142A43;font:800 78px/1.0 'Plus Jakarta Sans';letter-spacing:-.035em">{head}</div>
<div class="abs" style="left:80px;right:80px;bottom:70px;display:flex;justify-content:space-between;align-items:center">
<span style="font:500 24px Inter;color:#66717D">{cta}</span>
<span style="width:96px;height:96px;border-radius:48px;background:#2864A5;color:#fff;display:flex;align-items:center;justify-content:center;font:40px Inter">↗</span></div></div>"""
    else:
        body = f"""<div class="rel" style="width:{W}px;height:{H}px;background:#FAF5ED;overflow:hidden">
<img class="abs" style="left:-140px;bottom:-10px;width:520px;opacity:.95" src="{uri(sun_svg(520,260,('#EDE0CF','#DB9361','#C46C4D','#642F3B'),rings=4))}">
<div class="abs" style="left:0;right:0;top:70px;text-align:center">{wm(t,'#642F3B',1.15,sub='#C46C4D')}</div>
<div class="abs ph" style="left:200px;right:200px;top:170px;height:740px;border-radius:340px 340px 12px 12px;background-image:url({foto(ph)})"></div>
<div class="abs" style="left:90px;right:90px;top:950px;text-align:center;color:#642F3B;font:italic 500 82px/1.02 'Cormorant Garamond Medium'">{head}</div>
<div class="abs" style="left:0;right:0;bottom:68px;text-align:center;font:500 18px 'Montserrat Medium';letter-spacing:.42em;color:#C46C4D">{kicker}</div></div>"""
    page(name, body, W, H)


# ------------------------------------------------------------------ ÔNIBUS
def bus(name, t):
    page(name, bus_svg(t), 1500, 520)


# ------------------------------------------------------------------ CARTÕES DE VISITA
def cards(name, t):
    k = t["key"]; cw, ch = 700, 400
    if k == "A":
        front = f'<div class="card" style="background:#173F35;overflow:hidden"><img class="abs" style="inset:0" src="{uri(topo_svg(cw,ch,"#C6A66B",10,4,1,.35,[(560,90)]))}"><div class="abs" style="left:56px;bottom:52px">{wm(t,"#FAF8F2",1.3,stack=True,sub="#C6A66B")}</div></div>'
        back = f'''<div class="card" style="background:#FAF8F2;padding:52px 56px;color:#252B29">
<div style="font:30px 'DM Serif Display';color:#173F35">Nome do Consultor</div><div style="font:600 12px Manrope;letter-spacing:.3em;color:#75866A;margin-top:8px">CONSULTOR DE VIAGENS</div>
<div style="position:absolute;left:56px;bottom:52px;font:500 15px/1.9 Manrope">(00) 00000-0000<br>@famaturismo<br>contato@famaturismo</div>
<div style="position:absolute;right:56px;bottom:52px;width:46px;height:46px;border:1.5px solid #C6A66B;border-radius:23px"></div></div>'''
    elif k == "B":
        front = f'<div class="card" style="background:#142A43;overflow:hidden"><img class="abs" style="inset:0" src="{uri(route_svg(cw,ch,"#FFFFFF","#E77B59",.7))}"><div class="abs" style="left:56px;top:52px">{wm(t,"#FFFFFF",1.2,sub="#DCE8F0")}</div></div>'
        back = f'''<div class="card" style="background:#FFFFFF;padding:52px 56px;color:#142A43;font-family:Inter">
<div style="font:800 32px 'Plus Jakarta Sans';letter-spacing:-.03em">Nome do Consultor</div><div style="font:500 16px Inter;color:#2864A5;margin-top:6px">Consultor de viagens</div>
<div style="position:absolute;left:56px;bottom:52px;font:500 16px/1.85 Inter;color:#66717D">(00) 00000-0000<br>@famaturismo</div>
<div style="position:absolute;right:56px;bottom:52px;background:#E77B59;color:#fff;font:700 14px 'Plus Jakarta Sans';padding:10px 18px;border-radius:30px">Viagens ↗</div></div>'''
    else:
        front = f'<div class="card" style="background:#642F3B;overflow:hidden"><img class="abs" style="left:350px;bottom:0;width:340px;transform:translateX(-50%) translateX(0)" src="{uri(sun_svg(340,170,("#DB9361","#C46C4D","#9a4a45"),rings=3))}"><div class="abs" style="left:0;right:0;top:110px;text-align:center">{wm(t,"#FAF5ED",1.5,stack=True,sub="#EDE0CF")}</div></div>'
        back = f'''<div class="card" style="background:#FAF5ED;padding:52px 56px;color:#47372F;text-align:center">
<div style="font:italic 500 38px 'Cormorant Garamond Medium';color:#642F3B;margin-top:40px">Nome do Consultor</div><div style="font:500 12px 'Montserrat Medium';letter-spacing:.35em;color:#C46C4D;margin-top:10px">CONSULTOR DE VIAGENS</div>
<div style="margin-top:46px;font:400 15px/1.9 Montserrat">(00) 00000-0000 · @famaturismo</div></div>'''
    css = f""".card{{position:absolute;width:{cw}px;height:{ch}px;border-radius:10px;box-shadow:0 2px 3px rgba(0,0,0,.18),0 30px 60px -20px rgba(0,0,0,.35)}}"""
    body = f"""<div class="rel" style="width:1340px;height:860px">
<div style="position:absolute;left:580px;top:390px;transform:rotate(-6deg)">{back.replace('class="card"','class="card" ',1)}</div>
<div style="position:absolute;left:40px;top:40px;transform:rotate(3deg)">{front}</div></div>"""
    page(name, body, 1340, 860, css)


# ------------------------------------------------------------------ CARTÃO DE EMBARQUE / VOUCHER
def ticket(name, t):
    k = t["key"]
    fd, ft = t["disp"], t["text"]
    dark, mid, light, acc, bg, ink = t["dark"], t["mid"], t["light"], t["accent"], t["bg"], t["ink"]
    if k == "A": h1 = f"font:44px '{fd}'"; lab = f"font:600 12px {ft};letter-spacing:.28em"
    elif k == "B": h1 = f"font:800 44px '{fd}';letter-spacing:-.03em"; lab = f"font:600 12px {ft};letter-spacing:.14em"
    else: h1 = f"font:italic 500 50px 'Cormorant Garamond Medium'"; lab = f"font:500 11px 'Montserrat Medium';letter-spacing:.32em"
    pattern = {"A": topo_svg(380, 420, acc, 10, 2, 1, .45, [(300, 80)]), "B": route_svg(380, 420, "#FFFFFF", acc, .8),
               "C": sun_svg(380, 190, (acc, mid, "#8a4040"), rings=3)}[k]
    patpos = "inset:0" if k != "C" else "left:0;bottom:0"
    field = lambda l, v: f'<div><div style="{lab};color:{mid};text-transform:uppercase">{l}</div><div style="font:600 22px {ft};color:{ink};margin-top:8px">{v}</div></div>'
    body = f"""<div class="rel" style="width:1300px;height:560px;padding:50px">
<div class="rel flex" style="width:1180px;height:440px;border-radius:18px;background:{bg};box-shadow:0 2px 3px rgba(0,0,0,.12),0 40px 70px -30px rgba(0,0,0,.4);overflow:hidden">
<div style="flex:1;padding:44px 50px;position:relative">
<div class="flex" style="justify-content:space-between;align-items:center">{wm(t,dark,1.0,sub=mid)}<span style="{lab};color:{mid}">CARTÃO DE EMBARQUE</span></div>
<div class="flex" style="align-items:center;gap:34px;margin-top:46px">
<div><div style="{lab};color:{mid}">SAÍDA</div><div style="{h1};color:{dark}">Salvador</div></div>
<div style="flex:1;border-top:2px dashed {acc};position:relative;top:14px"></div>
<div style="text-align:right"><div style="{lab};color:{mid}">DESTINO</div><div style="{h1};color:{dark}">Chapada Diamantina</div></div></div>
<div class="flex" style="gap:58px;margin-top:52px">{field('Passageiro','Nome do Passageiro')}{field('Data','00/00')}{field('Embarque','00h00')}{field('Poltrona','00')}</div></div>
<div style="width:2px;background:repeating-linear-gradient({light} 0 10px,transparent 10px 20px);margin:20px 0"></div>
<div style="width:380px;background:{dark};position:relative;overflow:hidden">
<img class="abs" style="{patpos}" src="{uri(pattern)}">
<div class="abs" style="left:40px;top:44px;{lab};color:{light}">PROGRAMA DE VIAGEM</div>
<div class="abs" style="left:40px;bottom:44px;right:40px;color:{bg};{h1.replace('44px','34px').replace('50px','40px')}">A experiência começa antes do embarque.</div></div></div></div>"""
    page(name, body, 1300, 560)


# ------------------------------------------------------------------ SITE (HOME) POR DIREÇÃO
def browser(inner, w=1440, h=900, url="Fama Turismo · Viagens e Excursões"):
    return f"""<div style="width:{w}px;border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.1),0 50px 90px -30px rgba(0,0,0,.45)">
<div style="height:46px;background:#ECEAE6;display:flex;align-items:center;padding:0 18px;gap:8px">
<i style="width:12px;height:12px;border-radius:6px;background:#E2665B"></i><i style="width:12px;height:12px;border-radius:6px;background:#E9B949"></i><i style="width:12px;height:12px;border-radius:6px;background:#69B959"></i>
<div style="margin:0 auto;width:460px;height:28px;border-radius:8px;background:#fff;font:500 13px Inter;color:#777;display:flex;align-items:center;justify-content:center">🔒 {url}</div></div>
<div style="height:{h}px;overflow:hidden;position:relative">{inner}</div></div>"""


def site_home(name, t):
    k = t["key"]
    dark, mid, light, acc, bg, ink = t["dark"], t["mid"], t["light"], t["accent"], t["bg"], t["ink"]
    nav = ["Destinos", "Nacionais", "Internacionais", "Próximos embarques", "Sobre"]
    if k == "A":
        cardsh = "".join(f'''<div style="flex:1"><div class="ph" style="height:250px;border-radius:200px 200px 4px 4px;background-image:url({foto(p)})"></div>
<div style="font:600 12px Manrope;letter-spacing:.28em;color:#75866A;margin-top:18px">{c}</div><div style="font:28px 'DM Serif Display';color:#173F35;margin-top:6px">{n}</div></div>''' for p, c, n in [("cachoeira", "NACIONAL", "Chapada Diamantina"), ("praia", "NACIONAL", "Litoral Nordeste"), ("lisboa", "INTERNACIONAL", "Portugal"), ("lago", "INTERNACIONAL", "Patagônia")])
        inner = f"""<div style="background:#FAF8F2;height:100%">
<div class="rel ph" style="height:610px;background-image:url({foto('vale')})"><div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(23,63,53,.85),rgba(23,63,53,.1) 70%)"></div>
<div class="abs flex" style="left:64px;right:64px;top:30px;justify-content:space-between;align-items:center">{wm(t,'#FAF8F2',1.0,sub='#E9DDC8')}
<div class="flex" style="gap:34px;font:500 15px Manrope;color:#FAF8F2">{''.join(f'<span>{n}</span>' for n in nav)}</div>
<span style="border:1.5px solid #C6A66B;color:#FAF8F2;font:600 14px Manrope;padding:11px 20px;border-radius:30px">WhatsApp</span></div>
<div class="abs" style="left:64px;top:190px;width:640px;color:#FAF8F2"><div style="font:600 13px Manrope;letter-spacing:.32em;color:#C6A66B">VIAGENS NACIONAIS E INTERNACIONAIS</div>
<div style="font:76px/1.02 'DM Serif Display';margin:20px 0 26px">A experiência começa antes do embarque.</div>
<span style="display:inline-block;background:#C6A66B;color:#173F35;font:700 15px Manrope;padding:17px 30px;border-radius:40px">Conheça nossos roteiros →</span></div></div>
<div style="padding:54px 64px"><div class="flex" style="justify-content:space-between;align-items:end;margin-bottom:28px"><div style="font:44px 'DM Serif Display';color:#173F35">Próximos destinos</div><span style="font:600 14px Manrope;color:#75866A;letter-spacing:.2em">VER TODOS →</span></div>
<div class="flex" style="gap:26px">{cardsh}</div></div></div>"""
    elif k == "B":
        cardsh = "".join(f'''<div style="flex:1;border-radius:22px;background:#fff;box-shadow:0 12px 30px -14px rgba(20,42,67,.35);overflow:hidden">
<div class="ph rel" style="height:190px;background-image:url({foto(p)})"><span class="abs" style="left:14px;top:14px;background:#fff;color:#142A43;font:700 12px 'Plus Jakarta Sans';padding:7px 12px;border-radius:20px">{c}</span></div>
<div style="padding:18px 20px"><div style="font:800 21px 'Plus Jakarta Sans';color:#142A43;letter-spacing:-.02em">{n}</div><div class="flex" style="justify-content:space-between;margin-top:10px;font:500 14px Inter;color:#66717D"><span>{d}</span><span style="color:#E77B59;font-weight:600">Consultar ↗</span></div></div></div>''' for p, c, n, d in [("rio", "Nacional", "Rio de Janeiro", "4 dias"), ("ilhas", "Nacional", "Litoral Nordeste", "5 dias"), ("paris", "Internacional", "Paris", "8 dias"), ("lisboa", "Internacional", "Lisboa", "7 dias")])
        inner = f"""<div style="background:#F4F8FB;height:100%">
<div class="flex" style="height:84px;padding:0 64px;align-items:center;justify-content:space-between;background:#fff">{wm(t,'#142A43',.95,sub='#2864A5')}
<div class="flex" style="gap:30px;font:500 15px Inter;color:#142A43">{''.join(f'<span>{n}</span>' for n in nav)}</div>
<span style="background:#142A43;color:#fff;font:600 14px Inter;padding:12px 22px;border-radius:30px">Falar no WhatsApp</span></div>
<div class="rel ph" style="margin:0 32px;height:500px;border-radius:30px;background-image:url({foto('aviao')});overflow:hidden">
<div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(20,42,67,.82),rgba(20,42,67,.05) 75%)"></div>
<img class="abs" style="inset:0;width:100%;height:100%" src="{uri(route_svg(1376,500,'#FFFFFF','#E77B59',.6,grid=False))}">
<div class="abs" style="left:56px;top:76px;width:660px;color:#fff"><span style="background:#E77B59;font:700 13px 'Plus Jakarta Sans';padding:9px 16px;border-radius:20px;letter-spacing:.04em">NACIONAIS E INTERNACIONAIS</span>
<div style="font:800 66px/1.02 'Plus Jakarta Sans';letter-spacing:-.04em;margin:24px 0 18px">Seu próximo destino começa aqui.</div>
<div style="font:400 19px/1.5 Inter;opacity:.85;width:520px">Roteiros organizados, embarque tranquilo e atendimento do primeiro contato até a volta.</div></div>
<div class="abs flex" style="left:56px;bottom:40px;background:#fff;border-radius:18px;padding:10px;gap:10px;align-items:center;font:500 15px Inter;color:#66717D">
<span style="padding:12px 22px;border-right:1px solid #DCE8F0">📍 Para onde?</span><span style="padding:12px 22px;border-right:1px solid #DCE8F0">📅 Quando?</span><span style="background:#2864A5;color:#fff;font-weight:600;padding:14px 24px;border-radius:12px">Conheça nossos roteiros</span></div></div>
<div style="padding:40px 64px"><div class="flex" style="justify-content:space-between;align-items:end;margin-bottom:24px"><div style="font:800 36px 'Plus Jakarta Sans';letter-spacing:-.03em;color:#142A43">Próximos embarques</div><span style="font:600 15px Inter;color:#2864A5">Ver todos →</span></div>
<div class="flex" style="gap:22px">{cardsh}</div></div></div>"""
    else:
        cardsh = "".join(f'''<div style="flex:1;text-align:center"><div class="ph" style="height:260px;border-radius:8px;background-image:url({foto(p)})"></div>
<div style="font:italic 500 30px 'Cormorant Garamond Medium';color:#642F3B;margin-top:16px">{n}</div><div style="font:500 11px 'Montserrat Medium';letter-spacing:.32em;color:#C46C4D;margin-top:6px">{c}</div></div>''' for p, c, n in [("rua", "CULTURA", "Cidades históricas"), ("passarela", "LITORAL", "Praias do Nordeste"), ("baloes", "EXPERIÊNCIAS", "Roteiros especiais"), ("estrada", "AVENTURA", "Grandes paisagens")])
        inner = f"""<div style="background:#FAF5ED;height:100%">
<div class="flex" style="height:92px;padding:0 64px;align-items:center;justify-content:space-between;border-bottom:1px solid #EDE0CF">
<div class="flex" style="gap:30px;font:500 13px 'Montserrat Medium';letter-spacing:.14em;color:#47372F">{''.join(f'<span>{n.upper()}</span>' for n in nav[:3])}</div>
{wm(t,'#642F3B',1.0,sub='#C46C4D')}
<div class="flex" style="gap:30px;font:500 13px 'Montserrat Medium';letter-spacing:.14em;color:#47372F;align-items:center"><span>SOBRE</span><span style="background:#642F3B;color:#FAF5ED;padding:12px 20px;border-radius:30px">WHATSAPP</span></div></div>
<div class="flex" style="height:520px">
<div style="width:620px;padding:86px 0 0 64px;position:relative;overflow:hidden"><div style="font:500 12px 'Montserrat Medium';letter-spacing:.4em;color:#C46C4D">EXPERIÊNCIAS · CULTURA · MEMÓRIAS</div>
<div style="font:italic 500 76px/1.0 'Cormorant Garamond Medium';color:#642F3B;margin:24px 0 30px">Viajar é viver novas histórias.</div>
<span style="display:inline-block;border-bottom:1.5px solid #642F3B;color:#642F3B;font:600 14px 'Montserrat SemiBold';letter-spacing:.18em;padding-bottom:8px">CONHEÇA NOSSOS ROTEIROS →</span>
<img class="abs" style="left:64px;bottom:0;width:300px" src="{uri(stripes_svg(300,60,('#642F3B','#C46C4D','#DB9361')))}"></div>
<div class="ph" style="flex:1;margin:0 64px 0 0;border-radius:0 0 300px 300px;background-image:url({foto('por_do_sol')})"></div></div>
<div style="padding:40px 64px"><div style="text-align:center;font:italic 500 40px 'Cormorant Garamond Medium';color:#642F3B;margin-bottom:26px">Destinos para viver</div>
<div class="flex" style="gap:26px">{cardsh}</div></div></div>"""
    page(name, f'<div style="padding:40px 60px 80px">{browser(inner)}</div>', 1560, 1066)


# ------------------------------------------------------------------ ELEMENTOS GRÁFICOS
def elements(name, t):
    k = t["key"]
    if k == "A":
        tiles = [f'<div class="tile" style="background:#173F35"><img src="{uri(topo_svg(400,400,"#C6A66B",12,1,1.3,.7,[(260,150)]))}"></div>',
                 f'<div class="tile" style="background:#E9DDC8;display:flex;align-items:center;justify-content:center"><div style="width:200px;height:290px;border-radius:100px 100px 0 0;border:2px solid #173F35"></div></div>',
                 f'<div class="tile" style="background:#FAF8F2;display:flex;align-items:center;justify-content:center">{icon("compass","#173F35",180,1.6)}</div>',
                 f'<div class="tile" style="background:#75866A;display:flex;align-items:center;justify-content:center;gap:16px;flex-direction:column"><div style="width:220px;height:2px;background:#E9DDC8"></div><div style="font:600 14px Manrope;letter-spacing:.4em;color:#FAF8F2">12°33′S · 41°23′W</div><div style="width:220px;height:2px;background:#E9DDC8"></div></div>']
    elif k == "B":
        tiles = [f'<div class="tile" style="background:#142A43"><img src="{uri(route_svg(400,400,"#FFFFFF","#E77B59",.9))}"></div>',
                 f'<div class="tile" style="background:#DCE8F0;display:flex;flex-direction:column;gap:14px;align-items:flex-start;justify-content:center;padding:40px"><span class="pill" style="background:#E77B59">Próximos embarques</span><span class="pill" style="background:#2864A5">Internacional</span><span class="pill" style="background:#142A43">Vagas abertas ↗</span></div>',
                 f'<div class="tile" style="background:#2864A5;display:flex;align-items:center;justify-content:center">{icon("plane","#FFFFFF",170,1.8)}</div>',
                 f'<div class="tile" style="background:#fff;display:flex;align-items:center;justify-content:center"><div style="font:800 120px \'Plus Jakarta Sans\';color:#142A43;letter-spacing:-.05em">↗</div></div>']
    else:
        tiles = [f'<div class="tile" style="background:#642F3B;display:flex;align-items:flex-end;justify-content:center"><img style="width:340px" src="{uri(sun_svg(340,170,("#DB9361","#C46C4D","#8a4040","#642F3B"),rings=4))}"></div>',
                 f'<div class="tile" style="background:#EDE0CF;display:flex;align-items:center;justify-content:center"><img style="width:300px;height:150px" src="{uri(stripes_svg(300,150,("#642F3B","#C46C4D","#DB9361"),.6))}"></div>',
                 f'<div class="tile" style="background:#FAF5ED;display:flex;align-items:center;justify-content:center">{icon("seal","#642F3B",230,1.4)}</div>',
                 f'<div class="tile" style="background:#C46C4D;display:flex;align-items:center;justify-content:center"><div style="font:italic 500 92px \'Cormorant Garamond Medium\';color:#FAF5ED">&amp;</div></div>']
    css = """.tile{width:400px;height:400px;overflow:hidden;position:relative}.tile img{display:block}
.pill{color:#fff;font:700 22px 'Plus Jakarta Sans';padding:14px 24px;border-radius:40px}"""
    page(name, f'<div style="display:grid;grid-template-columns:400px 400px;gap:16px">{"".join(tiles)}</div>', 816, 816, css)


if __name__ == "__main__":
    import extra  # noqa: registra demais mockups
    for k, t in T.items():
        heads = {"A": ("Imagine acordar com essa vista.", "CHAPADA DIAMANTINA", "cachoeira2"),
                 "B": ("Seu próximo destino começa aqui.", "Vagas abertas", "aviao"),
                 "C": ("Existem lugares que precisamos conhecer pelo menos uma vez.", "EXPERIÊNCIAS FAMA", "baloes")}[k]
        post(f"post_{k}", t, heads[2], heads[0], heads[1])
        bus(f"onibus_{k}", t)
        cards(f"cartoes_{k}", t)
        ticket(f"embarque_{k}", t)
        site_home(f"site_{k}", t)
        elements(f"elementos_{k}", t)
    extra.build(sys.modules[__name__])
    json.dump(JOBS, open(os.path.join(BUILD, "jobs.json"), "w"), indent=0)
    print(len(JOBS), "jobs")
