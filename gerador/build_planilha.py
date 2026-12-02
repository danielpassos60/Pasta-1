# -*- coding: utf-8 -*-
"""
Gerador — Painel Financeiro Simples (Dr. Daniel Passos).
Duas abas visíveis: Dashboard e Lançamentos.  (Uma aba "Base" oculta guarda os cálculos.)

Uso:  python build_planilha.py <saida.xlsx> [--teste]
"""
import sys
import datetime as dt
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, Protection
from openpyxl.worksheet.table import Table, TableStyleInfo, TableColumn, TableFormula
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule, DataBarRule
from openpyxl.drawing.image import Image as XLImage
from openpyxl.drawing.spreadsheet_drawing import TwoCellAnchor, AnchorMarker
from openpyxl.chart import BarChart, LineChart, DoughnutChart, Reference
from openpyxl.chart.series import DataPoint
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.chart.text import RichText
from openpyxl.chart.label import DataLabelList
from openpyxl.drawing.line import LineProperties
from openpyxl.drawing.text import Paragraph, ParagraphProperties, CharacterProperties, Font as DFont
from openpyxl.utils import get_column_letter as L

# ---------------------------------------------------------------- identidade visual
G1, G3 = "161718", "2A2C2E"
P1, P2, NV = "F4F4F1", "ECECE8", "D6D6D3"
T1, T2, T3 = "2F6B69", "3E7C7A", "7FB3B0"
TX, TXD, WH = "4F5254", "A9ACAD", "FFFFFF"
FONT = "Century Gothic"

BRL = '"R$" #,##0.00;-"R$" #,##0.00'
BRL0 = '"R$" #,##0'
DATA = 'dd/mm/yyyy'
MES = '[$-416]mmm/yy'
MES_LONGO = '[$-416]mmmm" de "yyyy'
ASSETS = Path(__file__).resolve().parent / "assets"

DONE = '"<>Pendente"'   # em branco ou "Pago / Recebido" = já aconteceu


def F(size=10, color=G1, bold=False, italic=False):
    return Font(name=FONT, size=size, color=color, bold=bold, italic=italic)


def fill(c):
    return PatternFill("solid", fgColor=c)


line_nv = Border(bottom=Side(style="thin", color=NV))
UNLOCK = Protection(locked=False)
LEFT = Alignment(horizontal="left", vertical="center", indent=1)
RIGHT = Alignment(horizontal="right", vertical="center", indent=1)
CENTER = Alignment(horizontal="center", vertical="center")


def paint(ws, r1, r2, c1, c2, color):
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1):
            ws.cell(r, c).fill = fill(color)


def put(ws, r, c, v=None, font=None, fmt=None, al=None, bg=None, border=None, to=None, unlock=False):
    cell = ws.cell(r, c, v)
    if font: cell.font = font
    if fmt: cell.number_format = fmt
    if al: cell.alignment = al
    r2, c2 = to if to else (r, c)
    for rr in range(r, r2 + 1):
        for cc in range(c, c2 + 1):
            x = ws.cell(rr, cc)
            if bg: x.fill = fill(bg)
            if border: x.border = border
            if unlock: x.protection = UNLOCK
    if to:
        ws.merge_cells(start_row=r, start_column=c, end_row=r2, end_column=c2)
    return cell


def name(wb, n, ref):
    wb.defined_names[n] = DefinedName(n, attr_text=ref)


def dv(ws, formula, rng, strict=True, kind="list", title=None, msg=None, op=None, f2=None):
    d = DataValidation(type=kind, formula1=formula, allow_blank=True)
    d.showErrorMessage = strict
    if title:
        d.errorTitle, d.error = title, msg
    if op: d.operator = op
    if f2: d.formula2 = f2
    ws.add_data_validation(d)
    d.add(rng)


# ---------------------------------------------------------------- gráficos
def rich(size=900, color=TX, bold=False):
    cp = CharacterProperties(latin=DFont(typeface=FONT), sz=size, solidFill=color, b=bold)
    return RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=cp), endParaRPr=cp)])


def base_chart(ch, axes=True, legend=True):
    ch.roundedCorners = False
    ch.title = None
    ch.graphical_properties = GraphicalProperties(solidFill=WH, ln=LineProperties(noFill=True))
    ch.plot_visible_only = False
    if legend:
        ch.legend.position = "t"
        ch.legend.overlay = False
        ch.legend.txPr = rich(900, TX)
    else:
        ch.legend = None
    if axes:
        ch.x_axis.delete = False
        ch.y_axis.delete = False
        ch.x_axis.txPr = rich(850, TX)
        ch.y_axis.txPr = rich(800, TXD)
        ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill=P2, w=6350))
        ch.y_axis.spPr = GraphicalProperties(ln=LineProperties(noFill=True))
        ch.x_axis.spPr = GraphicalProperties(ln=LineProperties(solidFill=NV, w=9525))
        ch.y_axis.number_format = BRL0
        ch.x_axis.majorTickMark = "none"
        ch.y_axis.majorTickMark = "none"


