"""Mockups complementares: Instagram, site (páginas internas e mobile), aplicações e estudos de símbolos."""
import os
from theme import T, foto, topo_svg, route_svg, sun_svg, stripes_svg, MOCK, SIMB
from svgs import polo_svg, icon, symbols, symbol_svg

A = T["A"]


def png(name):
    return "file://" + os.path.join(MOCK, name + ".png")


def phone(inner, w=390, h=844, scale=1.0):
    return f"""<div style="width:{w+28}px;height:{h+28}px;border-radius:62px;background:#0d0d0d;padding:14px;box-shadow:0 0 0 2px #2b2b2b inset,0 50px 80px -30px rgba(0,0,0,.55);position:relative">
<div style="width:{w}px;height:{h}px;border-radius:48px;overflow:hidden;position:relative;background:#fff">{inner}
<div style="position:absolute;top:11px;left:50%;transform:translateX(-50%);width:118px;height:34px;border-radius:20px;background:#0d0d0d"></div></div></div>"""


def status(color="#111"):
    return f'<div style="height:50px;display:flex;justify-content:space-between;align-items:center;padding:6px 30px 0;font:600 15px Inter;color:{color}"><span>9:41</span><span style="letter-spacing:2px">▮▮▮ ◔</span></div>'


def build(m):
    post, page, wm, uri, browser = m.post, m.page, m.wm, m.uri, m.browser

    # ------------------------------------------------------------ FEED (Direção A)
    feed = [
        ("ig_01", "vale", "Seu próximo destino começa aqui.", "NOVOS DESTINOS", "full"),
        ("ig_02", None, "Mais que viagens, experiências.", "FAMA TURISMO", "quote"),
        ("ig_03", "praia", "Imagine acordar com essa vista.", "LITORAL NORDESTE", "split"),
        ("ig_04", "cachoeira", "Existem lugares que precisamos conhecer pelo menos uma vez.", "NATUREZA", "full"),
        ("ig_05", None, "5 coisas para organizar antes de viajar.", "DICAS DE VIAGEM", "list"),
        ("ig_06", "amigos", "Mais uma viagem, mais histórias para contar.", "EXPERIÊNCIAS", "photo_frame"),
        ("ig_07", "onibus_noite", "Seu próximo embarque tem destino certo.", "PRÓXIMOS EMBARQUES", "split"),
        ("ig_08", "lisboa", "Novos destinos. Novas histórias.", "INTERNACIONAL", "full"),
        ("ig_09", "trilha", "O mundo é maior quando você decide explorá-lo.", "AVENTURA", "photo_frame"),
    ]
    tips = ["Documentos pessoais em dia", "Horário e local de embarque", "Bagagem pensada para o destino", "Medicamentos e itens pessoais", "Contatos do atendimento à mão"]
    for n, ph, h, k, lay in feed:
        post(n, A, ph, h, k, lay, extra=tips if lay == "list" else "")

    # perfil
    hl = [("Nacionais", "pin"), ("Internac.", "globe"), ("Próximas", "calendar"), ("Pacotes", "bag"), ("Depoim.", "star")]
    hls = "".join(f'<div style="text-align:center;width:66px"><div style="width:64px;height:64px;border-radius:32px;border:1.5px solid #d6d6d6;padding:3px"><div style="width:100%;height:100%;border-radius:30px;background:#173F35;display:flex;align-items:center;justify-content:center">{icon(i,"#C6A66B",28,1.6)}</div></div><div style="font:500 11px Inter;color:#111;margin-top:6px">{l}</div></div>' for l, i in hl)
    grid = "".join(f'<div style="aspect-ratio:3/4;background:url({png(n)}) center/cover"></div>' for n, *_ in feed)
    prof = f"""{status()}<div style="display:flex;justify-content:space-between;align-items:center;padding:4px 18px 10px;font:700 20px Inter;color:#111"><span>‹ &nbsp;famaturismo</span><span>⋯</span></div>
<div style="display:flex;align-items:center;gap:22px;padding:6px 18px">
<div style="width:86px;height:86px;border-radius:43px;background:linear-gradient(45deg,#C6A66B,#173F35);padding:3px"><div style="width:100%;height:100%;border-radius:42px;background:#173F35;border:3px solid #fff;display:flex;align-items:center;justify-content:center"><span style="font:17px 'DM Serif Display';color:#FAF8F2;letter-spacing:.06em">FAMA</span></div></div>
<div><div style="font:700 15px Inter;color:#111">FAMA TURISMO</div><div style="font:400 13px Inter;color:#777;margin-top:2px">Agência de viagens</div></div></div>
<div style="padding:10px 18px;font:400 13.5px/1.42 Inter;color:#111">A experiência começa antes do embarque.<br>Viagens nacionais e internacionais<br>Excursões organizadas do início ao fim<br>↓ Próximos embarques e reservas<br><span style="color:#00376B;font-weight:600">🔗 Roteiros, datas e atendimento</span></div>
<div style="display:flex;gap:6px;padding:4px 18px 12px"><span style="flex:1;background:#173F35;color:#fff;font:600 13px Inter;padding:8px;border-radius:8px;text-align:center">Seguir</span><span style="flex:1;background:#efefef;font:600 13px Inter;padding:8px;border-radius:8px;text-align:center">Mensagem</span><span style="flex:1;background:#efefef;font:600 13px Inter;padding:8px;border-radius:8px;text-align:center">WhatsApp</span></div>
<div style="display:flex;gap:10px;padding:4px 14px 14px">{hls}</div>
<div style="display:flex;justify-content:space-around;border-top:1px solid #eee;padding:10px 0;font:16px Inter">▦ <span style="opacity:.35">▷</span> <span style="opacity:.35">◎</span></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2px">{grid}</div>"""
    page("ig_perfil", f'<div style="padding:30px 40px 60px">{phone(prof)}</div>', 498, 960)

    # capas de destaques
    allhl = [("Nacionais", "pin"), ("Internacionais", "globe"), ("Próximas viagens", "calendar"), ("Pacotes", "bag"), ("Depoimentos", "star"), ("Galeria", "camera"), ("Dúvidas", "question"), ("Contato", "chat")]
    hcov = "".join(f'<div style="text-align:center;width:180px"><div style="width:168px;height:168px;margin:0 auto;border-radius:84px;border:2px solid #C6A66B;padding:7px"><div style="width:100%;height:100%;border-radius:80px;background:{"#173F35" if i%2==0 else "#E9DDC8"};display:flex;align-items:center;justify-content:center">{icon(ic,"#C6A66B" if i%2==0 else "#173F35",70,1.6)}</div></div><div style="font:600 17px Manrope;color:#252B29;margin-top:16px">{l}</div></div>' for i, (l, ic) in enumerate(allhl))
    page("ig_destaques", f'<div style="display:flex;gap:22px;padding:20px">{hcov}</div>', 1640, 260)

    # stories
    def story(ph, body):
        return f'<div style="width:390px;height:844px;position:relative;background:url({foto(ph)}) center/cover">{body}</div>'
    s1 = story("vale", f"""<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(23,63,53,.6),rgba(23,63,53,0) 30%,rgba(23,63,53,0) 50%,rgba(23,63,53,.95))"></div>
<div style="position:absolute;left:16px;right:16px;top:56px;height:3px;background:rgba(255,255,255,.4);border-radius:2px"><div style="width:40%;height:100%;background:#fff"></div></div>
<div style="position:absolute;left:16px;top:72px;display:flex;gap:8px;align-items:center;font:600 13px Inter;color:#fff"><span style="width:30px;height:30px;border-radius:15px;background:#173F35;border:1px solid #C6A66B"></span>famaturismo</div>
<div style="position:absolute;left:28px;right:28px;bottom:170px;color:#FAF8F2"><div style="font:600 11px Manrope;letter-spacing:.3em;color:#C6A66B">PRÓXIMO EMBARQUE</div><div style="font:46px/1.02 'DM Serif Display';margin-top:12px">Chapada Diamantina</div><div style="font:500 14px Manrope;margin-top:12px;opacity:.85">Roteiro completo · vagas abertas</div></div>
<div style="position:absolute;left:50%;bottom:80px;transform:translateX(-50%);background:#fff;color:#173F35;font:700 14px Manrope;padding:12px 22px;border-radius:12px">🔗 VER ROTEIRO</div>""")
    s2 = story("mapa", f"""<div style="position:absolute;inset:0;background:url({foto('mapa')}) center 85%/240% "></div><div style="position:absolute;inset:0;background:rgba(250,248,242,.12)"></div>
<div style="position:absolute;left:16px;right:16px;top:56px;height:3px;background:rgba(255,255,255,.4)"><div style="width:65%;height:100%;background:#fff"></div></div>
<div style="position:absolute;left:28px;top:110px;background:#FAF8F2;padding:16px 20px;border-radius:4px;max-width:280px"><div style="font:600 11px Manrope;letter-spacing:.3em;color:#75866A">BASTIDORES</div><div style="font:30px/1.05 'DM Serif Display';color:#173F35;margin-top:8px">Cada roteiro é planejado antes de você embarcar.</div></div>""")
    s3 = story("praia", f"""<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,0) 40%)"></div>
<div style="position:absolute;left:16px;right:16px;top:56px;height:3px;background:rgba(255,255,255,.4)"><div style="width:90%;height:100%;background:#fff"></div></div>
<div style="position:absolute;left:40px;right:40px;top:300px;background:#fff;border-radius:18px;padding:22px;box-shadow:0 10px 30px rgba(0,0,0,.25)"><div style="font:24px/1.1 'DM Serif Display';color:#173F35;text-align:center">Qual será o seu próximo destino?</div>
<div style="margin-top:16px;border:1.5px solid #e3e3e3;border-radius:12px;padding:12px;font:700 15px Manrope;color:#173F35;text-align:center">LITORAL</div><div style="margin-top:8px;border:1.5px solid #e3e3e3;border-radius:12px;padding:12px;font:700 15px Manrope;color:#173F35;text-align:center">SERRA E NATUREZA</div></div>""")
    page("ig_stories", f'<div style="display:flex;gap:46px;padding:30px 40px 70px">{phone(s1)}{phone(s2)}{phone(s3)}</div>', 1460, 970)

    # carrossel (slides 540x675 cada)
    def cslide(i, t, body):
        return f'<div style="width:540px;height:675px;position:relative;overflow:hidden;flex:none;{t}">{body}</div>'
    slides = [cslide(0, "background:#173F35", f'<img style="position:absolute;inset:0" src="{uri(topo_svg(540,675,"#75866A",14,4,1,.5,[(420,160)]))}"><div style="position:absolute;left:46px;top:46px;font:600 11px Manrope;letter-spacing:.3em;color:#C6A66B">DICAS DE VIAGEM</div><div style="position:absolute;left:46px;right:46px;top:200px;font:58px/1.0 \'DM Serif Display\';color:#FAF8F2">5 coisas para organizar antes de viajar.</div><div style="position:absolute;left:46px;bottom:46px;font:600 12px Manrope;letter-spacing:.28em;color:#E9DDC8">ARRASTE →</div>')]
    for i, tip in enumerate(tips):
        bgc, fg = ("#FAF8F2", "#173F35") if i % 2 == 0 else ("#E9DDC8", "#173F35")
        slides.append(cslide(i + 1, f"background:{bgc}", f'<div style="position:absolute;left:46px;top:46px;font:120px \'DM Serif Display\';color:#C6A66B;line-height:1">{i+1:02d}</div><div style="position:absolute;left:46px;right:46px;top:260px;font:44px/1.05 \'DM Serif Display\';color:{fg}">{tip}</div><div style="position:absolute;left:46px;right:60px;top:400px;height:1.5px;background:#C6A66B"></div><div style="position:absolute;left:46px;bottom:46px">{wm(A,fg,.7,sub="#75866A")}</div><div style="position:absolute;right:46px;bottom:46px;font:600 12px Manrope;color:#75866A">{i+2}/6</div>'))
    page("ig_carrossel", f'<div style="display:flex;gap:18px">{"".join(slides)}</div>', 540 * 6 + 18 * 5, 675)

    # ------------------------------------------------------------ SITE — páginas internas (Direção A)
    def nav(dark=False):
        c = "#FAF8F2" if dark else "#173F35"
        return f"""<div style="display:flex;justify-content:space-between;align-items:center;padding:28px 64px;{'' if dark else 'background:#FAF8F2;border-bottom:1px solid #E9DDC8'}">{wm(A,c,1.0,sub='#C6A66B' if dark else '#75866A')}
<div style="display:flex;gap:34px;font:500 15px Manrope;color:{c}"><span>Destinos</span><span>Nacionais</span><span>Internacionais</span><span>Próximos embarques</span><span>Sobre</span><span>Contato</span></div>
<span style="background:#173F35;color:#FAF8F2;font:600 14px Manrope;padding:11px 20px;border-radius:30px;{'border:1.5px solid #C6A66B' if dark else ''}">WhatsApp</span></div>"""

    dests = [("cachoeira", "NATUREZA · NACIONAL", "Chapada Diamantina", "Cachoeiras, trilhas e mirantes no coração da Bahia."),
             ("praia", "LITORAL · NACIONAL", "Litoral Nordeste", "Águas claras, piscinas naturais e dias de sol."),
             ("rio", "CIDADES · NACIONAL", "Rio de Janeiro", "Cartões-postais, praias e cultura carioca."),
             ("lisboa", "CULTURA · INTERNACIONAL", "Portugal", "Cidades históricas, gastronomia e história."),
             ("lago", "AVENTURA · INTERNACIONAL", "Patagônia", "Lagos, montanhas e paisagens de tirar o fôlego."),
             ("paris", "CIDADES · INTERNACIONAL", "Paris", "Arte, arquitetura e experiências inesquecíveis.")]
    dc = "".join(f'''<div><div style="height:250px;border-radius:4px;background:url({foto(p)}) center/cover"></div><div style="font:600 11px Manrope;letter-spacing:.26em;color:#75866A;margin-top:16px">{c}</div>
<div style="font:30px 'DM Serif Display';color:#173F35;margin-top:6px">{n}</div><div style="font:400 15px/1.5 Manrope;color:#55605b;margin-top:6px">{d}</div><div style="font:700 13px Manrope;letter-spacing:.18em;color:#173F35;margin-top:12px">VER ROTEIROS →</div></div>''' for p, c, n, d in dests)
    tabs = "".join(f'<span style="padding:10px 20px;border-radius:30px;font:600 14px Manrope;{"background:#173F35;color:#FAF8F2" if i==0 else "border:1px solid #cfc4b0;color:#173F35"}">{x}</span>' for i, x in enumerate(["Todos", "Nacionais", "Internacionais", "Praias", "Serra", "Natureza", "Cidades"]))
    inner = f"""<div style="background:#FAF8F2;height:100%">{nav()}
<div style="padding:46px 64px 0"><div style="font:600 13px Manrope;letter-spacing:.32em;color:#75866A">DESTINOS</div><div style="display:flex;justify-content:space-between;align-items:end"><div style="font:64px/1 'DM Serif Display';color:#173F35;margin-top:12px">Para onde vamos agora?</div><div style="display:flex;gap:10px">{tabs}</div></div></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:40px 34px;padding:36px 64px">{dc}</div></div>"""
    page("site_destinos", f'<div style="padding:40px 60px 80px">{browser(inner)}</div>', 1560, 1066)

    # pacote
    itin = "".join(f'<div style="display:flex;gap:22px;padding:16px 0;border-top:1px solid #E9DDC8"><span style="font:24px \'DM Serif Display\';color:#C6A66B;width:70px">Dia {i}</span><div><div style="font:700 16px Manrope;color:#173F35">{a}</div><div style="font:400 14px/1.5 Manrope;color:#55605b;margin-top:3px">{b}</div></div></div>' for i, (a, b) in enumerate([("Embarque e chegada", "Saída no horário combinado e acomodação."), ("Cachoeiras e trilhas", "Passeios guiados pelos principais atrativos."), ("Mirantes e pôr do sol", "Vista panorâmica e tempo livre."), ("Retorno", "Café da manhã e viagem de volta.")], 1))
    inc = "".join(f'<div style="display:flex;gap:12px;align-items:center;font:500 15px Manrope;color:#252B29;padding:7px 0"><span style="width:22px;height:22px;border-radius:11px;background:#E9DDC8;color:#173F35;font:700 12px Manrope;display:flex;align-items:center;justify-content:center">✓</span>{x}</div>' for x in ["Transporte rodoviário", "Hospedagem", "Café da manhã", "Coordenação da viagem", "Seguro viagem"])
    info = "".join(f'<div style="flex:1;padding:20px 26px;border-right:1px solid #E9DDC8"><div style="font:600 11px Manrope;letter-spacing:.26em;color:#75866A">{a}</div><div style="font:600 18px Manrope;color:#173F35;margin-top:6px">{b}</div></div>' for a, b in [("DATAS", "Consulte o calendário"), ("DURAÇÃO", "4 dias · 3 noites"), ("EMBARQUE", "Local a confirmar"), ("DISPONIBILIDADE", "Vagas limitadas")])
    inner = f"""<div style="background:#FAF8F2;height:100%">
<div style="position:relative;height:400px;background:url({foto('cachoeira')}) center 40%/cover"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(23,63,53,.6),rgba(23,63,53,.1) 40%,rgba(23,63,53,.85))"></div>
<div style="position:absolute;left:0;right:0;top:0">{nav(True)}</div>
<div style="position:absolute;left:64px;bottom:44px;color:#FAF8F2"><div style="font:600 13px Manrope;letter-spacing:.32em;color:#C6A66B">PACOTE · NATUREZA · NACIONAL</div><div style="font:72px/1 'DM Serif Display';margin-top:12px">Chapada Diamantina</div></div></div>
<div style="display:flex;margin:-0 64px;background:#fff;border:1px solid #E9DDC8;transform:translateY(-30px)">{info}</div>
<div style="display:flex;gap:56px;padding:0 64px">
<div style="flex:1.4"><div style="font:34px 'DM Serif Display';color:#173F35;margin-bottom:10px">Itinerário</div>{itin}</div>
<div style="flex:.9"><div style="font:34px 'DM Serif Display';color:#173F35;margin-bottom:10px">O que está incluso</div>{inc}</div>
<div style="width:330px;background:#173F35;color:#FAF8F2;padding:30px;border-radius:4px;align-self:flex-start"><div style="font:600 11px Manrope;letter-spacing:.26em;color:#C6A66B">VALORES E CONDIÇÕES</div><div style="font:32px/1.1 'DM Serif Display';margin:12px 0 14px">Valor por pessoa sob consulta</div><div style="font:400 14px/1.6 Manrope;color:#E9DDC8">Condições de pagamento e disponibilidade confirmadas no atendimento.</div>
<div style="margin-top:22px;background:#25D366;color:#0b3d22;font:700 15px Manrope;padding:15px;border-radius:40px;text-align:center">Consultar pelo WhatsApp</div></div></div></div>"""
    page("site_pacote", f'<div style="padding:40px 60px 80px">{browser(inner)}</div>', 1560, 1066)

    # institucional
    difs = "".join(f'<div style="flex:1;border-top:2px solid #173F35;padding-top:18px"><div>{icon(ic,"#173F35",40,1.6)}</div><div style="font:26px \'DM Serif Display\';color:#173F35;margin-top:14px">{a}</div><div style="font:400 15px/1.5 Manrope;color:#55605b;margin-top:8px">{b}</div></div>' for ic, a, b in [("route", "Roteiros organizados", "Cada detalhe planejado antes do embarque."), ("bus", "Conforto na estrada", "Viagens pensadas para o seu bem-estar."), ("chat", "Atendimento próximo", "Do primeiro contato ao retorno para casa."), ("heart", "Compromisso", "Transparência com cada passageiro.")])
    inner = f"""<div style="background:#FAF8F2;height:100%">{nav()}
<div style="display:flex;gap:64px;padding:56px 64px 40px;align-items:center"><div style="flex:1"><div style="font:600 13px Manrope;letter-spacing:.32em;color:#75866A">A EMPRESA</div>
<div style="font:60px/1.02 'DM Serif Display';color:#173F35;margin:16px 0 22px">Conectamos pessoas a destinos e experiências.</div>
<div style="font:400 17px/1.65 Manrope;color:#55605b;max-width:560px">Espaço para a história da Fama Turismo: como começou, quem está por trás de cada viagem e o compromisso com quem embarca com a gente.</div></div>
<div style="width:560px;height:360px;border-radius:280px 280px 4px 4px;background:url({foto('onibus_noite')}) center/cover"></div></div>
<div style="display:flex;gap:34px;padding:10px 64px">{difs}</div></div>"""
    page("site_institucional", f'<div style="padding:40px 60px 80px">{browser(inner)}</div>', 1560, 1066)

    # contato
    fld = lambda l, v="": f'<div style="margin-bottom:16px"><div style="font:600 11px Manrope;letter-spacing:.24em;color:#75866A;margin-bottom:7px">{l}</div><div style="border-bottom:1.5px solid #cfc4b0;padding:10px 0;font:400 16px Manrope;color:#8b938e">{v}</div></div>'
    inner = f"""<div style="background:#FAF8F2;height:100%">{nav()}
<div style="display:flex;gap:70px;padding:56px 64px">
<div style="flex:1"><div style="font:600 13px Manrope;letter-spacing:.32em;color:#75866A">CONTATO</div><div style="font:60px/1.02 'DM Serif Display';color:#173F35;margin:16px 0 30px">Vamos planejar sua próxima viagem?</div>
<div style="display:flex;flex-direction:column;gap:14px;max-width:440px">
<div style="display:flex;gap:16px;align-items:center;background:#173F35;color:#FAF8F2;padding:20px 24px;border-radius:4px">{icon("chat","#C6A66B",30,1.6)}<div><div style="font:700 16px Manrope">WhatsApp</div><div style="font:400 14px Manrope;color:#E9DDC8">Atendimento comercial</div></div><span style="margin-left:auto">→</span></div>
<div style="display:flex;gap:16px;align-items:center;border:1px solid #cfc4b0;color:#173F35;padding:20px 24px;border-radius:4px">{icon("camera","#173F35",30,1.6)}<div><div style="font:700 16px Manrope">Instagram</div><div style="font:400 14px Manrope;color:#55605b">@famaturismo</div></div><span style="margin-left:auto">→</span></div></div></div>
<div style="width:560px;background:#fff;border:1px solid #E9DDC8;padding:36px"><div style="font:30px 'DM Serif Display';color:#173F35;margin-bottom:20px">Formulário de interesse</div>
{fld('NOME','Seu nome')}{fld('WHATSAPP','(00) 00000-0000')}{fld('DESTINO DE INTERESSE','Selecione um destino ▾')}{fld('QUANTAS PESSOAS?','2 pessoas')}
<div style="background:#173F35;color:#FAF8F2;text-align:center;font:700 15px Manrope;padding:16px;border-radius:40px;margin-top:10px">Quero receber informações</div></div></div></div>"""
    page("site_contato", f'<div style="padding:40px 60px 80px">{browser(inner)}</div>', 1560, 1066)

    # mobile
    m1 = f"""<div style="height:100%;background:#FAF8F2"><div style="position:relative;height:560px;background:url({foto('vale')}) center/cover"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(23,63,53,.5),rgba(23,63,53,.05) 30%,rgba(23,63,53,.9))"></div>
<div style="position:absolute;top:0;left:0;right:0">{status('#fff')}</div><div style="position:absolute;top:58px;left:22px;right:22px;display:flex;justify-content:space-between;align-items:center">{wm(A,'#FAF8F2',.75,sub='#E9DDC8')}<span style="color:#fff;font:22px Inter">☰</span></div>
<div style="position:absolute;left:22px;right:22px;bottom:30px;color:#FAF8F2"><div style="font:600 10px Manrope;letter-spacing:.3em;color:#C6A66B">VIAGENS NACIONAIS E INTERNACIONAIS</div><div style="font:42px/1.02 'DM Serif Display';margin:12px 0 18px">A experiência começa antes do embarque.</div><div style="background:#C6A66B;color:#173F35;font:700 14px Manrope;padding:14px;border-radius:30px;text-align:center">Conheça nossos roteiros</div></div></div>
<div style="padding:24px 22px"><div style="font:28px 'DM Serif Display';color:#173F35">Próximos destinos</div><div style="display:flex;gap:12px;margin-top:14px"><div style="flex:1;height:150px;border-radius:80px 80px 4px 4px;background:url({foto('cachoeira')}) center/cover"></div><div style="flex:1;height:150px;border-radius:80px 80px 4px 4px;background:url({foto('praia')}) center/cover"></div></div></div></div>"""
    m2 = f"""<div style="height:100%;background:#FAF8F2"><div style="position:relative;height:330px;background:url({foto('cachoeira')}) center/cover"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(23,63,53,.4),rgba(23,63,53,.85))"></div><div style="position:absolute;top:0;left:0;right:0">{status('#fff')}</div>
<div style="position:absolute;left:22px;bottom:24px;color:#FAF8F2"><div style="font:600 10px Manrope;letter-spacing:.3em;color:#C6A66B">PACOTE · NACIONAL</div><div style="font:38px/1 'DM Serif Display';margin-top:8px">Chapada Diamantina</div></div></div>
<div style="padding:18px 22px">{''.join(f'<div style="display:flex;justify-content:space-between;padding:11px 0;border-bottom:1px solid #E9DDC8;font:500 14px Manrope"><span style="color:#75866A">{a}</span><span style="color:#173F35;font-weight:700">{b}</span></div>' for a,b in [("Datas","Consulte"),("Duração","4 dias"),("Embarque","A confirmar"),("Valor","Sob consulta"),("Vagas","Limitadas")])}
<div style="font:24px 'DM Serif Display';color:#173F35;margin:18px 0 8px">O que está incluso</div><div style="font:500 14px/1.9 Manrope;color:#252B29">✓ Transporte rodoviário<br>✓ Hospedagem<br>✓ Coordenação da viagem</div></div>
<div style="position:absolute;left:18px;right:18px;bottom:24px;background:#25D366;color:#0b3d22;font:700 15px Manrope;padding:16px;border-radius:30px;text-align:center">Consultar pelo WhatsApp</div></div>"""
    m3 = f"""<div style="height:100%;background:#FAF8F2">{status()}<div style="padding:10px 22px">{wm(A,'#173F35',.75,sub='#75866A')}
<div style="font:600 10px Manrope;letter-spacing:.3em;color:#75866A;margin-top:34px">CONTATO</div><div style="font:38px/1.02 'DM Serif Display';color:#173F35;margin:10px 0 24px">Vamos planejar sua próxima viagem?</div>
{fld('NOME','Seu nome')}{fld('WHATSAPP','(00) 00000-0000')}{fld('DESTINO DE INTERESSE','Selecione ▾')}{fld('QUANTAS PESSOAS?','2 pessoas')}
<div style="background:#173F35;color:#FAF8F2;text-align:center;font:700 15px Manrope;padding:16px;border-radius:40px;margin-top:16px">Quero receber informações</div></div></div>"""
    page("site_mobile", f'<div style="display:flex;gap:46px;padding:30px 40px 70px">{phone(m1)}{phone(m2)}{phone(m3)}</div>', 1460, 970)

    # ------------------------------------------------------------ APLICAÇÕES (A/B/C)
    for k, t in T.items():
        dark, mid, light, acc, bg, ink = t["dark"], t["mid"], t["light"], t["accent"], t["bg"], t["ink"]
        fd = t["disp"]
        # polo
        if k == "A":
            mk = f'<text x="318" y="160" font-family="DM Serif Display" font-size="20" letter-spacing="1.5" fill="{acc}">FAMA</text><text x="319" y="176" font-family="Manrope" font-weight="600" font-size="6.5" letter-spacing="3.2" fill="{light}">TURISMO</text>'
            pc, cc = dark, acc
        elif k == "B":
            mk = f'<text x="308" y="166" font-family="Plus Jakarta Sans" font-weight="800" font-size="19" letter-spacing="-.6" fill="#fff">fama<tspan font-weight="400" fill="{light}"> turismo</tspan></text>'
            pc, cc = dark, acc
        else:
            mk = f'<text x="314" y="164" font-family="Cormorant Garamond Medium" font-style="italic" font-size="26" fill="{dark}">Fama</text><text x="316" y="178" font-family="Montserrat Medium" font-size="6" letter-spacing="3" fill="{mid}">TURISMO</text>'
            pc, cc = light, dark
        page(f"app_polo_{k}", polo_svg(pc, cc, mk), 500, 560)

        # crachá
        if k == "A": nm = f"font:30px '{fd}'"
        elif k == "B": nm = f"font:800 28px '{fd}';letter-spacing:-.02em"
        else: nm = "font:italic 500 34px 'Cormorant Garamond Medium'"
        patt = {"A": topo_svg(320, 170, acc, 8, 6, 1, .55, [(250, 40)]), "B": route_svg(320, 170, "#fff", acc, .8, grid=False), "C": sun_svg(320, 160, (acc, mid, "#8a4040"), rings=3)}[k]
        badge = f"""<div style="position:relative;width:420px;height:720px">
<div style="position:absolute;left:180px;top:0;width:60px;height:250px;background:{dark if k!='B' else acc};"></div>
<div style="position:absolute;left:186px;top:0;width:48px;height:250px;background:repeating-linear-gradient(90deg,transparent 0 10px,rgba(255,255,255,.08) 10px 12px)"></div>
<div style="position:absolute;left:190px;top:228px;width:40px;height:44px;border-radius:6px;background:linear-gradient(#d9dcdf,#9ea4a8)"></div>
<div style="position:absolute;left:50px;top:258px;width:320px;height:460px;border-radius:18px;background:{bg};overflow:hidden;box-shadow:0 2px 3px rgba(0,0,0,.15),0 40px 60px -25px rgba(0,0,0,.5)">
<div style="height:170px;background:{dark};position:relative;overflow:hidden"><img style="position:absolute;left:0;bottom:0" src="{uri(patt)}"><div style="position:absolute;left:0;right:0;top:20px;text-align:center"><div style="width:60px;height:12px;border-radius:6px;background:{bg};margin:0 auto;opacity:.9"></div></div>
<div style="position:absolute;left:0;right:0;top:60px;text-align:center">{wm(t,bg,.9,sub=light)}</div></div>
<div style="width:120px;height:120px;border-radius:60px;background:linear-gradient(#c9ccce,#a4a9ad);margin:-60px auto 0;border:5px solid {bg};position:relative;overflow:hidden"><div style="position:absolute;left:35px;top:22px;width:50px;height:50px;border-radius:25px;background:#eef0f1"></div><div style="position:absolute;left:15px;top:78px;width:90px;height:70px;border-radius:45px;background:#eef0f1"></div></div>
<div style="text-align:center;margin-top:18px;{nm};color:{dark}">Nome do Guia</div>
<div style="text-align:center;margin-top:8px;font:600 12px {t['text']};letter-spacing:.3em;color:{mid}">GUIA DE TURISMO</div>
<div style="position:absolute;left:30px;right:30px;bottom:26px;border-top:1px solid {light};padding-top:14px;display:flex;justify-content:space-between;font:500 12px {t['text']};color:{ink}"><span>Equipe de viagem</span><span>Nº 000</span></div></div></div>"""
        page(f"app_cracha_{k}", badge, 420, 730)

        # etiqueta de bagagem
        tag = f"""<div style="position:relative;width:640px;height:340px">
<svg style="position:absolute;left:0;top:40px" width="220" height="200" viewBox="0 0 220 200"><path d="M218,110 C120,120 60,10 10,40 C-10,60 30,130 120,120" fill="none" stroke="{dark}" stroke-width="10" stroke-linecap="round"/></svg>
<div style="position:absolute;left:150px;top:40px;width:470px;height:270px;border-radius:24px 24px 24px 24px;background:{dark};box-shadow:0 2px 3px rgba(0,0,0,.2),0 34px 50px -24px rgba(0,0,0,.55);overflow:hidden">
<img style="position:absolute;right:0;bottom:0;opacity:.9" src="{uri({'A':topo_svg(300,270,acc,9,8,1,.5,[(260,230)]),'B':route_svg(300,270,'#fff',acc,.6,grid=False),'C':sun_svg(300,150,(acc,mid,'#8a4040'),rings=3)}[k])}">
<div style="position:absolute;left:44px;top:110px;width:26px;height:26px;border-radius:13px;background:#E8E4DC;box-shadow:inset 0 2px 4px rgba(0,0,0,.4)"></div>
<div style="position:absolute;left:104px;top:40px">{wm(t,bg,1.0,sub=light)}</div>
<div style="position:absolute;left:104px;top:110px;width:300px;background:{bg};border-radius:8px;padding:16px 18px">
<div style="font:600 10px {t['text']};letter-spacing:.24em;color:{mid}">PASSAGEIRO</div><div style="border-bottom:1px solid {light};height:22px"></div>
<div style="font:600 10px {t['text']};letter-spacing:.24em;color:{mid};margin-top:12px">DESTINO</div><div style="border-bottom:1px solid {light};height:22px"></div></div></div></div>"""
        page(f"app_etiqueta_{k}", tag, 640, 340)

        # pasta de viagem + voucher
        hd = {"A": f"font:44px/1.02 '{fd}'", "B": f"font:800 40px/1.02 '{fd}';letter-spacing:-.03em", "C": "font:italic 500 50px/1.0 'Cormorant Garamond Medium'"}[k]
        fpat = {"A": topo_svg(430, 600, acc, 14, 12, 1.1, .5, [(360, 120), (60, 560)]), "B": route_svg(430, 600, "#fff", acc, .8), "C": sun_svg(430, 215, (acc, mid, "#8a4040", dark), rings=4)}[k]
        folder = f"""<div style="position:relative;width:820px;height:700px">
<div style="position:absolute;left:370px;top:70px;width:420px;height:590px;background:#fff;border-radius:3px;box-shadow:0 2px 3px rgba(0,0,0,.12),0 30px 50px -25px rgba(0,0,0,.4);transform:rotate(5deg);padding:40px">
<div style="display:flex;justify-content:space-between;align-items:center">{wm(t,dark,.8,sub=mid)}<span style="font:600 9px {t['text']};letter-spacing:.24em;color:{mid}">VOUCHER DE VIAGEM</span></div>
<div style="{hd.replace('44px','32px').replace('40px','30px').replace('50px','38px')};color:{dark};margin:36px 0 20px">Programa da sua viagem</div>
{''.join(f'<div style="display:flex;justify-content:space-between;border-bottom:1px solid {light};padding:11px 0;font:500 12px {t["text"]};color:{ink}"><span style="color:{mid}">{a}</span><span>{b}</span></div>' for a,b in [("Passageiro","Nome do passageiro"),("Destino","Destino da viagem"),("Embarque","00/00 · 00h00"),("Poltrona","00"),("Hospedagem","Hotel parceiro")])}
<div style="margin-top:26px;font:400 11px/1.7 {t['text']};color:{ink};opacity:.7">Itinerário, contatos da equipe e orientações de embarque.</div></div>
<div style="position:absolute;left:30px;top:40px;width:360px;height:600px;background:{dark};border-radius:4px 14px 14px 4px;box-shadow:0 2px 3px rgba(0,0,0,.2),0 40px 60px -25px rgba(0,0,0,.6);overflow:hidden">
<img style="position:absolute;left:0;{'bottom:0' if k=='C' else 'top:0'}" src="{uri(fpat)}">
<div style="position:absolute;left:0;top:0;bottom:0;width:14px;background:rgba(0,0,0,.18)"></div>
<div style="position:absolute;left:50px;top:56px">{wm(t,bg,1.1,stack=True,sub=light)}</div>
<div style="position:absolute;left:50px;right:50px;bottom:{'260px' if k=='C' else '60px'};{hd};color:{bg}">A experiência começa antes do embarque.</div></div></div>"""
        page(f"app_pasta_{k}", folder, 820, 700)

        # assinatura de e-mail
        sig = f"""<div style="width:900px;padding:30px"><div style="background:#fff;border-radius:12px;box-shadow:0 1px 2px rgba(0,0,0,.08),0 24px 50px -20px rgba(0,0,0,.3);overflow:hidden">
<div style="padding:16px 26px;border-bottom:1px solid #eee;font:500 13px Inter;color:#777">Para: cliente@email.com · Assunto: Roteiro da sua próxima viagem</div>
<div style="padding:26px;font:400 14px/1.6 Inter;color:#333">Olá! Segue em anexo o roteiro completo da viagem. Qualquer dúvida, estou à disposição.</div>
<div style="margin:0 26px 30px;display:flex;align-items:center;gap:26px;border-top:2px solid {dark};padding-top:22px">
<div style="width:112px;height:112px;border-radius:{'56px 56px 4px 4px' if k=='A' else '20px' if k=='B' else '56px'};background:{dark};display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative"><img style="position:absolute;inset:0" src="{uri({'A':topo_svg(112,112,acc,6,3,1,.6,[(90,20)]),'B':route_svg(112,112,'#fff',acc,.7,grid=False),'C':sun_svg(112,56,(acc,mid),rings=2,)}[k])}" {'style="position:absolute;bottom:0;left:0"' if k=='C' else ''}></div>
<div style="flex:1"><div style="{hd.replace('44px','26px').replace('40px','24px').replace('50px','30px')};color:{dark}">Nome do Consultor</div><div style="font:600 11px {t['text']};letter-spacing:.24em;color:{mid};margin-top:6px">CONSULTOR DE VIAGENS · FAMA TURISMO</div>
<div style="font:400 13px {t['text']};color:{ink};margin-top:10px">WhatsApp (00) 00000-0000 &nbsp;·&nbsp; @famaturismo</div></div>
<div style="border-left:1px solid {light};padding-left:24px">{wm(t,dark,.8,stack=True,sub=mid)}</div></div></div></div>"""
        page(f"app_email_{k}", sig, 900, 430)

        # material promocional (flyer A5)
        ph = {"A": "trilha", "B": "rio", "C": "passarela"}[k]
        flyer = f"""<div style="width:560px;height:800px;padding:30px"><div style="width:500px;height:707px;position:relative;background:{bg};box-shadow:0 2px 3px rgba(0,0,0,.15),0 40px 60px -26px rgba(0,0,0,.55);overflow:hidden">
<div style="position:absolute;left:0;right:0;top:0;height:420px;background:url({foto(ph)}) center/cover;{'border-radius:0 0 250px 250px' if k=='C' else ''}"></div>
<div style="position:absolute;left:0;right:0;top:0;height:420px;{'border-radius:0 0 250px 250px;' if k=='C' else ''}background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0) 30%{',rgba(0,0,0,0) 50%,'+dark if k=='A' else ''})"></div>
<div style="position:absolute;left:36px;top:30px">{wm(t,'#fff' if k!='C' else bg,.85,sub='#fff' if k!='C' else bg)}</div>
<div style="position:absolute;left:36px;right:36px;top:{'448px' if k!='A' else '330px'};{hd.replace('44px','42px')};color:{dark if k!='A' else bg};{'text-align:center' if k=='C' else ''}">{ {'A':'Novos destinos. Novas histórias.','B':'Viagens nacionais e internacionais.','C':'Mais que viagens, experiências.'}[k] }</div>
<div style="position:absolute;left:36px;right:36px;bottom:36px;display:flex;justify-content:space-between;align-items:center;border-top:1.5px solid {dark};padding-top:16px;font:600 12px {t['text']};letter-spacing:.14em;color:{dark}"><span>PRÓXIMOS EMBARQUES</span><span>RESERVAS PELO WHATSAPP →</span></div></div></div>"""
        page(f"app_flyer_{k}", flyer, 560, 800)

    # ------------------------------------------------------------ ESTUDOS DE SÍMBOLOS
    os.makedirs(SIMB, exist_ok=True)
    S = symbols("#151515")
    for n, body in S.items():
        open(os.path.join(SIMB, f"estudo_{n}.svg"), "w").write(symbol_svg(body, 400, "#FFFFFF"))
    for n in [x for x in S if x[0].isdigit()]:
        page(f"simbolo_{n}", symbol_svg(S[n].replace("#fff", "#FAF8F4"), 400), 400, 400)
    cat = {"A": ["g1_arco", "m1_f_arco", "t1_mala", "v3_onda"], "B": ["g2_losango", "m2_f_faixas", "t2_passaporte", "v1_setas"], "C": ["g3_circulos", "m3_f_circulo", "t3_ticket", "v2_velocidade"]}
    for k, lst in cat.items():
        t = T[k]
        Sk = symbols(t["dark"])
        for n in lst:
            page(f"simbolo_{k}_{n}", symbol_svg(Sk[n].replace("#fff", t["bg"]), 400, t["bg"]), 400, 400)