def anchor(ws, ch, c1, r1, c2, r2):
    """Prende o gráfico exatamente entre células (1-based; termina no início de c2/r2)."""
    a = TwoCellAnchor()
    a._from = AnchorMarker(col=c1 - 1, colOff=0, row=r1 - 1, rowOff=0)
    a.to = AnchorMarker(col=c2 - 1, colOff=0, row=r2 - 1, rowOff=0)
    ch.anchor = a
    ws.add_chart(ch)


# ================================================================ BUILD
def build(out, teste=False):
    wb = Workbook()
    dsh = wb.active
    dsh.title = "Dashboard"
    lan = wb.create_sheet("Lançamentos")
    base = wb.create_sheet("Base")
    for ws in (dsh, lan, base):
        ws.sheet_view.showGridLines = False
    dsh.sheet_properties.tabColor = G1
    lan.sheet_properties.tabColor = T1

    # ============================================================ LANÇAMENTOS
    NL = 1000
    widths = {"A": 2, "B": 14, "C": 44, "D": 26, "E": 16, "F": 19, "G": 12, "H": 5, "I": 32, "J": 16, "K": 11, "L": 2}
    for k, v in widths.items():
        lan.column_dimensions[k].width = v
    paint(lan, 1, 3, 1, 12, P1)
    paint(lan, 1, 2, 1, 12, G1)
    lan.row_dimensions[1].height = 38
    lan.row_dimensions[2].height = 22
    lan.row_dimensions[3].height = 10
    put(lan, 1, 2, "LANÇAMENTOS", F(20, P1), al=Alignment(vertical="bottom"))
    put(lan, 2, 2, "LANCE O QUE ENTROU OU SAIU (UMA LINHA POR VALOR). TODO O RESTO É CALCULADO SOZINHO.", F(8, T3, True),
        al=Alignment(vertical="center"))
    c = put(lan, 1, 9, "VER PAINEL →", F(8, T3, True), al=Alignment(horizontal="right", vertical="bottom"), to=(1, 11))
    c.hyperlink = "#'Dashboard'!A1"

    HR = 4
    heads = ["Data", "Descrição", "Categoria", "Valor", "Situação", "Tipo"]
    for j, h in enumerate(heads):
        put(lan, HR, 2 + j, h, F(9, P1, True), al=LEFT, bg=T1 if h == "Tipo" else G1)
    lan.row_dimensions[HR].height = 26
    tipo_x = ('IF(tblLanc[[#This Row],[Categoria]]="","",IFERROR(INDEX(Base!$B$2:$B$19,'
              'MATCH(tblLanc[[#This Row],[Categoria]],Base!$A$2:$A$19,0)),"?"))')
    fmts = [DATA, None, None, BRL, None, None]
    for i in range(NL):
        r = HR + 1 + i
        lan.row_dimensions[r].height = 20
        for j in range(6):
            x = lan.cell(r, 2 + j)
            x.border = line_nv
            if fmts[j]:
                x.number_format = fmts[j]
            if j == 5:
                x.value = "=" + tipo_x
                x.font = F(9, TX)
                x.fill = fill(P2)
                x.alignment = LEFT
            else:
                x.font = F(10, G1)
                x.fill = fill(WH)
                x.alignment = RIGHT if j == 3 else LEFT
    t = Table(displayName="tblLanc", ref=f"B{HR}:G{HR + NL}")
    t.tableColumns = [TableColumn(id=j + 1, name=h) for j, h in enumerate(heads)]
    t.tableColumns[5].calculatedColumnFormula = TableFormula(attr_text=tipo_x)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleLight1", showRowStripes=False)
    lan.add_table(t)
    lan.freeze_panes = "B5"
    r1, r2 = HR + 1, HR + NL
    dv(lan, "DATE(2000,1,1)", f"B{r1}:B{r2}", kind="date", op="greaterThan", title="Data", msg="Digite a data: DD/MM/AAAA")
    dv(lan, "lstContas", f"C{r1}:C{r2}", strict=False)
    dv(lan, "lstCat", f"D{r1}:D{r2}", title="Categoria", msg="Escolha uma categoria da lista.")
    dv(lan, "0", f"E{r1}:E{r2}", kind="decimal", op="greaterThan", title="Valor", msg="Digite um valor maior que zero.")
    dv(lan, "lstSit", f"F{r1}:F{r2}", title="Situação", msg="Deixe em branco (já pago/recebido) ou escolha Pendente.")
    lan.conditional_formatting.add(f"E{r1}:E{r2}", FormulaRule(formula=[f'$G{r1}="Entrada"'], font=Font(color=T1, bold=True)))
    lan.conditional_formatting.add(f"G{r1}:G{r2}", FormulaRule(formula=[f'$G{r1}="Entrada"'], font=Font(color=T1, bold=True)))
    lan.conditional_formatting.add(f"F{r1}:F{r2}", FormulaRule(formula=[f'$F{r1}="Pendente"'], fill=fill(T3), font=Font(color=G1, bold=True)))

    # ---- painel lateral: ajustes, contas fixas, calculadora, instruções
    def head(r, text):
        put(lan, r, 9, text, F(8, P1, True), al=LEFT, bg=G1, to=(r, 11))
        lan.row_dimensions[r].height = 22

    def kv(r, lab, val, fmt, nm=None):
        put(lan, r, 9, lab, F(9, TX), al=LEFT, border=line_nv, bg=P1)
        put(lan, r, 10, val, F(10, G1, True), fmt=fmt, al=RIGHT, border=line_nv, bg=WH, to=(r, 11))
        if nm:
            name(wb, nm, f"'Lançamentos'!$J${r}")

    head(4, "AJUSTES  ·  EDITE SE PRECISAR")
    kv(5, "Saldo em conta em 01/12/2026", 0, BRL, "cfgSaldoIni")
    kv(6, "Meta: guardar do que entrar", 0.10, "0%", "metaPct")
    kv(7, "Meta da reserva (objetivo)", 10000, BRL, "metaReserva")
    kv(8, "Sua comissão nas clínicas", 0.25, "0%", "cfgComissao")
    kv(9, "Nome da Clínica 1", "Clínica 1", "@", "nomeClin1")
    kv(10, "Nome da Clínica 2", "Clínica 2", "@", "nomeClin2")
    dv(lan, '"10%,15%"', "J6", strict=False)

    head(12, "CONTAS FIXAS DO MÊS")
    put(lan, 13, 9, "Conta", F(8, TX, True), al=LEFT, border=line_nv)
    put(lan, 13, 10, "Valor", F(8, TX, True), al=RIGHT, border=line_nv)
    put(lan, 13, 11, "Vence dia", F(8, TX, True), al=CENTER, border=line_nv)
    contas = [("Claude", 110.00), ("Spotify", 19.90), ("Internet TIM", 67.00), ("Bel", 300.00)]
    CF1, CF2 = 14, 21
    for i in range(CF2 - CF1 + 1):
        r = CF1 + i
        nmv, val = contas[i] if i < len(contas) else (None, None)
        dia = ([5, 1, 10, 20][i] if teste and i < 4 else None)
        put(lan, r, 9, nmv, F(10, G1), al=LEFT, border=line_nv, bg=WH)
        put(lan, r, 10, val, F(10, G1), fmt=BRL, al=RIGHT, border=line_nv, bg=WH)
        put(lan, r, 11, dia, F(10, G1), fmt="0", al=CENTER, border=line_nv, bg=WH)
    dv(lan, "1", f"K{CF1}:K{CF2}", kind="whole", op="between", f2="31", title="Dia", msg="Dia do mês (1 a 31).")
    put(lan, 22, 9, "Ao pagar, lance com a Descrição igual ao nome da conta (ela aparece na lista).", F(8, T1, italic=True),
        al=Alignment(wrap_text=True, vertical="top", indent=1), to=(22, 11))
    lan.row_dimensions[22].height = 26
    name(wb, "lstContas", f"OFFSET('Lançamentos'!$I${CF1},0,0,MAX(1,COUNTA('Lançamentos'!$I${CF1}:$I${CF2})),1)")

    head(24, "CALCULADORA DE COMISSÃO")
    kv(25, "Quanto você produziu", None, BRL)
    put(lan, 26, 9, '="Sua comissão ("&TEXT(cfgComissao,"0%")&")"', F(9, TX), al=LEFT, border=line_nv)
    put(lan, 26, 10, "=ROUND(N(J25)*cfgComissao,2)", F(11, T1, True), fmt=BRL, al=RIGHT, border=line_nv, bg=P2, to=(26, 11))
    put(lan, 27, 9, "Lance esse valor quando a clínica pagar.", F(8, TX, italic=True), al=LEFT, to=(27, 11))

    head(29, "COMO LANÇAR")
    passos = ["1. Data   2. Descrição   3. Categoria   4. Valor",
              "Situação: deixe em branco se já pagou ou recebeu. Escolha “Pendente” se ainda vai pagar ou receber.",
              "Guardou dinheiro? Categoria “Guardar na reserva”. Usou a reserva? “Tirar da reserva”.",
              "Pronto. A renda do mês e o plano (guardar, contas, livre para gastar) atualizam sozinhos no Dashboard."]
    for i, p in enumerate(passos):
        r = 30 + i
        put(lan, r, 9, p, F(9, G1), al=Alignment(wrap_text=True, vertical="top", indent=1), to=(r, 11))
        lan.row_dimensions[r].height = 30

    # ============================================================ BASE (oculta)
    b = base
    b.sheet_state = "hidden"
    cats = [("=nomeClin1", "Entrada"), ("=nomeClin2", "Entrada"), ("Freelancer acadêmico", "Entrada"), ("Outras entradas", "Entrada"),
            ("Contas fixas", "Saída"), ("Alimentação", "Saída"), ("Transporte", "Saída"), ("Moradia", "Saída"), ("Saúde", "Saída"),
            ("Educação", "Saída"), ("Materiais odontológicos", "Saída"), ("Impostos e taxas", "Saída"), ("Assinaturas", "Saída"),
            ("Lazer", "Saída"), ("Compras", "Saída"), ("Outros gastos", "Saída"),
            ("Guardar na reserva", "Reserva"), ("Tirar da reserva", "Reserva")]
    b["A1"], b["B1"] = "Categoria", "Tipo"
    for i, (cn, tp) in enumerate(cats):
        b.cell(2 + i, 1, cn); b.cell(2 + i, 2, tp)
    name(wb, "lstCat", "Base!$A$2:$A$19")
    b["D1"], b["D2"], b["D3"] = "Situação", "Pago / Recebido", "Pendente"
    name(wb, "lstSit", "Base!$D$2:$D$3")
    meses = ["Atual", "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto",
             "Setembro", "Outubro", "Novembro", "Dezembro"]
    b["E1"] = "Meses"
    for i, m in enumerate(meses):
        b.cell(2 + i, 5, m)
    name(wb, "lstMeses", "Base!$E$2:$E$14")
    b["F1"], b["F2"] = "Anos", "Atual"
    for k in range(30):
        b.cell(3 + k, 6, 2026 + k)
    name(wb, "lstAnos", "Base!$F$2:$F$32")

    V, D_, C_, S_, T_, DS = ("tblLanc[Valor]", "tblLanc[Data]", "tblLanc[Categoria]", "tblLanc[Situação]",
                             "tblLanc[Tipo]", "tblLanc[Descrição]")
    mes = f'{D_},">="&selMes,{D_},"<="&selFim'
    ok = f"{S_},{DONE}"
    kp = [
        ("hoje", "=TODAY()", DATA),
        ("selMes", '=DATE(IF(OR(Dashboard!$L$3="Atual",Dashboard!$L$3=""),YEAR(hoje),Dashboard!$L$3),'
                   'IF(OR(Dashboard!$J$3="Atual",Dashboard!$J$3=""),MONTH(hoje),MATCH(Dashboard!$J$3,Base!$E$3:$E$14,0)),1)', DATA),
        ("selFim", "=EOMONTH(selMes,0)", DATA),
        ("kEnt", f'=SUMIFS({V},{T_},"Entrada",{ok},{mes})', BRL),
        ("kSai", f'=SUMIFS({V},{T_},"Saída",{ok},{mes})', BRL),
        ("kSobra", "=kEnt-kSai", BRL),
        ("kGuardMes", f'=SUMIFS({V},{C_},"Guardar na reserva",{ok},{mes})-SUMIFS({V},{C_},"Tirar da reserva",{ok},{mes})', BRL),
        ("kReserva", f'=SUMIFS({V},{C_},"Guardar na reserva",{ok},{D_},"<="&selFim)-SUMIFS({V},{C_},"Tirar da reserva",{ok},{D_},"<="&selFim)', BRL),
        ("kSaldo", f'=cfgSaldoIni+SUMIFS({V},{T_},"Entrada",{ok},{D_},"<="&selFim)-SUMIFS({V},{T_},"Saída",{ok},{D_},"<="&selFim)'
                   f'-SUMIFS({V},{C_},"Guardar na reserva",{ok},{D_},"<="&selFim)+SUMIFS({V},{C_},"Tirar da reserva",{ok},{D_},"<="&selFim)', BRL),
        ("kClin1", f'=SUMIFS({V},{C_},nomeClin1,{ok},{mes})', BRL),
        ("kClin2", f'=SUMIFS({V},{C_},nomeClin2,{ok},{mes})', BRL),
        ("kFreela", f'=SUMIFS({V},{C_},"Freelancer acadêmico",{ok},{mes})', BRL),
        ("kOutras", f'=SUMIFS({V},{C_},"Outras entradas",{ok},{mes})', BRL),
        ("kAReceber", f'=SUMIFS({V},{T_},"Entrada",{S_},"Pendente")', BRL),
        ("kFixoTotal", f"=SUM('Lançamentos'!$J${CF1}:$J${CF2})", BRL),
        ("kFixoAberto", "=SUM(Base!$Y$2:$Y$9)", BRL),
        ("kAPagar", f'=SUMIFS({V},{T_},"Saída",{S_},"Pendente")+kFixoAberto', BRL),
        ("kRendaMes", "=kEnt", BRL),
        ("kMetaMes", "=ROUND(kRendaMes*metaPct,2)", BRL),
        ("kFixoPago", "=SUM(Base!$Z$2:$Z$9)", BRL),
        ("kLivre", "=kRendaMes-kMetaMes-kFixoTotal", BRL),
        ("kPodeGastar", "=kLivre-MAX(kSai-kFixoPago,0)", BRL),
        ("kMetaFalta", "=MAX(kMetaMes-kGuardMes,0)", BRL),
        ("kMetaPct", "=IF(kMetaMes=0,0,kGuardMes/kMetaMes)", "0%"),
        ("kResPct", "=IF(N(metaReserva)=0,0,kReserva/metaReserva)", "0%"),
    ]
    b["H1"], b["I1"] = "Indicador", "Valor"
    for i, (n_, f_, fm) in enumerate(kp):
        r = 2 + i
        b.cell(r, 8, n_)
        x = b.cell(r, 9, f_)
        x.number_format = fm
        name(wb, n_, f"Base!$I${r}")

    # histórico 12 meses (K..O)
    for j, h in enumerate(["Mês", "Entrou", "Saiu", "Saldo em conta", "Reserva"]):
        b.cell(1, 11 + j, h)
    for k in range(12):
        r = 2 + k
        m = f"K{r}"
        mm = f'{D_},">="&{m},{D_},"<="&EOMONTH({m},0)'
        upto = f'{D_},"<="&EOMONTH({m},0)'
        b.cell(r, 11, "=MAX(DATE(2026,12,1),EDATE(selMes,-11))" if k == 0 else f"=EDATE(K2,{k})").number_format = MES
        b.cell(r, 12, f'=SUMIFS({V},{T_},"Entrada",{ok},{mm})')
        b.cell(r, 13, f'=SUMIFS({V},{T_},"Saída",{ok},{mm})')
        b.cell(r, 14, f'=IF({m}>selMes,NA(),cfgSaldoIni+SUMIFS({V},{T_},"Entrada",{ok},{upto})-SUMIFS({V},{T_},"Saída",{ok},{upto})'
                      f'-SUMIFS({V},{C_},"Guardar na reserva",{ok},{upto})+SUMIFS({V},{C_},"Tirar da reserva",{ok},{upto}))')
        b.cell(r, 15, f'=IF({m}>selMes,NA(),SUMIFS({V},{C_},"Guardar na reserva",{ok},{upto})-SUMIFS({V},{C_},"Tirar da reserva",{ok},{upto}))')

    # de onde veio (Q..R)
    b["Q1"], b["R1"] = "Fonte", "Entrou"
    for i, (lab, kk) in enumerate([("=nomeClin1", "kClin1"), ("=nomeClin2", "kClin2"),
                                   ("Freelancer", "kFreela"), ("Outras", "kOutras")]):
        b.cell(2 + i, 17, lab)
        b.cell(2 + i, 18, f"={kk}")

    # para onde foi: gastos por categoria, ordenados (T..X)
    b["T1"], b["U1"], b["V1"] = "Categoria", "Valor", "Chave"
    for i in range(12):
        r = 2 + i
        b.cell(r, 20, f"=A{6 + i}")
        b.cell(r, 21, f'=SUMIFS({V},{C_},T{r},{ok},{mes})')
        b.cell(r, 22, f"=U{r}+{(20 - i)}/10000000")
    b["W1"], b["X1"] = "Top", "Gasto"
    for j in range(1, 7):
        r = 1 + j
        lg = f"LARGE($V$2:$V$13,{j})"
        b.cell(r, 23, f'=IF(ROUND({lg},2)=0,"",INDEX($T$2:$T$13,MATCH({lg},$V$2:$V$13,0)))')
        b.cell(r, 24, f"=ROUND({lg},2)")

    # contas fixas do mês (Y..AA)
    b["Y1"], b["Z1"], b["AA1"] = "Em aberto", "Pago no mês", "Lançado no mês"
    for i in range(CF2 - CF1 + 1):
        r = 2 + i
        src = CF1 + i
        nmc = f"'Lançamentos'!$I${src}"
        b.cell(r, 26, f'=IF({nmc}="",0,SUMIFS({V},{DS},{nmc},{ok},{mes}))')
        b.cell(r, 27, f'=IF({nmc}="",0,COUNTIFS({DS},{nmc},{mes}))')
        b.cell(r, 25, f"=IF(OR({nmc}=\"\",Z{r}>0,AA{r}>0),0,N('Lançamentos'!$J${src}))")

    # ============================================================ DASHBOARD
    d = dsh
    # 12 colunas de conteúdo: ocupam a tela inteira (≈1.880 px) a 100%
    d.column_dimensions["A"].width = 2
    for col in range(2, 14):
        d.column_dimensions[L(col)].width = 16.6
    d.column_dimensions["N"].width = 2
    paint(d, 1, 72, 1, 14, P1)

    # cabeçalho
    paint(d, 1, 4, 1, 14, G1)
    for r, h in {1: 10, 2: 18, 3: 30, 4: 16}.items():
        d.row_dimensions[r].height = h
    logo = XLImage(str(ASSETS / "logo-clara.png"))
    logo.width, logo.height = 234, 52
    d.add_image(logo, "B2")
    put(d, 2, 5, "PAINEL FINANCEIRO", F(8, T3, True), al=Alignment(horizontal="left", vertical="bottom"), to=(2, 8))
    put(d, 3, 5, "=selMes", F(18, P1), fmt=MES_LONGO, al=Alignment(horizontal="left", vertical="center"), to=(3, 8))
    put(d, 2, 10, "MÊS", F(7, TXD, True), al=Alignment(horizontal="left", vertical="bottom", indent=1), to=(2, 11))
    put(d, 2, 12, "ANO", F(7, TXD, True), al=Alignment(horizontal="left", vertical="bottom", indent=1), to=(2, 13))
    put(d, 3, 10, "Atual", F(11, G1, True), al=LEFT, bg=WH, to=(3, 11), unlock=True)
    put(d, 3, 12, "Atual", F(11, G1, True), al=LEFT, bg=WH, to=(3, 13), unlock=True)
    dv(d, "lstMeses", "J3", title="Mês", msg="Escolha um mês ou “Atual”.")
    dv(d, "lstAnos", "L3", title="Ano", msg="Escolha um ano ou “Atual”.")
    c = put(d, 4, 10, "LANÇAR VALORES →", F(7, T3, True), al=Alignment(horizontal="right", vertical="center"), to=(4, 13))
    c.hyperlink = "#'Lançamentos'!B5"
    d.row_dimensions[5].height = 14

    def card(r, c0, lab, val, cap, dark=False, fmt=BRL, bgc=None):
        bgc = bgc or (G1 if dark else WH)
        paint(d, r, r + 2, c0, c0 + 2, bgc)
        d.row_dimensions[r].height = 20
        d.row_dimensions[r + 1].height = 34
        d.row_dimensions[r + 2].height = 20
        put(d, r, c0, lab, F(8, P2 if bgc == T1 else (T3 if dark else TX), True), al=Alignment(horizontal="left", vertical="bottom", indent=1), to=(r, c0 + 2))
        put(d, r + 1, c0, val, F(22, P1 if dark else G1), fmt=fmt, al=Alignment(horizontal="left", vertical="center", indent=1), to=(r + 1, c0 + 2))
        put(d, r + 2, c0, cap, F(8, P2 if bgc == T1 else (TXD if dark else TX)), al=Alignment(horizontal="left", vertical="top", indent=1), to=(r + 2, c0 + 2))
        d.cell(r + 2, c0).border = Border(bottom=Side(style="medium", color=T3 if dark else T2))

    card(6, 2, "SALDO EM CONTA", "=kSaldo", '="Reserva guardada: R$ "&FIXED(kReserva,2)', dark=True)
    card(6, 5, "ENTROU NO MÊS", "=kEnt", '="Ainda a receber: R$ "&FIXED(kAReceber,2)')
    card(6, 8, "SAIU NO MÊS", "=kSai", '="Ainda a pagar: R$ "&FIXED(kAPagar,2)')
    card(6, 11, "SOBROU NO MÊS", "=kSobra", '=IF(kSobra<0,"Atenção: gastou mais do que entrou","Entrou menos o que saiu")')
    d.row_dimensions[9].height = 12
    card(10, 2, '=UPPER(nomeClin1)', "=kClin1", '=IF(kEnt=0,"Recebido no mês",TEXT(kClin1/kEnt,"0%")&" do que entrou no mês")')
    card(10, 5, '=UPPER(nomeClin2)', "=kClin2", '=IF(kEnt=0,"Recebido no mês",TEXT(kClin2/kEnt,"0%")&" do que entrou no mês")')
    card(10, 8, "FREELANCER ACADÊMICO", "=kFreela", '=IF(kEnt=0,"Recebido no mês",TEXT(kFreela/kEnt,"0%")&" do que entrou no mês")')
    card(10, 11, "RESERVA", "=kReserva", '=TEXT(kResPct,"0%")&" da meta de R$ "&FIXED(metaReserva,0)')
    d.row_dimensions[13].height = 16
    put(d, 14, 2, '="SEU PLANO DO MÊS  ·  CALCULADO SOBRE O QUE ENTROU  ·  GUARDAR "&TEXT(metaPct,"0%")', F(8, G1, True),
        al=Alignment(horizontal="left", vertical="bottom"), to=(14, 13))
    d.cell(14, 2).border = Border(bottom=Side(style="medium", color=T2))
    d.row_dimensions[14].height = 22
    card(15, 2, "1 · RENDA DO MÊS", "=kRendaMes", '=IF(kEnt=0,"Lance suas entradas: a soma aparece aqui","Soma de tudo que entrou no mês")', bgc=P2)
    card(15, 5, '="2 · GUARDAR "&TEXT(metaPct,"0%")', "=kMetaMes", '=TEXT(metaPct,"0%")&" do que entrou · já guardou R$ "&FIXED(kGuardMes,2)&" · falta R$ "&FIXED(kMetaFalta,2)', bgc=P2)
    card(15, 8, "3 · CONTAS FIXAS", "=kFixoTotal", '="Já pagas R$ "&FIXED(kFixoPago,2)&" · em aberto R$ "&FIXED(kFixoAberto,2)', bgc=P2)
    card(15, 11, "4 · LIVRE PARA GASTAR", "=kLivre", '="Ainda pode gastar R$ "&FIXED(kPodeGastar,2)&" · ≈ R$ "&FIXED(MAX(kPodeGastar,0)/4,0)&"/semana"', dark=True, bgc=T1)
    d.row_dimensions[18].height = 16

    def title(r, c0, c1, text):
        put(d, r, c0, text, F(8, G1, True), al=Alignment(horizontal="left", vertical="bottom"), to=(r, c1))
        d.cell(r, c0).border = Border(bottom=Side(style="medium", color=T2))
        d.row_dimensions[r].height = 22

    # linha de gráficos 1
    title(19, 2, 7, "ENTROU × SAIU  ·  MÊS A MÊS")
    title(19, 8, 13, "DE ONDE VEIO O DINHEIRO  ·  MÊS")
    cats12 = Reference(b, min_col=11, min_row=2, max_row=13)
    ch = BarChart(); ch.type = "col"; ch.grouping = "clustered"; ch.gapWidth = 60; ch.overlap = -5
    ch.add_data(Reference(b, min_col=12, max_col=13, min_row=1, max_row=13), titles_from_data=True)
    ch.set_categories(cats12)
    base_chart(ch)
    ch.series[0].graphicalProperties.solidFill = T1; ch.series[0].graphicalProperties.line.noFill = True
    ch.series[1].graphicalProperties.solidFill = TXD; ch.series[1].graphicalProperties.line.noFill = True
    anchor(d, ch, 2, 20, 8, 36)

    ch = DoughnutChart(); ch.holeSize = 58
    ch.add_data(Reference(b, min_col=18, min_row=1, max_row=5), titles_from_data=True)
    ch.set_categories(Reference(b, min_col=17, min_row=2, max_row=5))
    base_chart(ch, axes=False)
    ch.legend.position = "r"
    for i, col in enumerate([T1, T3, G1, TXD]):
        pt = DataPoint(idx=i); pt.graphicalProperties.solidFill = col; pt.graphicalProperties.line.solidFill = WH
        ch.series[0].dPt.append(pt)
    ch.dataLabels = DataLabelList(); ch.dataLabels.showPercent = True
    ch.dataLabels.showVal = False; ch.dataLabels.showCatName = False; ch.dataLabels.showSerName = False
    ch.dataLabels.showLegendKey = False; ch.dataLabels.showLeaderLines = False
    ch.dataLabels.txPr = rich(900, WH, True)
    anchor(d, ch, 8, 20, 14, 36)
    d.row_dimensions[36].height = 16

    # linha de gráficos 2
    title(37, 2, 7, "SALDO EM CONTA E RESERVA  ·  EVOLUÇÃO")
    title(37, 8, 13, "PARA ONDE FOI O DINHEIRO  ·  MÊS")
    ch = LineChart()
    ch.add_data(Reference(b, min_col=14, max_col=15, min_row=1, max_row=13), titles_from_data=True)
    ch.set_categories(cats12)
    base_chart(ch)
    for s, col in zip(ch.series, (G1, T1)):
        s.graphicalProperties.line.solidFill = col
        s.graphicalProperties.line.width = 28575
        s.smooth = False
        s.marker.symbol = "circle"; s.marker.size = 5
        s.marker.graphicalProperties = GraphicalProperties(solidFill=col, ln=LineProperties(solidFill=col))
    anchor(d, ch, 2, 38, 8, 54)

    ch = BarChart(); ch.type = "bar"; ch.grouping = "clustered"; ch.gapWidth = 45
    ch.add_data(Reference(b, min_col=24, min_row=1, max_row=7), titles_from_data=True)
    ch.set_categories(Reference(b, min_col=23, min_row=2, max_row=7))
    base_chart(ch, legend=False)
    ch.x_axis.scaling.orientation = "maxMin"
    ch.y_axis.delete = True
    ch.series[0].graphicalProperties.solidFill = T2; ch.series[0].graphicalProperties.line.noFill = True
    ch.dataLabels = DataLabelList(); ch.dataLabels.showVal = True
    ch.dataLabels.showCatName = False; ch.dataLabels.showSerName = False; ch.dataLabels.showLegendKey = False
    ch.dataLabels.numFmt = '"R$" #,##0;;'
    ch.dataLabels.txPr = rich(900, G1, True)
    anchor(d, ch, 8, 38, 14, 54)
    d.row_dimensions[54].height = 16

    # meta de economia (B..G)  |  contas fixas (H..M)
    title(55, 2, 7, "META DE ECONOMIA DO MÊS")
    title(55, 8, 13, "CONTAS FIXAS  ·  PAGOU OU NÃO?")
    paint(d, 56, 65, 2, 7, WH); paint(d, 56, 65, 8, 13, WH)

    def line(r, lab, val, fmt=BRL, strong=False):
        d.row_dimensions[r].height = 22
        put(d, r, 2, lab, F(9, G1 if strong else TX, strong), al=LEFT, border=line_nv, to=(r, 5))
        put(d, r, 6, val, F(11 if strong else 10, T1 if strong else G1, True), fmt=fmt, al=RIGHT, border=line_nv, to=(r, 7))

    line(56, '="Guardar "&TEXT(metaPct,"0%")&" da renda do mês"', "=kMetaMes", strong=True)
    line(57, "Já guardei este mês", "=kGuardMes")
    line(58, "Falta guardar", "=kMetaFalta")
    put(d, 59, 2, "=MIN(MAX(kMetaPct,0),1)", F(9, G1, True), fmt="0%", al=LEFT, to=(59, 7))
    d.row_dimensions[59].height = 20
    d.conditional_formatting.add("B59:G59", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=T1, showValue=True))
    put(d, 61, 2, '="Meta da reserva: R$ "&FIXED(metaReserva,0)', F(9, G1, True), al=LEFT, to=(61, 5))
    put(d, 61, 6, '="Faltam R$ "&FIXED(MAX(metaReserva-kReserva,0),0)', F(9, TX), al=RIGHT, to=(61, 7))
    put(d, 62, 2, "=MIN(MAX(kResPct,0),1)", F(9, G1, True), fmt="0%", al=LEFT, to=(62, 7))
    d.row_dimensions[62].height = 20
    d.conditional_formatting.add("B62:G62", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1, color=T2, showValue=True))
    put(d, 64, 2, '="Para chegar à meta em 12 meses: guardar R$ "&FIXED(MAX(metaReserva-kReserva,0)/12,0)&"/mês  ≈  produzir R$ "'
                  '&FIXED(IF(OR(cfgComissao=0,metaPct=0),0,MAX(metaReserva-kReserva,0)/12/metaPct/cfgComissao),0)&"/mês na clínica."',
        F(8, TX, italic=True), al=Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1), to=(65, 7))

    put(d, 56, 8, "CONTA", F(7, TX, True), al=LEFT, border=line_nv, to=(56, 9))
    put(d, 56, 10, "VALOR", F(7, TX, True), al=RIGHT, border=line_nv)
    put(d, 56, 11, "VENCE", F(7, TX, True), al=CENTER, border=line_nv)
    put(d, 56, 12, "SITUAÇÃO", F(7, TX, True), al=LEFT, border=line_nv, to=(56, 13))
    for i in range(8):
        r = 57 + i
        src = CF1 + i
        br = 2 + i
        nm_ = f"'Lançamentos'!$I${src}"
        dia = f"'Lançamentos'!$K${src}"
        put(d, r, 8, f'=IF({nm_}="","",{nm_})', F(10, G1), al=LEFT, border=line_nv, to=(r, 9))
        put(d, r, 10, f"=IF({nm_}=\"\",\"\",'Lançamentos'!$J${src})", F(10, G1), fmt=BRL, al=RIGHT, border=line_nv)
        put(d, r, 11, f'=IF(OR({nm_}="",{dia}=""),"","dia "&{dia})', F(9, TX), al=CENTER, border=line_nv)
        put(d, r, 12, f'=IF({nm_}="","",IF(Base!$Z${br}>0,"Paga",IF(Base!$AA${br}>0,"Lançada · pendente",'
                      f'IF(selMes<DATE(YEAR(hoje),MONTH(hoje),1),"Não paga",'
                      f'IF(AND(selMes=DATE(YEAR(hoje),MONTH(hoje),1),{dia}<>"",DAY(hoje)>N({dia})),"Atrasada","A pagar")))))',
            F(10, G1, True), al=LEFT, border=line_nv, to=(r, 13))
    rng = "L57:M64"
    d.conditional_formatting.add(rng, FormulaRule(formula=['$L57="Paga"'], font=Font(color=T1, bold=True)))
    d.conditional_formatting.add(rng, FormulaRule(formula=['OR($L57="Atrasada",$L57="Não paga")'], fill=fill(G1), font=Font(color=P1, bold=True)))
    d.conditional_formatting.add(rng, FormulaRule(formula=['OR($L57="A pagar",$L57="Lançada · pendente")'], fill=fill(P2), font=Font(color=G1, bold=True)))
    put(d, 65, 8, '="Total fixo: R$ "&FIXED(kFixoTotal,2)&" / mês   ·   em aberto: R$ "&FIXED(kFixoAberto,2)', F(8, T1, True), al=LEFT, to=(65, 13))

    d.row_dimensions[66].height = 14
    put(d, 67, 2, "ODONTOLOGIA · TECNOLOGIA · DESIGN · CIÊNCIA", F(7, TXD, True), al=Alignment(horizontal="left", vertical="center"), to=(67, 7))
    put(d, 67, 8, "DANIEL DOS PASSOS GOMES ODONTOLOGIA LTDA · CNPJ 70.288.232/0001-72", F(7, TXD, True),
        al=Alignment(horizontal="right", vertical="center"), to=(67, 13))

    # proteção do painel (só Mês e Ano editáveis), sem senha
    d.protection.sheet = True
    d.sheet_view.zoomScale = 100
    d.print_area = "A1:N67"
    d.page_setup.orientation = "portrait"
    d.sheet_properties.pageSetUpPr.fitToPage = True
    d.page_setup.fitToWidth, d.page_setup.fitToHeight = 1, 1
    wb.active = 0

    if teste:
        D = dt.date
        rows = [
            [D(2026, 12, 1), "Comissão da semana", "Clínica 1", 1000, None],
            [D(2026, 12, 1), "Comissão", "Clínica 2", 500, "Pendente"],
            [D(2026, 12, 1), "TCC Ana", "Freelancer acadêmico", 800, None],
            [D(2026, 12, 1), "Claude", "Assinaturas", 110, None],
            [D(2026, 12, 1), "Mercado", "Alimentação", 200, "Pago / Recebido"],
            [D(2026, 12, 2), "Bel", "Contas fixas", 300, "Pendente"],
            [D(2026, 12, 1), "Reserva", "Guardar na reserva", 150, None],
            [D(2026, 12, 2), "Resgate", "Tirar da reserva", 50, None],
            [D(2027, 1, 5), "Comissão jan", "Clínica 1", 2000, None],
        ]
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                if v is not None:
                    lan.cell(HR + 1 + i, 2 + j, v)
    wb.save(out)


if __name__ == "__main__":
    build(sys.argv[1], teste="--teste" in sys.argv)
    print("ok", sys.argv[1])
