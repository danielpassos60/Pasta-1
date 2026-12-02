# -*- coding: utf-8 -*-
"""
Gerador do Sistema de Gestão Financeira — Daniel dos Passos Gomes Odontologia LTDA.

Uso:  python build_planilha.py <saida.xlsx> [--teste]
Com --teste, injeta dados temporários (somente para validação; nunca entregar).
"""
import re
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
from openpyxl.chart import BarChart, LineChart, DoughnutChart, Reference
from openpyxl.chart.series import DataPoint
from openpyxl.chart.shapes import GraphicalProperties
from openpyxl.chart.text import RichText
from openpyxl.chart.layout import Layout, ManualLayout
from openpyxl.drawing.line import LineProperties
from openpyxl.drawing.text import Paragraph, ParagraphProperties, CharacterProperties, Font as DFont
from openpyxl.utils import get_column_letter as L

# ------------------------------------------------------------------ identidade
G1, G2, G3 = "161718", "1E2021", "2A2C2E"          # grafite
P1, P2, NV = "F4F4F1", "ECECE8", "D6D6D3"          # papel, papel 2, névoa
T1, T2, T3 = "2F6B69", "3E7C7A", "7FB3B0"          # verde-água
TX, TXD = "4F5254", "A9ACAD"                       # texto secundário
WH = "FFFFFF"                                      # campos de preenchimento
FONT = "Century Gothic"   # substituto de Jost disponível no Excel Online (geométrica)

BRL = '"R$" #,##0.00;-"R$" #,##0.00'
BRL0 = '"R$" #,##0'
PCT = '0.0%'
DATA = 'dd/mm/yyyy'
MES = '[$-416]mmm/yy'
MES_LONGO = '[$-416]mmmm" de "yyyy'

ASSETS = Path(__file__).resolve().parent / "assets"


def fnt(size=10, color=G1, bold=False, italic=False):
    return Font(name=FONT, size=size, color=color, bold=bold, italic=italic)


def fill(c):
    return PatternFill("solid", fgColor=c)


thin_nv = Side(style="thin", color=NV)
thin_g3 = Side(style="thin", color=G3)
teal_line = Side(style="medium", color=T2)
UNLOCK = Protection(locked=False)


def paint(ws, r1, r2, c1, c2, color):
    f = fill(color)
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1):
            ws.cell(r, c).fill = f


def put(ws, r, c, v, font=None, fmt=None, align=None, fill_c=None, border=None, merge_to=None, unlock=False):
    cell = ws.cell(r, c, v)
    if font: cell.font = font
    if fmt: cell.number_format = fmt
    if align: cell.alignment = align
    if fill_c: cell.fill = fill(fill_c)
    if border: cell.border = border
    if unlock: cell.protection = UNLOCK
    if merge_to:
        r2, c2 = merge_to
        if fill_c:
            paint(ws, r, r2, c, c2, fill_c)
        if border:
            for rr in range(r, r2 + 1):
                for cc in range(c, c2 + 1):
                    ws.cell(rr, cc).border = border
        if unlock:
            for rr in range(r, r2 + 1):
                for cc in range(c, c2 + 1):
                    ws.cell(rr, cc).protection = UNLOCK
        ws.merge_cells(start_row=r, start_column=c, end_row=r2, end_column=c2)
    return cell


LEFT = Alignment(horizontal="left", vertical="center", indent=1)
LEFT0 = Alignment(horizontal="left", vertical="center")
RIGHT = Alignment(horizontal="right", vertical="center", indent=1)
CENTER = Alignment(horizontal="center", vertical="center")
WRAP = Alignment(horizontal="left", vertical="top", wrap_text=True, indent=1)
HEAD = Alignment(horizontal="left", vertical="center", wrap_text=True, indent=1)


def label(ws, r, c, text, color=T1, size=8, merge_to=None, fill_c=None):
    """Rótulo no estilo Syncopate: caixa alta, pequeno, negrito."""
    return put(ws, r, c, text.upper(), fnt(size, color, bold=True), align=LEFT0, merge_to=merge_to, fill_c=fill_c)


def section(ws, r, c, text, width_cols=4):
    """Numeração editorial '01 · TÍTULO' com traço verde-água curto abaixo."""
    label(ws, r, c, text, T1, 9)
    ws.cell(r, c).border = Border(bottom=teal_line)


def band(ws, title, subtitle, last_col, link=True):
    ws.row_dimensions[1].height = 40
    ws.row_dimensions[2].height = 20
    paint(ws, 1, 2, 1, last_col + 1, G1)
    put(ws, 1, 2, title.upper(), fnt(18, P1), align=Alignment(vertical="bottom", indent=0))
    put(ws, 2, 2, subtitle.upper(), fnt(8, T3, bold=True), align=Alignment(vertical="center"))
    if link:
        c = put(ws, 1, last_col, "← DASHBOARD", fnt(8, T3, bold=True),
                align=Alignment(horizontal="right", vertical="bottom"))
        c.hyperlink = "#'Dashboard'!A1"


def bg(ws, rows, cols):
    paint(ws, 1, rows, 1, cols, P1)


def widths(ws, d):
    for k, v in d.items():
        ws.column_dimensions[k].width = v


# ------------------------------------------------------------------ tabelas
_rx = re.compile(r"\[@([^\]]+)\]")


def expand(f, tname):
    return _rx.sub(lambda m: f"{tname}[[#This Row],[{m.group(1)}]]", f)


def add_table(ws, tname, hr, c0, cols, nrows, data=None, row_height=None):
    """cols: lista de dicts {h, w, kind: in|calc, fmt, f, al}.  data: lista de linhas (só colunas 'in')."""
    data = data or []
    for j, col in enumerate(cols):
        c = c0 + j
        cell = ws.cell(hr, c, col["h"])
        calc = col.get("kind") == "calc"
        cell.fill = fill(T1 if calc else G1)
        cell.font = fnt(8, P1, bold=True)
        cell.alignment = HEAD
        cell.border = Border(bottom=Side(style="thin", color=G1))
        if col.get("w"):
            ws.column_dimensions[L(c)].width = col["w"]
    ws.row_dimensions[hr].height = 30
    in_cols = [j for j, col in enumerate(cols) if col.get("kind") != "calc"]
    for i in range(nrows):
        r = hr + 1 + i
        if row_height:
            ws.row_dimensions[r].height = row_height
        rowdata = data[i] if i < len(data) else None
        for j, col in enumerate(cols):
            c = c0 + j
            cell = ws.cell(r, c)
            calc = col.get("kind") == "calc"
            if calc:
                cell.value = "=" + expand(col["f"], tname)
                cell.fill = fill(P2)
                cell.font = fnt(9, TX)
            else:
                if rowdata is not None:
                    k = in_cols.index(j)
                    if k < len(rowdata) and rowdata[k] is not None:
                        cell.value = rowdata[k]
                cell.fill = fill(WH)
                cell.font = fnt(10, G1)
                cell.protection = UNLOCK
            cell.border = Border(bottom=thin_nv)
            cell.alignment = col.get("al", LEFT)
            if col.get("fmt"):
                cell.number_format = col["fmt"]
    ref = f"{L(c0)}{hr}:{L(c0 + len(cols) - 1)}{hr + nrows}"
    t = Table(displayName=tname, ref=ref)
    tcs = []
    for j, col in enumerate(cols):
        tc = TableColumn(id=j + 1, name=col["h"])
        if col.get("kind") == "calc":
            tc.calculatedColumnFormula = TableFormula(attr_text=expand(col["f"], tname))
        tcs.append(tc)
    t.tableColumns = tcs
    t.tableStyleInfo = TableStyleInfo(name="TableStyleLight1", showRowStripes=False,
                                      showColumnStripes=False, showFirstColumn=False, showLastColumn=False)
    ws.add_table(t)
    pos = {col["h"]: c0 + j for j, col in enumerate(cols)}
    return pos


def list_table(ws, tname, hr, c, header, values, width=24, fmt=None, extra_cols=None):
    """Tabela simples de cadastro (aba Configurações, sem proteção)."""
    cols = [{"h": header, "w": width, "fmt": fmt}] + (extra_cols or [])
    data = [v if isinstance(v, (list, tuple)) else [v] for v in values] or [[None]]
    return add_table(ws, tname, hr, c, cols, max(1, len(data)), data, row_height=18)


def dn(wb, name, ref):
    wb.defined_names[name] = DefinedName(name, attr_text=ref)


def dv(ws, formula, rng, strict=True, title=None, msg=None, kind="list"):
    d = DataValidation(type=kind, formula1=formula, allow_blank=True, showDropDown=False)
    d.showErrorMessage = strict
    d.errorStyle = "stop"
    if title:
        d.errorTitle = title
        d.error = msg or "Escolha um valor da lista."
    d.showInputMessage = False
    ws.add_data_validation(d)
    d.add(rng)
    return d


def protect(ws):
    p = ws.protection
    p.sheet = True
    p.autoFilter = False
    p.sort = False
    p.formatColumns = False
    p.formatRows = False
    p.formatCells = False
    p.selectLockedCells = False
    p.selectUnlockedCells = False


# ------------------------------------------------------------------ gráficos
def _cp(size=800, color=TX, bold=False):
    return CharacterProperties(latin=DFont(typeface=FONT), sz=size, solidFill=color, b=bold)


def _rt(size=800, color=TX):
    cp = _cp(size, color)
    return RichText(p=[Paragraph(pPr=ParagraphProperties(defRPr=cp), endParaRPr=cp)])


def style_chart(ch, axes=True, legend=True, money=True):
    ch.roundedCorners = False
    ch.style = 2
    ch.graphical_properties = GraphicalProperties(solidFill=P1, ln=LineProperties(noFill=True))
    if legend:
        ch.legend.position = "b"
        ch.legend.overlay = False
        ch.legend.txPr = _rt(800, TX)
    else:
        ch.legend = None
    if axes:
        ch.x_axis.delete = False
        ch.y_axis.delete = False
        ch.x_axis.txPr = _rt(750, TX)
        ch.y_axis.txPr = _rt(750, TX)
        ch.y_axis.majorGridlines.spPr = GraphicalProperties(ln=LineProperties(solidFill=NV, w=6350))
        ch.y_axis.spPr = GraphicalProperties(ln=LineProperties(noFill=True))
        ch.x_axis.spPr = GraphicalProperties(ln=LineProperties(solidFill=TXD, w=6350))
        if money:
            ch.y_axis.number_format = BRL0
            ch.y_axis.numFmt.sourceLinked = False if ch.y_axis.numFmt else None
        ch.x_axis.majorTickMark = "none"
        ch.y_axis.majorTickMark = "none"
    ch.title = None
    ch.plot_visible_only = False
    ch.display_blanks = "gap"


def color_series(s, color, line=False, width=28575):
    if line:
        s.graphicalProperties.line.solidFill = color
        s.graphicalProperties.line.width = width
        s.smooth = False
        s.marker.symbol = "circle"
        s.marker.size = 5
        s.marker.graphicalProperties = GraphicalProperties(solidFill=color, ln=LineProperties(solidFill=color))
    else:
        s.graphicalProperties.solidFill = color
        s.graphicalProperties.line.noFill = True


# ==================================================================== BUILD
def build(out, teste=False):
    wb = Workbook()
    ws_d = wb.active
    ws_d.title = "Dashboard"
    ws_l = wb.create_sheet("Lançamentos")
    ws_c = wb.create_sheet("Contas Fixas")
    ws_r = wb.create_sheet("Receitas e Metas")
    ws_g = wb.create_sheet("Configurações")
    ws_s = wb.create_sheet("Sistema")

    for ws in wb.worksheets:
        ws.sheet_view.showGridLines = False
        ws.sheet_view.zoomScale = 100
    tab = {ws_d: G1, ws_l: T1, ws_c: T2, ws_r: T3, ws_g: TXD, ws_s: NV}
    for ws, c in tab.items():
        ws.sheet_properties.tabColor = c

    # =========================================================== CONFIGURAÇÕES
    g = ws_g
    bg(g, 80, 22)
    widths(g, {"A": 2, "B": 30, "C": 16, "D": 4})
    band(g, "Configurações e instruções", "05 · Cadastros, parâmetros e listas suspensas", 20)

    section(g, 4, 2, "01 · Parâmetros")
    params = [
        ("Data inicial do controle", dt.date(2026, 12, 1), DATA, "cfgInicio"),
        ("Saldo inicial em conta (01/12/2026)", 0, BRL, "cfgSaldoIni"),
        ("Saldo inicial da reserva", 0, BRL, "cfgReservaIni"),
        ("Comissão padrão geral", 0.25, '0%', "cfgComissao"),
        ("Aviso de vencimento próximo (dias)", 5, '0', "cfgAlerta"),
    ]
    for i, (lab, val, fmt, nm) in enumerate(params):
        r = 6 + i
        put(g, r, 2, lab, fnt(9, TX), align=LEFT0, border=Border(bottom=thin_nv))
        put(g, r, 3, val, fnt(10, G1), fmt=fmt, align=RIGHT, fill_c=WH, border=Border(bottom=thin_nv), unlock=True)
        dn(wb, nm, f"'Configurações'!$C${r}")
        g.row_dimensions[r].height = 20
    put(g, 12, 2, "Informe o saldo que já existe em conta/reserva em 01/12/2026. Os demais valores partem dos lançamentos.",
        fnt(8, TX, italic=True), align=WRAP, merge_to=(13, 3))
    put(g, 15, 2, "IDENTIFICAÇÃO", fnt(8, T1, bold=True), align=LEFT0)
    for i, t in enumerate(["DANIEL DOS PASSOS GOMES ODONTOLOGIA LTDA", "CNPJ 70.288.232/0001-72",
                           "Responsável: Daniel dos Passos Gomes"]):
        put(g, 16 + i, 2, t, fnt(9, G1 if i == 0 else TX, bold=(i == 0)), align=LEFT0, merge_to=(16 + i, 3))

    # instruções (à direita, acima das listas)
    section(g, 4, 5, "02 · Como usar")
    instr = [
        ("LANÇAMENTOS É A ÚNICA FONTE DO DINHEIRO.", "Tudo o que entra ou sai da conta — e toda movimentação da reserva — é registrado só lá. As outras abas são controle e se integram por fórmulas."),
        ("RECEITA", "Tipo “Receita”, categoria (Odontologia, Freelancer acadêmico…), origem (Clínica 1, Clínica 2, Freelancer…). Status “Recebido” quando o dinheiro cair; “Pendente” não entra no saldo nem na meta."),
        ("DESPESA", "Tipo “Despesa”. Status “Pago” quando quitada. “Pendente”/“Atrasado” aparecem em Contas pendentes."),
        ("CONTA FIXA", "Cadastrar em Contas Fixas NÃO gera despesa. Ao pagar, lance em Lançamentos e escolha a conta em “Conta fixa vinculada”: o status vira “Pago” sozinho, sem duplicidade."),
        ("PRODUÇÃO ODONTOLÓGICA", "Registre cada atendimento em Receitas e Metas › Produção. A comissão (25% ou o % informado) é calculada. Quando a clínica pagar, lance o valor em Lançamentos (Receita · Odontologia · Origem = clínica). Produção não altera o saldo."),
        ("FREELANCER", "Registre o trabalho em Receitas e Metas › Trabalhos acadêmicos. Ao receber, lance em Lançamentos (Receita · Freelancer acadêmico · Origem Freelancer · cliente)."),
        ("RESERVA", "Ao separar dinheiro: “Transferência para reserva” (Status Pago). Ao usar: “Resgate da reserva” (Status Recebido). Não são despesa nem renda nova."),
        ("NOVOS CADASTROS", "Digite na primeira linha vazia logo abaixo de cada lista desta aba: a tabela se expande e as listas suspensas se atualizam. As 2 primeiras clínicas e as 2 primeiras categorias de receita alimentam os cartões do Dashboard — mantenha a ordem."),
        ("CORES", "Células brancas (cabeçalho grafite) = preencher. Células cinza (cabeçalho verde-água) = automáticas e protegidas. As abas estão protegidas SEM senha: Revisão › Desproteger Planilha só para ampliar tabelas além do limite (2.000 lançamentos)."),
    ]
    widths(g, {"E": 2})
    for i, (h, t) in enumerate(instr):
        r = 6 + i * 2
        put(g, r, 6, f"{i + 1:02d} · {h}", fnt(8, T1, bold=True), align=LEFT0, merge_to=(r, 20))
        put(g, r + 1, 6, t, fnt(9, G1), align=Alignment(wrap_text=True, vertical="top"), merge_to=(r + 1, 20))
        g.row_dimensions[r].height = 15
        g.row_dimensions[r + 1].height = 30

    section(g, 26, 2, "03 · Listas editáveis")
    put(g, 27, 2, "Para incluir: escreva na linha logo abaixo da última linha de cada lista.",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(27, 8))
    HR = 29
    clinicas = [["Clínica 1", "Comissão sobre produção", 0.25], ["Clínica 2", "Comissão sobre produção", 0.25]]
    if teste:
        clinicas.append(["Clínica 3", "Clínica de teste", 0.30])
    add_table(g, "tblClinicas", HR, 2, [
        {"h": "Clínica", "w": 30},
        {"h": "Descrição", "w": 16},
        {"h": "Comissão padrão", "w": 11, "fmt": '0%', "al": RIGHT},
    ], len(clinicas), clinicas, row_height=18)
    widths(g, {"E": 2})
    list_table(g, "tblOrigens", HR, 6, "Outras origens", ["Freelancer", "Pessoal", "Outros"], 16)
    widths(g, {"G": 2})
    list_table(g, "tblCatReceita", HR, 8, "Categorias de receita",
               ["Odontologia", "Freelancer acadêmico", "Outros serviços", "Outras receitas"], 22)
    widths(g, {"I": 2})
    cat_desp = ["Contas fixas", "Alimentação", "Transporte", "Moradia", "Saúde", "Educação",
                "Materiais odontológicos", "Impostos e taxas", "Assinaturas", "Lazer", "Compras", "Outros"]
    if teste:
        cat_desp.append("Pets")
    list_table(g, "tblCatDespesa", HR, 10, "Categorias de despesa", cat_desp, 22)
    widths(g, {"K": 2})
    list_table(g, "tblFormas", HR, 12, "Formas de pagamento",
               ["PIX", "Dinheiro", "Cartão de débito", "Cartão de crédito", "Transferência bancária", "Boleto", "Outros"], 20)
    widths(g, {"M": 2})
    list_table(g, "tblClientes", HR, 14, "Clientes (freelancer)", ["Ana Teste"] if teste else [], 22)
    widths(g, {"O": 2})
    list_table(g, "tblServicos", HR, 16, "Serviços acadêmicos",
               ["TCC", "Artigo científico", "Apresentação e slides", "Relatório", "Revisão", "Outros serviços acadêmicos"], 24)
    widths(g, {"Q": 2})
    list_table(g, "tblMetasEcon", HR, 18, "Metas de economia", [0.10, 0.15], 12, fmt='0%')
    widths(g, {"S": 2, "T": 4})

    D0 = HR + 1  # primeira linha de dados das listas
    lists = {"lstClinicas": ("B", "tblClinicas[Clínica]"), "lstCatRec": ("H", "tblCatReceita[Categorias de receita]"),
             "lstCatDesp": ("J", "tblCatDespesa[Categorias de despesa]"), "lstFormas": ("L", "tblFormas[Formas de pagamento]"),
             "lstClientes": ("N", "tblClientes[Clientes (freelancer)]"), "lstServicos": ("P", "tblServicos[Serviços acadêmicos]"),
             "lstMetasEcon": ("R", "tblMetasEcon[Metas de economia]")}
    for nm, (col, sref) in lists.items():
        dn(wb, nm, f"OFFSET('Configurações'!${col}${D0},0,0,MAX(1,COUNTA({sref})),1)")

    # =========================================================== SISTEMA (oculta)
    s = ws_s
    s.sheet_state = "hidden"
    s["A1"], s["B1"], s["C1"], s["D1"], s["E1"], s["F1"], s["G1"] = (
        "Tipo", "Status", "Periodicidade", "Status do serviço", "Meses", "Sim/Não", "Reserva")
    for i, v in enumerate(["Receita", "Despesa", "Transferência para reserva", "Resgate da reserva"]):
        s.cell(2 + i, 1, v)
    for i, v in enumerate(["Recebido", "Pendente", "Pago", "Atrasado"]):
        s.cell(2 + i, 2, v)
    for i, v in enumerate(["Mensal", "Semanal", "Anual", "Eventual"]):
        s.cell(2 + i, 3, v)
    for i, v in enumerate(["A iniciar", "Em andamento", "Entregue", "Cancelado"]):
        s.cell(2 + i, 4, v)
    meses = ["Atual", "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto",
             "Setembro", "Outubro", "Novembro", "Dezembro"]
    for i, v in enumerate(meses):
        s.cell(2 + i, 5, v)
    s["F2"], s["F3"] = "Sim", "Não"
    s["G2"] = "Reserva financeira"
    dn(wb, "lstTipo", "Sistema!$A$2:$A$5")
    dn(wb, "lstStatus", "Sistema!$B$2:$B$5")
    dn(wb, "lstPeriod", "Sistema!$C$2:$C$5")
    dn(wb, "lstStatusServ", "Sistema!$D$2:$D$5")
    dn(wb, "lstMeses", "Sistema!$E$2:$E$14")
    dn(wb, "lstSimNao", "Sistema!$F$2:$F$3")
    dn(wb, "lstCatRes", "Sistema!$G$2")
    # origens combinadas: clínicas + outras origens
    s["H1"] = "Origens"
    s["I1"] = "=COUNTA(tblClinicas[Clínica])+COUNTA(tblOrigens[Outras origens])"
    nC = "COUNTA(tblClinicas[Clínica])"
    nO = "COUNTA(tblOrigens[Outras origens])"
    for k in range(1, 41):
        s.cell(1 + k, 8, f'=IF({k}<={nC},INDEX(tblClinicas[Clínica],{k}),IF({k}-{nC}<={nO},INDEX(tblOrigens[Outras origens],{k}-{nC}),""))')
    dn(wb, "lstOrigem", "OFFSET(Sistema!$H$2,0,0,MAX(1,Sistema!$I$1),1)")
    # anos
    s["K1"] = "Anos"
    s["K2"] = "Atual"
    for k in range(1, 36):
        s.cell(2 + k, 11, f"=YEAR(cfgInicio)+{k - 1}")
    dn(wb, "lstAnos", "Sistema!$K$2:$K$37")

    # KPIs (nomes definidos)
    kpis = [
        ("cfgHoje", "=TODAY()", DATA),
        ("selMes", '=DATE(IF(OR(Dashboard!$G$6="Atual",Dashboard!$G$6=""),YEAR(cfgHoje),Dashboard!$G$6),'
                   'IF(OR(Dashboard!$D$6="Atual",Dashboard!$D$6=""),MONTH(cfgHoje),MATCH(Dashboard!$D$6,Sistema!$E$3:$E$14,0)),1)', DATA),
        ("selFim", "=EOMONTH(selMes,0)", DATA),
        ("selAno", "=YEAR(selMes)", "0"),
        ("kRec", '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes)', BRL),
        ("kRecPend", '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Não",tblLanc[Mês],selMes)', BRL),
        ("kDesp", '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Despesa",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes)', BRL),
        ("kDespPend", '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Despesa",tblLanc[Efetivado],"Não",tblLanc[Mês],selMes)', BRL),
        ("kResult", "=kRec-kDesp", BRL),
        ("kTransf", '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Transferência para reserva",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes)', BRL),
        ("kResg", '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Resgate da reserva",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes)', BRL),
        ("kGuard", "=kTransf-kResg", BRL),
        ("kSaldo", '=cfgSaldoIni+SUMIFS(tblLanc[Movimento no saldo],tblLanc[Data],"<="&selFim)', BRL),
        ("kReserva", '=cfgReservaIni+SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Transferência para reserva",tblLanc[Efetivado],"Sim",tblLanc[Data],"<="&selFim)'
                     '-SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Resgate da reserva",tblLanc[Efetivado],"Sim",tblLanc[Data],"<="&selFim)', BRL),
        ("kPatrim", "=kSaldo+kReserva", BRL),
        ("nomeClin1", '=IFERROR(INDEX(tblClinicas[Clínica],1)&"","")', None),
        ("nomeClin2", '=IFERROR(INDEX(tblClinicas[Clínica],2)&"","")', None),
        ("kClin1", '=IF(nomeClin1="",0,SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes,tblLanc[Origem],nomeClin1))', BRL),
        ("kClin2", '=IF(nomeClin2="",0,SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes,tblLanc[Origem],nomeClin2))', BRL),
        ("kComClin1", '=SUMIFS(tblProducao[Valor da comissão],tblProducao[Clínica],nomeClin1,tblProducao[Data do atendimento],">="&selMes,tblProducao[Data do atendimento],"<="&selFim)', BRL),
        ("kComClin2", '=SUMIFS(tblProducao[Valor da comissão],tblProducao[Clínica],nomeClin2,tblProducao[Data do atendimento],">="&selMes,tblProducao[Data do atendimento],"<="&selFim)', BRL),
        ("catOdonto", '=IFERROR(INDEX(tblCatReceita[Categorias de receita],1)&"","")', None),
        ("catAcad", '=IFERROR(INDEX(tblCatReceita[Categorias de receita],2)&"","")', None),
        ("kOdonto", '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes,tblLanc[Categoria],catOdonto)', BRL),
        ("kAcad", '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes,tblLanc[Categoria],catAcad)', BRL),
        ("kFreelaAReceber", "=SUM(tblFreela[A receber])", BRL),
        ("kFixMes", "=SUM(tblContas[Equivalente mensal])", BRL),
        ("kFixAno", "=SUM(tblContas[Equivalente anual])", BRL),
        ("kDespAbertas", '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Despesa",tblLanc[Efetivado],"Não")', BRL),
        ("kPend", "=SUM(tblContas[Valor em aberto])+kDespAbertas", BRL),
        ("kPendQtd", '=COUNTIF(tblContas[Valor em aberto],">0")+COUNTIFS(tblLanc[Tipo],"Despesa",tblLanc[Efetivado],"Não")', "0"),
        ("kAtrasQtd", '=COUNTIFS(tblContas[Status],"Atrasado",tblContas[Valor em aberto],">0")+COUNTIFS(tblLanc[Tipo],"Despesa",tblLanc[Status],"Atrasado")'
                      '+COUNTIFS(tblLanc[Tipo],"Despesa",tblLanc[Status],"Pendente",tblLanc[Data],"<"&cfgHoje)', "0"),
        ("kPctRes", "=IF(kRec=0,0,kGuard/kRec)", PCT),
        ("kMetaDev", "=ROUND(kRec*metaEcon,2)", BRL),
        ("kMetaFalta", "=MAX(kMetaDev-kGuard,0)", BRL),
        ("kMetaPct", "=IF(kMetaDev=0,0,kGuard/kMetaDev)", PCT),
        ("kMedia3", '=(SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Transferência para reserva",tblLanc[Efetivado],"Sim",tblLanc[Data],">="&EDATE(selMes,-2),tblLanc[Data],"<="&selFim)'
                    '-SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Resgate da reserva",tblLanc[Efetivado],"Sim",tblLanc[Data],">="&EDATE(selMes,-2),tblLanc[Data],"<="&selFim))/3', BRL),
    ]
    s["W1"], s["X1"] = "Indicador", "Valor"
    for i, (nm, f, fmt) in enumerate(kpis):
        r = 2 + i
        s.cell(r, 23, nm)
        c = s.cell(r, 24, f)
        if fmt:
            c.number_format = fmt
        dn(wb, nm, f"Sistema!$X${r}")

    # fontes de receita do mês (para ranking)
    s["P1"], s["Q1"], s["R1"] = "Fonte", "Valor", "Chave"
    for k in range(1, 41):
        r = 1 + k
        s.cell(r, 16, f"=H{r}")
        s.cell(r, 17, f'=IF(H{r}="","",SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes,tblLanc[Origem],H{r}))')
        s.cell(r, 18, f'=IF(H{r}="","",Q{r}+({100 - k})/10000000)')
    s["S1"], s["T1"], s["U1"] = "Categoria", "Valor", "Chave"
    for k in range(1, 41):
        r = 1 + k
        s.cell(r, 19, f'=IFERROR(IF(INDEX(tblCatDespesa[Categorias de despesa],{k})="","",INDEX(tblCatDespesa[Categorias de despesa],{k})&""),"")')
        s.cell(r, 20, f'=IF(S{r}="","",SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Despesa",tblLanc[Efetivado],"Sim",tblLanc[Mês],selMes,tblLanc[Categoria],S{r}))')
        s.cell(r, 21, f'=IF(S{r}="","",T{r}+({100 - k})/10000000)')
    protect(s)

    # =========================================================== LANÇAMENTOS
    l = ws_l
    NL = 2000
    bg(l, 4, 18)
    band(l, "Lançamentos financeiros", "02 · Registro diário — única fonte de verdade do dinheiro", 16)
    l.row_dimensions[3].height = 22
    put(l, 3, 2, "PREENCHER", fnt(7, G1, bold=True), align=LEFT, fill_c=WH, border=Border(left=Side(style="thick", color=G1)))
    put(l, 3, 3, "Células brancas · cabeçalho grafite", fnt(8, TX), align=LEFT0)
    put(l, 3, 5, "AUTOMÁTICO", fnt(7, P1, bold=True), align=LEFT, fill_c=T1)
    put(l, 3, 6, "Cálculo protegido · cabeçalho verde-água", fnt(8, TX), align=LEFT0)
    put(l, 3, 9, "Só entra no saldo o que estiver “Recebido” ou “Pago”.", fnt(8, T1, italic=True), align=LEFT0)
    lcols = [
        {"h": "Data", "w": 12, "fmt": DATA},
        {"h": "Descrição", "w": 30},
        {"h": "Tipo", "w": 23},
        {"h": "Categoria", "w": 21},
        {"h": "Origem", "w": 14},
        {"h": "Clínica ou cliente", "w": 20},
        {"h": "Forma de pagamento", "w": 19},
        {"h": "Valor", "w": 14, "fmt": BRL, "al": RIGHT},
        {"h": "Status", "w": 12},
        {"h": "Observações", "w": 28},
        {"h": "Conta fixa vinculada", "w": 18},
        {"h": "Mês", "w": 10, "kind": "calc", "fmt": MES,
         "f": 'IF([@Data]="","",DATE(YEAR([@Data]),MONTH([@Data]),1))'},
        {"h": "Efetivado", "w": 10, "kind": "calc",
         "f": 'IF([@Valor]="","",IF(OR([@Status]="Recebido",[@Status]="Pago"),"Sim","Não"))'},
        {"h": "Movimento no saldo", "w": 15, "kind": "calc", "fmt": BRL, "al": RIGHT,
         "f": 'IF([@Valor]="","",IF([@Efetivado]<>"Sim",0,IF(OR([@Tipo]="Receita",[@Tipo]="Resgate da reserva"),[@Valor],'
              'IF(OR([@Tipo]="Despesa",[@Tipo]="Transferência para reserva"),-[@Valor],0))))'},
        {"h": "Alerta", "w": 24, "kind": "calc",
         "f": 'IF(AND([@Valor]="",[@Data]="",[@Tipo]=""),"",IF([@Data]="","Informe a data",IF([@Tipo]="","Informe o tipo",'
              'IF([@Valor]="","Informe o valor",IF([@Status]="","Informe o status",IF(AND([@Tipo]="Receita",[@Status]="Pago"),"Receita: use Recebido",'
              'IF(AND([@Tipo]="Despesa",[@Status]="Recebido"),"Despesa: use Pago",IF(AND([@Status]="Pendente",[@Data]<cfgHoje),"Vencido: marque Atrasado","OK"))))))))'},
    ]
    LH = 4
    lpos = add_table(l, "tblLanc", LH, 2, lcols, NL)
    widths(l, {"A": 2, "Q": 2})
    l.freeze_panes = "C5"
    LR = f"{LH + 1}:{LH + NL}"
    r1, r2 = LH + 1, LH + NL

    def col_rng(pos, h):
        c = L(pos[h])
        return f"{c}{r1}:{c}{r2}", c

    rng, cD = col_rng(lpos, "Data")
    dv(l, "DATE(2000,1,1)", rng, title="Data inválida", msg="Informe uma data no formato DD/MM/AAAA.", kind="date").operator = "greaterThan"
    rng, cT = col_rng(lpos, "Tipo")
    dv(l, "lstTipo", rng, title="Tipo", msg="Escolha: Receita, Despesa, Transferência para reserva ou Resgate da reserva.")
    rng, _ = col_rng(lpos, "Categoria")
    dv(l, f'IF(${cT}{r1}="Despesa",lstCatDesp,IF(OR(${cT}{r1}="Transferência para reserva",${cT}{r1}="Resgate da reserva"),lstCatRes,lstCatRec))',
       rng, title="Categoria", msg="Escolha uma categoria da lista (cadastre novas em Configurações).")
    rng, cO = col_rng(lpos, "Origem")
    dv(l, "lstOrigem", rng, title="Origem", msg="Escolha uma origem (cadastre novas clínicas/origens em Configurações).")
    rng, _ = col_rng(lpos, "Clínica ou cliente")
    dv(l, f"IF(ISNUMBER(MATCH(${cO}{r1},lstClinicas,0)),lstClinicas,lstClientes)", rng, strict=False)
    rng, _ = col_rng(lpos, "Forma de pagamento")
    dv(l, "lstFormas", rng, title="Forma de pagamento", msg="Escolha da lista (cadastre novas em Configurações).")
    rng, cV = col_rng(lpos, "Valor")
    d = dv(l, "0", rng, title="Valor", msg="Informe um valor positivo. O tipo define se entra ou sai.", kind="decimal")
    d.operator = "greaterThanOrEqual"
    rng, cS = col_rng(lpos, "Status")
    dv(l, "lstStatus", rng, title="Status", msg="Escolha: Recebido, Pendente, Pago ou Atrasado.")
    rng, _ = col_rng(lpos, "Conta fixa vinculada")
    dv(l, "lstContas", rng, title="Conta fixa", msg="Escolha uma conta cadastrada em Contas Fixas (ou deixe em branco).")

    # formatação condicional discreta
    st_rng = f"{cS}{r1}:{cS}{r2}"
    l.conditional_formatting.add(st_rng, FormulaRule(formula=[f'${cS}{r1}="Atrasado"'], fill=fill(G1), font=Font(color=P1, bold=True)))
    l.conditional_formatting.add(st_rng, FormulaRule(formula=[f'${cS}{r1}="Pendente"'], font=Font(color=T1, bold=True)))
    l.conditional_formatting.add(f"{cD}{r1}:{cD}{r2}",
                                 FormulaRule(formula=[f'AND(${cS}{r1}="Pendente",${cD}{r1}<>"",${cD}{r1}<cfgHoje)'], fill=fill(T3)))
    cA = L(lpos["Alerta"])
    l.conditional_formatting.add(f"{cA}{r1}:{cA}{r2}",
                                 FormulaRule(formula=[f'AND(${cA}{r1}<>"",${cA}{r1}<>"OK")'], font=Font(color=T1, bold=True)))
    cMv = L(lpos["Movimento no saldo"])
    l.conditional_formatting.add(f"{cMv}{r1}:{cMv}{r2}", FormulaRule(formula=[f'AND(ISNUMBER(${cMv}{r1}),${cMv}{r1}<0)'], font=Font(color=G1)))
    protect(l)

    # =========================================================== CONTAS FIXAS
    c = ws_c
    NC = 40
    bg(c, 22 + NC, 23)
    band(c, "Contas fixas e planejamento", "03 · Cadastro de despesas recorrentes — cadastrar não é pagar", 21)
    ccols = [
        {"h": "Conta", "w": 22},
        {"h": "Categoria", "w": 17},
        {"h": "Valor", "w": 13, "fmt": BRL, "al": RIGHT},
        {"h": "Dia do vencimento", "w": 11, "fmt": "0", "al": CENTER},
        {"h": "Mês do vencimento anual", "w": 11, "fmt": "0", "al": CENTER},
        {"h": "Periodicidade", "w": 13},
        {"h": "Forma de pagamento", "w": 17},
        {"h": "Ativa", "w": 8, "al": CENTER},
        {"h": "Equivalente mensal", "w": 13, "kind": "calc", "fmt": BRL, "al": RIGHT,
         "f": 'IF([@Conta]="","",IF([@Ativa]="Não",0,IF([@Periodicidade]="Semanal",[@Valor]*52/12,IF([@Periodicidade]="Anual",[@Valor]/12,IF([@Periodicidade]="Eventual",0,N([@Valor]))))))'},
        {"h": "Equivalente anual", "w": 13, "kind": "calc", "fmt": BRL, "al": RIGHT,
         "f": 'IF([@Conta]="","",IF([@Ativa]="Não",0,IF([@Periodicidade]="Semanal",[@Valor]*52,IF([@Periodicidade]="Anual",N([@Valor]),IF([@Periodicidade]="Eventual",0,[@Valor]*12)))))'},
        {"h": "Vencimento do ciclo", "w": 12, "kind": "calc", "fmt": DATA,
         "f": 'IF(OR([@Conta]="",[@Dia do vencimento]="",[@Periodicidade]="Eventual"),"",IF([@Periodicidade]="Semanal",cfgHoje+MOD([@Dia do vencimento]-WEEKDAY(cfgHoje),7),'
              'IF([@Periodicidade]="Anual",IF([@Mês do vencimento anual]="","",IF(DATE(YEAR(cfgHoje),[@Mês do vencimento anual],MIN([@Dia do vencimento],DAY(EOMONTH(DATE(YEAR(cfgHoje),[@Mês do vencimento anual],1),0))))<cfgInicio,DATE(YEAR(cfgHoje)+1,[@Mês do vencimento anual],MIN([@Dia do vencimento],DAY(EOMONTH(DATE(YEAR(cfgHoje)+1,[@Mês do vencimento anual],1),0)))),DATE(YEAR(cfgHoje),[@Mês do vencimento anual],MIN([@Dia do vencimento],DAY(EOMONTH(DATE(YEAR(cfgHoje),[@Mês do vencimento anual],1),0)))))),'
              'DATE(YEAR(cfgHoje),MONTH(cfgHoje),MIN([@Dia do vencimento],DAY(EOMONTH(cfgHoje,0)))))))'},
        {"h": "Ciclo início", "w": 11, "kind": "calc", "fmt": DATA,
         "f": 'IF([@Conta]="","",IF([@Periodicidade]="Anual",IF([@Vencimento do ciclo]="",DATE(YEAR(cfgHoje),1,1),DATE(YEAR([@Vencimento do ciclo]),1,1)),'
              'IF([@Periodicidade]="Semanal",IF([@Vencimento do ciclo]="","",[@Vencimento do ciclo]-6),EOMONTH(cfgHoje,-1)+1)))'},
        {"h": "Ciclo fim", "w": 11, "kind": "calc", "fmt": DATA,
         "f": 'IF([@Conta]="","",IF([@Periodicidade]="Anual",IF([@Vencimento do ciclo]="",DATE(YEAR(cfgHoje),12,31),DATE(YEAR([@Vencimento do ciclo]),12,31)),'
              'IF([@Periodicidade]="Semanal",IF([@Vencimento do ciclo]="","",[@Vencimento do ciclo]),EOMONTH(cfgHoje,0))))'},
        {"h": "Pago no ciclo", "w": 13, "kind": "calc", "fmt": BRL, "al": RIGHT,
         "f": 'IF([@Conta]="","",IF([@Ciclo início]="",0,SUMIFS(tblLanc[Valor],tblLanc[Conta fixa vinculada],[@Conta],tblLanc[Tipo],"Despesa",'
              'tblLanc[Efetivado],"Sim",tblLanc[Data],">="&[@Ciclo início],tblLanc[Data],"<="&[@Ciclo fim])))'},
        {"h": "Lançamentos pendentes", "w": 11, "kind": "calc", "fmt": "0", "al": CENTER,
         "f": 'IF([@Conta]="","",IF([@Ciclo início]="",0,COUNTIFS(tblLanc[Conta fixa vinculada],[@Conta],tblLanc[Tipo],"Despesa",'
              'tblLanc[Efetivado],"Não",tblLanc[Data],">="&[@Ciclo início],tblLanc[Data],"<="&[@Ciclo fim])))'},
        {"h": "Próximo vencimento", "w": 12, "kind": "calc", "fmt": DATA,
         "f": 'IF([@Vencimento do ciclo]="","",IF([@Pago no ciclo]>0,IF([@Periodicidade]="Semanal",[@Vencimento do ciclo]+7,'
              'IF([@Periodicidade]="Anual",DATE(YEAR([@Vencimento do ciclo])+1,[@Mês do vencimento anual],MIN([@Dia do vencimento],'
              'DAY(EOMONTH(DATE(YEAR([@Vencimento do ciclo])+1,[@Mês do vencimento anual],1),0)))),'
              'DATE(YEAR(EDATE(cfgHoje,1)),MONTH(EDATE(cfgHoje,1)),MIN([@Dia do vencimento],DAY(EOMONTH(cfgHoje,1)))))),[@Vencimento do ciclo]))'},
        {"h": "Dias para vencer", "w": 9, "kind": "calc", "fmt": "0", "al": CENTER,
         "f": 'IF([@Próximo vencimento]="","",[@Próximo vencimento]-cfgHoje)'},
        {"h": "Status", "w": 16, "kind": "calc",
         "f": 'IF([@Conta]="","",IF([@Ativa]="Não","Inativa",IF([@Periodicidade]="Eventual","Eventual",IF([@Pago no ciclo]>0,"Pago",'
              'IF([@Vencimento do ciclo]="","Definir vencimento",IF([@Dias para vencer]<0,"Atrasado",IF([@Dias para vencer]<=cfgAlerta,"Vence em breve","Pendente")))))))'},
        {"h": "Valor em aberto", "w": 13, "kind": "calc", "fmt": BRL, "al": RIGHT,
         "f": 'IF([@Conta]="","",IF(AND([@Lançamentos pendentes]=0,OR([@Status]="Atrasado",AND([@Status]="Definir vencimento",[@Periodicidade]<>"Anual"),'
              'AND(OR([@Status]="Pendente",[@Status]="Vence em breve"),N([@Próximo vencimento])<=EOMONTH(cfgHoje,0)))),N([@Valor]),0))'},
        {"h": "Ordem", "w": 6, "kind": "calc",
         "f": 'IF(OR([@Próximo vencimento]="",[@Status]="Inativa"),"",[@Próximo vencimento]+ROW()/100000)'},
    ]
    contas = [
        ["Claude", "Assinaturas", 110.00, None, None, "Mensal", None, "Sim"],
        ["Spotify", "Assinaturas", 19.90, None, None, "Mensal", None, "Sim"],
        ["Internet TIM", "Contas fixas", 67.00, None, None, "Mensal", None, "Sim"],
        ["Bel", "Contas fixas", 300.00, None, None, "Mensal", None, "Sim"],
    ]
    if teste:
        contas[0][3] = 5      # Claude dia 5 (pago via lançamento)
        contas[1][3] = 1      # Spotify dia 1 -> atrasado
        contas[2][3] = 6      # Internet dia 6 -> vence em breve
        contas[3][3] = 20     # Bel dia 20 -> lançamento pendente vinculado
        contas.append(["Seguro", "Outros", 1200.00, 15, 3, "Anual", "Boleto", "Sim"])
        contas.append(["Academia", "Saúde", 30.00, 2, None, "Semanal", "PIX", "Sim"])
    CH = 21
    cpos = add_table(c, "tblContas", CH, 2, ccols, NC, contas)
    widths(c, {"A": 2, "W": 2})
    dn(wb, "lstContas", f"OFFSET('Contas Fixas'!$B${CH + 1},0,0,MAX(1,COUNTA(tblContas[Conta])),1)")
    cr1, cr2 = CH + 1, CH + NC

    def ccol(h):
        x = L(cpos[h])
        return f"{x}{cr1}:{x}{cr2}", x

    dv(c, "lstCatDesp", ccol("Categoria")[0], title="Categoria", msg="Escolha uma categoria de despesa.")
    d = dv(c, "0", ccol("Valor")[0], title="Valor", msg="Informe um valor positivo.", kind="decimal"); d.operator = "greaterThanOrEqual"
    d = dv(c, "1", ccol("Dia do vencimento")[0], title="Dia", msg="Mensal/anual: dia 1 a 31. Semanal: 1=domingo … 7=sábado.", kind="whole")
    d.operator = "between"; d.formula2 = "31"
    d = dv(c, "1", ccol("Mês do vencimento anual")[0], title="Mês", msg="Só para contas anuais: mês 1 a 12.", kind="whole")
    d.operator = "between"; d.formula2 = "12"
    dv(c, "lstPeriod", ccol("Periodicidade")[0], title="Periodicidade", msg="Mensal, Semanal, Anual ou Eventual.")
    dv(c, "lstFormas", ccol("Forma de pagamento")[0], title="Forma de pagamento", msg="Escolha da lista.")
    dv(c, "lstSimNao", ccol("Ativa")[0], title="Ativa", msg="Sim ou Não.")
    st, stc = ccol("Status")
    c.conditional_formatting.add(st, FormulaRule(formula=[f'${stc}{cr1}="Atrasado"'], fill=fill(G1), font=Font(color=P1, bold=True)))
    c.conditional_formatting.add(st, FormulaRule(formula=[f'${stc}{cr1}="Vence em breve"'], fill=fill(T3), font=Font(color=G1, bold=True)))
    c.conditional_formatting.add(st, FormulaRule(formula=[f'${stc}{cr1}="Pendente"'], font=Font(color=T1, bold=True)))
    c.conditional_formatting.add(st, FormulaRule(formula=[f'${stc}{cr1}="Definir vencimento"'], font=Font(color=T1, italic=True)))
    # colunas auxiliares discretas
    for h in ("Ciclo início", "Ciclo fim", "Lançamentos pendentes", "Ordem"):
        x = cpos[h]
        for r in range(cr1, cr2 + 1):
            c.cell(r, x).font = fnt(8, TXD)

    # resumo
    section(c, 4, 2, "01 · Resumo das contas")
    put(c, 5, 2, "Ciclo atual: mês corrente (anuais: ano corrente · semanais: semana do vencimento).",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(5, 7))
    put(c, 6, 4, "QTD.", fnt(7, TX, bold=True), align=CENTER)
    put(c, 6, 5, "VALOR", fnt(7, TX, bold=True), align=RIGHT, merge_to=(6, 6))
    sc = cpos
    resumo = [
        ("Total de despesas fixas mensais", None, "=kFixMes"),
        ("Total de despesas fixas anuais", None, "=kFixAno"),
        ("Contas pagas", '=COUNTIF(tblContas[Status],"Pago")', '=SUMIFS(tblContas[Pago no ciclo],tblContas[Status],"Pago")'),
        ("Contas pendentes", '=COUNTIF(tblContas[Status],"Pendente")+COUNTIF(tblContas[Status],"Definir vencimento")',
         '=SUMIFS(tblContas[Valor],tblContas[Status],"Pendente")+SUMIFS(tblContas[Valor],tblContas[Status],"Definir vencimento")'),
        ("Vencem em breve", '=COUNTIF(tblContas[Status],"Vence em breve")', '=SUMIFS(tblContas[Valor],tblContas[Status],"Vence em breve")'),
        ("Contas atrasadas", '=COUNTIF(tblContas[Status],"Atrasado")', '=SUMIFS(tblContas[Valor],tblContas[Status],"Atrasado")'),
    ]
    for i, (lab, q, v) in enumerate(resumo):
        r = 7 + i
        c.row_dimensions[r].height = 22
        b = Border(bottom=thin_nv)
        put(c, r, 2, lab, fnt(9, G1, bold=(i < 2)), align=LEFT0, merge_to=(r, 3), border=b)
        put(c, r, 4, q, fnt(10, TX), fmt="0", align=CENTER, border=b)
        put(c, r, 5, v, fnt(11, G1, bold=(i < 2)), fmt=BRL, align=RIGHT, merge_to=(r, 6), border=b)
    put(c, 14, 2, "Cadastrar uma conta não lança despesa. Ao pagar, registre em Lançamentos e escolha a conta em "
                  "“Conta fixa vinculada”: o status muda para Pago e a despesa entra uma única vez no fluxo.",
        fnt(8, T1, italic=True), align=Alignment(wrap_text=True, vertical="top"), merge_to=(16, 7))

    section(c, 4, 9, "02 · Próximos vencimentos")
    hdrs = ["Conta", "", "Vencimento", "Valor", "Dias", "Status", ""]
    put(c, 6, 9, "CONTA", fnt(7, TX, bold=True), align=LEFT0, merge_to=(6, 10))
    put(c, 6, 11, "VENCIMENTO", fnt(7, TX, bold=True), align=CENTER)
    put(c, 6, 12, "VALOR", fnt(7, TX, bold=True), align=RIGHT)
    put(c, 6, 13, "DIAS", fnt(7, TX, bold=True), align=CENTER)
    put(c, 6, 14, "STATUS", fnt(7, TX, bold=True), align=LEFT0, merge_to=(6, 15))
    for j in range(1, 9):
        r = 6 + j
        key = f"SMALL(tblContas[Ordem],{j})"
        m = f"MATCH({key},tblContas[Ordem],0)"
        b = Border(bottom=thin_nv)
        put(c, r, 9, f'=IFERROR(INDEX(tblContas[Conta],{m}),"")', fnt(9, G1), align=LEFT0, merge_to=(r, 10), border=b)
        put(c, r, 11, f'=IFERROR(INDEX(tblContas[Próximo vencimento],{m}),"")', fnt(9, G1), fmt=DATA, align=CENTER, border=b)
        put(c, r, 12, f'=IFERROR(INDEX(tblContas[Valor],{m}),"")', fnt(9, G1), fmt=BRL, align=RIGHT, border=b)
        put(c, r, 13, f'=IFERROR(INDEX(tblContas[Dias para vencer],{m}),"")', fnt(9, TX), fmt="0", align=CENTER, border=b)
        put(c, r, 14, f'=IFERROR(INDEX(tblContas[Status],{m}),"")', fnt(9, G1), align=LEFT0, merge_to=(r, 15), border=b)
    nx = "N7:N14"
    c.conditional_formatting.add(nx, FormulaRule(formula=['$N7="Atrasado"'], fill=fill(G1), font=Font(color=P1, bold=True)))
    c.conditional_formatting.add(nx, FormulaRule(formula=['$N7="Vence em breve"'], fill=fill(T3), font=Font(color=G1, bold=True)))
    c.conditional_formatting.add(nx, FormulaRule(formula=['$N7="Pendente"'], font=Font(color=T1, bold=True)))
    section(c, 19, 2, "03 · Cadastro de contas")
    put(c, 19, 5, "Dia do vencimento: mensal/anual = dia do mês · semanal = 1 (domingo) a 7 (sábado).",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(19, 12))
    protect(c)

    # =========================================================== RECEITAS E METAS
    r_ = ws_r
    NP = 500
    TH = 46
    bg(r_, TH + NP, 27)
    band(r_, "Receitas, metas e reserva", "04 · Odontologia · Trabalhos acadêmicos · Meta de economia", 25)
    pcols = [
        {"h": "Data do atendimento", "w": 13, "fmt": DATA},
        {"h": "Clínica", "w": 14},
        {"h": "Procedimento ou paciente", "w": 24},
        {"h": "Valor total produzido", "w": 14, "fmt": BRL, "al": RIGHT},
        {"h": "Percentual informado", "w": 12, "fmt": '0.0%', "al": CENTER},
        {"h": "Percentual aplicado", "kind": "calc", "w": 11, "fmt": '0.0%', "al": CENTER,
         "f": 'IF([@Valor total produzido]="","",IF([@Percentual informado]<>"",[@Percentual informado],'
              'IFERROR(INDEX(tblClinicas[Comissão padrão],MATCH([@Clínica],tblClinicas[Clínica],0)),cfgComissao)))'},
        {"h": "Valor da comissão", "kind": "calc", "w": 14, "fmt": BRL, "al": RIGHT,
         "f": 'IF([@Valor total produzido]="","",ROUND([@Valor total produzido]*[@Percentual aplicado],2))'},
        {"h": "Valor recebido", "w": 14, "fmt": BRL, "al": RIGHT},
        {"h": "Data do recebimento", "w": 13, "fmt": DATA},
        {"h": "Status do pagamento", "kind": "calc", "w": 13,
         "f": 'IF([@Valor total produzido]="","",IF(N([@Valor recebido])>=[@Valor da comissão]-0.005,"Recebido",'
              'IF(N([@Valor recebido])>0,"Parcial","Pendente")))'},
        {"h": "A receber", "kind": "calc", "w": 13, "fmt": BRL, "al": RIGHT,
         "f": 'IF([@Valor total produzido]="","",MAX([@Valor da comissão]-N([@Valor recebido]),0))'},
        {"h": "Observações", "w": 22},
    ]
    fcols = [
        {"h": "Cliente", "w": 20},
        {"h": "Serviço realizado", "w": 21},
        {"h": "Data da contratação", "w": 13, "fmt": DATA},
        {"h": "Prazo de entrega", "w": 13, "fmt": DATA},
        {"h": "Valor cobrado", "w": 13, "fmt": BRL, "al": RIGHT},
        {"h": "Valor recebido", "w": 13, "fmt": BRL, "al": RIGHT},
        {"h": "Forma de pagamento", "w": 17},
        {"h": "Status do serviço", "w": 14},
        {"h": "Status financeiro", "kind": "calc", "w": 13,
         "f": 'IF([@Valor cobrado]="","",IF([@Status do serviço]="Cancelado","Cancelado",IF(N([@Valor recebido])>=[@Valor cobrado]-0.005,"Recebido",'
              'IF(N([@Valor recebido])>0,"Parcial","Pendente"))))'},
        {"h": "A receber", "kind": "calc", "w": 13, "fmt": BRL, "al": RIGHT,
         "f": 'IF([@Valor cobrado]="","",IF([@Status do serviço]="Cancelado",0,MAX([@Valor cobrado]-N([@Valor recebido]),0)))'},
        {"h": "Observações", "w": 24},
    ]
    prod_data, freela_data = [], []
    if teste:
        prod_data = [[dt.date(2026, 12, 1), "Clínica 1", "Teste A", 1000, None, None, None],
                     [dt.date(2026, 12, 1), "Clínica 1", "Teste B", 1000, 0.30, 300, dt.date(2026, 12, 2)],
                     [dt.date(2026, 12, 1), "Clínica 2", "Teste C", 2000, None, None, None],
                     [dt.date(2026, 12, 1), "Clínica 3", "Teste D", 100, None, None, None]]
        freela_data = [["Ana Teste", "TCC", dt.date(2026, 11, 20), dt.date(2026, 11, 30), 1000, 800, "PIX", "Em andamento"],
                       ["Bruno Teste", "Revisão", dt.date(2026, 12, 1), dt.date(2026, 12, 20), 200, None, "PIX", "Cancelado"]]
    ppos = add_table(r_, "tblProducao", TH, 2, pcols, NP, prod_data)
    fpos = add_table(r_, "tblFreela", TH, 15, fcols, NP, freela_data)
    widths(r_, {"A": 2, "N": 3, "Z": 2, "F": 15, "G": 15})
    rr1, rr2 = TH + 1, TH + NP

    def pr(pos, h):
        x = L(pos[h]); return f"{x}{rr1}:{x}{rr2}"

    dv(r_, "lstClinicas", pr(ppos, "Clínica"), title="Clínica", msg="Escolha a clínica (cadastre novas em Configurações).")
    dv(r_, "DATE(2000,1,1)", pr(ppos, "Data do atendimento"), title="Data", msg="Data no formato DD/MM/AAAA.", kind="date").operator = "greaterThan"
    dv(r_, "DATE(2000,1,1)", pr(ppos, "Data do recebimento"), title="Data", msg="Data no formato DD/MM/AAAA.", kind="date").operator = "greaterThan"
    for h in ("Valor total produzido", "Valor recebido"):
        d = dv(r_, "0", pr(ppos, h), title="Valor", msg="Valor positivo.", kind="decimal"); d.operator = "greaterThanOrEqual"
    d = dv(r_, "0", pr(ppos, "Percentual informado"), title="Percentual", msg="Entre 0% e 100% (deixe vazio para usar o padrão da clínica).", kind="decimal")
    d.operator = "between"; d.formula2 = "1"
    dv(r_, "lstClientes", pr(fpos, "Cliente"), strict=False)
    dv(r_, "lstServicos", pr(fpos, "Serviço realizado"), title="Serviço", msg="Escolha um serviço (cadastre novos em Configurações).")
    for h in ("Data da contratação", "Prazo de entrega"):
        dv(r_, "DATE(2000,1,1)", pr(fpos, h), title="Data", msg="Data no formato DD/MM/AAAA.", kind="date").operator = "greaterThan"
    for h in ("Valor cobrado", "Valor recebido"):
        d = dv(r_, "0", pr(fpos, h), title="Valor", msg="Valor positivo.", kind="decimal"); d.operator = "greaterThanOrEqual"
    dv(r_, "lstFormas", pr(fpos, "Forma de pagamento"), title="Forma de pagamento", msg="Escolha da lista.")
    dv(r_, "lstStatusServ", pr(fpos, "Status do serviço"), title="Status do serviço", msg="A iniciar, Em andamento, Entregue ou Cancelado.")
    for pos, h in ((ppos, "Status do pagamento"), (fpos, "Status financeiro")):
        x = L(pos[h]); rng = f"{x}{rr1}:{x}{rr2}"
        r_.conditional_formatting.add(rng, FormulaRule(formula=[f'${x}{rr1}="Pendente"'], font=Font(color=T1, bold=True)))
        r_.conditional_formatting.add(rng, FormulaRule(formula=[f'${x}{rr1}="Parcial"'], fill=fill(T3), font=Font(color=G1)))
    xp, xs = L(fpos["Prazo de entrega"]), L(fpos["Status do serviço"])
    r_.conditional_formatting.add(f"{xp}{rr1}:{xp}{rr2}", FormulaRule(
        formula=[f'AND(${xp}{rr1}<>"",${xp}{rr1}<cfgHoje,${xs}{rr1}<>"Entregue",${xs}{rr1}<>"Cancelado")'],
        fill=fill(G1), font=Font(color=P1, bold=True)))

    # ---- bloco 01: meta de economia (B..L)
    b = Border(bottom=thin_nv)

    def row_kv(ws, r, c1, c_lab_end, c_val, c_val_end, lab, val, fmt=BRL, strong=False, inp=False, note=None):
        ws.row_dimensions[r].height = 21
        put(ws, r, c1, lab, fnt(9, G1, bold=strong), align=LEFT0, merge_to=(r, c_lab_end), border=b)
        put(ws, r, c_val, val, fnt(11 if strong else 10, G1, bold=strong), fmt=fmt, align=RIGHT,
            merge_to=(r, c_val_end) if c_val_end > c_val else None, border=b,
            fill_c=WH if inp else None, unlock=inp)
        if note:
            put(ws, r, c_val_end + 1, note, fnt(8, TX, italic=True), align=LEFT0)

    section(r_, 4, 2, "01 · Meta de economia do mês")
    put(r_, 4, 6, "=selMes", fnt(9, T1, bold=True), fmt=MES_LONGO, align=LEFT0, merge_to=(4, 8))
    put(r_, 4, 9, "Período: altere no Dashboard", fnt(8, TX, italic=True), align=LEFT0, merge_to=(4, 11))
    row_kv(r_, 6, 2, 4, 5, 5, "Meta de economia (selecione)", 0.10, fmt='0%', inp=True, note="10% padrão · 15% alternativa")
    dn(wb, "metaEcon", "'Receitas e Metas'!$E$6")
    dv(r_, "lstMetasEcon", "E6", title="Meta", msg="Escolha 10% ou 15% (ou cadastre outra em Configurações).")
    row_kv(r_, 7, 2, 4, 5, 5, "Receita efetivamente recebida no mês", "=kRec")
    row_kv(r_, 8, 2, 4, 5, 5, "Quanto deveria guardar", "=kMetaDev", strong=True)
    row_kv(r_, 9, 2, 4, 5, 5, "Quanto efetivamente guardei (líquido)", "=kGuard")
    row_kv(r_, 10, 2, 4, 5, 5, "Quanto falta para a meta do mês", "=kMetaFalta", strong=True)
    row_kv(r_, 11, 2, 4, 5, 5, "Percentual da meta atingido", "=kMetaPct", fmt=PCT)
    put(r_, 11, 6, "=MIN(MAX(kMetaPct,0),1)", fnt(1, P2), fmt=PCT, merge_to=(11, 11), fill_c=P2)
    r_.conditional_formatting.add("F11:K11", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1,
                                                         color=T1, showValue=False))
    row_kv(r_, 12, 2, 4, 5, 5, "Saldo acumulado da reserva", "=kReserva", strong=True)
    put(r_, 13, 2, "A meta considera somente receitas com status Recebido. Guardar = transferências para a reserva − resgates.",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(13, 12))

    section(r_, 15, 2, "02 · Meta de receita do mês (opcional)")
    row_kv(r_, 17, 2, 4, 5, 5, "Meta de receita mensal", None, inp=True, note="Deixe vazio se não quiser usar")
    dn(wb, "metaReceita", "'Receitas e Metas'!$E$17")
    row_kv(r_, 18, 2, 4, 5, 5, "Falta receber para a meta", "=MAX(N(metaReceita)-kRec,0)")
    row_kv(r_, 19, 2, 4, 5, 5, "Produção odontológica equivalente", '=IFERROR(MAX(N(metaReceita)-kRec,0)/INDEX(tblClinicas[Comissão padrão],1),0)',
           strong=True, note="Quanto produzir na clínica para cobrir a diferença")

    # ---- bloco 02: meta financeira (O..X)
    section(r_, 4, 15, "03 · Meta financeira da reserva")
    row_kv(r_, 6, 15, 17, 18, 19, "Valor da meta (edite)", 10000, inp=True, note="Ex.: R$ 5.000 · R$ 10.000 · R$ 20.000")
    dn(wb, "metaValor", "'Receitas e Metas'!$R$6")
    row_kv(r_, 7, 15, 17, 18, 19, "Reserva acumulada", "=kReserva", strong=True)
    row_kv(r_, 8, 15, 17, 18, 19, "Progresso", "=IF(N(metaValor)=0,0,kReserva/metaValor)", fmt=PCT)
    put(r_, 8, 20, "=MIN(MAX(IF(N(metaValor)=0,0,kReserva/metaValor),0),1)", fnt(1, P2), fmt=PCT, merge_to=(8, 24), fill_c=P2)
    r_.conditional_formatting.add("T8:X8", DataBarRule(start_type="num", start_value=0, end_type="num", end_value=1,
                                                       color=T1, showValue=False))
    row_kv(r_, 9, 15, 17, 18, 19, "Falta para atingir a meta", "=MAX(N(metaValor)-kReserva,0)", strong=True)
    row_kv(r_, 10, 15, 17, 18, 19, "Prazo desejado (meses)", 12, fmt="0", inp=True)
    dn(wb, "metaPrazo", "'Receitas e Metas'!$R$10")
    row_kv(r_, 11, 15, 17, 18, 19, "Guardar por mês para cumprir o prazo", "=IF(N(metaPrazo)<=0,0,MAX(N(metaValor)-kReserva,0)/metaPrazo)")
    row_kv(r_, 12, 15, 17, 18, 19, "Receita mensal necessária (na meta de economia)", "=IF(metaEcon=0,0,R11/metaEcon)")
    row_kv(r_, 13, 15, 17, 18, 19, "Produção odontológica mensal equivalente", "=IFERROR(R12/INDEX(tblClinicas[Comissão padrão],1),0)",
           strong=True, note="Com a comissão da 1ª clínica")
    row_kv(r_, 14, 15, 17, 18, 19, "Média guardada (últimos 3 meses)", "=kMedia3")
    row_kv(r_, 15, 15, 17, 18, 19, "Meses para a meta no ritmo atual", '=IF(MAX(N(metaValor)-kReserva,0)=0,0,IF(kMedia3<=0,"—",ROUNDUP(MAX(N(metaValor)-kReserva,0)/kMedia3,0)))', fmt="0")

    # ---- bloco 04: odontologia por clínica
    section(r_, 21, 2, "04 · Odontologia por clínica")
    put(r_, 21, 6, "Mês: produção e comissão pela data do atendimento; recebido = Lançamentos (caixa).",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(21, 12))
    oh = ["CLÍNICA", None, "PRODUÇÃO NO MÊS", "COMISSÃO NO MÊS", "RECEBIDO NO MÊS", "COMISSÃO ACUMULADA",
          "RECEBIDO ACUMULADO", "A RECEBER", "CONFERÊNCIA", None, None]
    for j, h in enumerate(oh):
        if h:
            put(r_, 22, 2 + j, h, fnt(7, P1, bold=True), align=HEAD, fill_c=G1)
        else:
            r_.cell(22, 2 + j).fill = fill(G1)
    r_.merge_cells("B22:C22"); r_.merge_cells("J22:L22")
    r_.row_dimensions[22].height = 26
    for k in range(1, 7):
        r = 22 + k
        nm = f"B{r}"
        sl = 'tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim",tblLanc[Origem],' + nm
        vals = [
            f'=IFERROR(IF(INDEX(tblClinicas[Clínica],{k})="","",INDEX(tblClinicas[Clínica],{k})&""),"")',
            f'=IF({nm}="","",SUMIFS(tblProducao[Valor total produzido],tblProducao[Clínica],{nm},tblProducao[Data do atendimento],">="&selMes,tblProducao[Data do atendimento],"<="&selFim))',
            f'=IF({nm}="","",SUMIFS(tblProducao[Valor da comissão],tblProducao[Clínica],{nm},tblProducao[Data do atendimento],">="&selMes,tblProducao[Data do atendimento],"<="&selFim))',
            f'=IF({nm}="","",SUMIFS(tblLanc[Valor],{sl},tblLanc[Mês],selMes))',
            f'=IF({nm}="","",SUMIFS(tblProducao[Valor da comissão],tblProducao[Clínica],{nm}))',
            f'=IF({nm}="","",SUMIFS(tblLanc[Valor],{sl}))',
            f'=IF({nm}="","",G{r}-H{r})',
            f'=IF({nm}="","",IF(AND(SUMIFS(tblProducao[Valor recebido],tblProducao[Clínica],{nm})=0,H{r}=0),"—",'
            f'IF(ABS(SUMIFS(tblProducao[Valor recebido],tblProducao[Clínica],{nm})-H{r})<0.01,"OK · produção = caixa",'
            f'"Caixa − produção: R$ "&FIXED(H{r}-SUMIFS(tblProducao[Valor recebido],tblProducao[Clínica],{nm}),2))))',
        ]
        put(r_, r, 2, vals[0], fnt(9, G1, bold=True), align=LEFT0, merge_to=(r, 3), border=b)
        for j, v in enumerate(vals[1:7]):
            put(r_, r, 4 + j, v, fnt(9, G1), fmt=BRL, align=RIGHT, border=b)
        put(r_, r, 10, vals[7], fnt(8, TX), align=LEFT, merge_to=(r, 12), border=b)
    r = 29
    put(r_, r, 2, "TOTAL ODONTOLOGIA", fnt(8, T1, bold=True), align=LEFT0, merge_to=(r, 3), border=Border(top=thin_g3))
    for j in range(6):
        x = L(4 + j)
        put(r_, r, 4 + j, f"=SUM({x}23:{x}28)", fnt(10, G1, bold=True), fmt=BRL, align=RIGHT, border=Border(top=thin_g3))
    put(r_, 30, 2, "A receber = comissão gerada − valor recebido em Lançamentos. “Conferência” compara o recebido anotado na produção com o caixa.",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(30, 12))

    # ---- bloco 05: freelancer por serviço
    section(r_, 21, 15, "05 · Trabalhos acadêmicos por serviço")
    fh = ["SERVIÇO", None, "CONTRATOS", "VALOR COBRADO", "RECEBIDO", "A RECEBER", "RECEBIDO NO MÊS (CAIXA)", None]
    for j, h in enumerate(fh):
        if h:
            put(r_, 22, 15 + j, h, fnt(7, P1, bold=True), align=HEAD, fill_c=G1)
        else:
            r_.cell(22, 15 + j).fill = fill(G1)
    r_.merge_cells("O22:P22"); r_.merge_cells("U22:V22")
    for k in range(1, 9):
        r = 22 + k
        nm = f"O{r}"
        put(r_, r, 15, f'=IFERROR(IF(INDEX(tblServicos[Serviços acadêmicos],{k})="","",INDEX(tblServicos[Serviços acadêmicos],{k})&""),"")',
            fnt(9, G1, bold=True), align=LEFT0, merge_to=(r, 16), border=b)
        put(r_, r, 17, f'=IF({nm}="","",COUNTIFS(tblFreela[Serviço realizado],{nm},tblFreela[Valor cobrado],">0"))', fnt(9, G1), fmt="0", align=CENTER, border=b)
        put(r_, r, 18, f'=IF({nm}="","",SUMIFS(tblFreela[Valor cobrado],tblFreela[Serviço realizado],{nm},tblFreela[Status do serviço],"<>Cancelado"))', fnt(9, G1), fmt=BRL, align=RIGHT, border=b)
        put(r_, r, 19, f'=IF({nm}="","",SUMIFS(tblFreela[Valor recebido],tblFreela[Serviço realizado],{nm}))', fnt(9, G1), fmt=BRL, align=RIGHT, border=b)
        put(r_, r, 20, f'=IF({nm}="","",SUMIFS(tblFreela[A receber],tblFreela[Serviço realizado],{nm}))', fnt(9, G1), fmt=BRL, align=RIGHT, border=b)
        put(r_, r, 21, None, fnt(9, TX), merge_to=(r, 22), border=b)
    put(r_, 23, 21, '="Total do mês: R$ "&FIXED(kAcad,2)', fnt(8, TX), align=LEFT, merge_to=(23, 22))
    r = 31
    put(r_, r, 15, "TOTAL ACADÊMICO", fnt(8, T1, bold=True), align=LEFT0, merge_to=(r, 16), border=Border(top=thin_g3))
    put(r_, r, 17, "=SUM(Q23:Q30)", fnt(10, G1, bold=True), fmt="0", align=CENTER, border=Border(top=thin_g3))
    for x in (18, 19, 20):
        put(r_, r, x, f"=SUM({L(x)}23:{L(x)}30)", fnt(10, G1, bold=True), fmt=BRL, align=RIGHT, border=Border(top=thin_g3))
    put(r_, r, 21, '=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim",tblLanc[Categoria],catAcad)',
        fnt(10, G1, bold=True), fmt=BRL, align=RIGHT, merge_to=(r, 22), border=Border(top=thin_g3))
    put(r_, 32, 15, '=IF(ABS(U31-S31)<0.01,"Conferência OK: recebido nos trabalhos = caixa (Lançamentos).",'
                    '"Atenção: caixa (Lançamentos) difere do recebido anotado nos trabalhos em R$ "&FIXED(U31-S31,2)&".")',
        fnt(8, T1, italic=True), align=LEFT0, merge_to=(32, 24))
    put(r_, 30, 21, "Acumulado no caixa →", fnt(7, TX), align=RIGHT, merge_to=(30, 22))

    # ---- bloco 06: odontologia x acadêmico
    section(r_, 34, 2, "06 · Odontologia × trabalhos acadêmicos")
    for j, h in enumerate(["", "", "", "ODONTOLOGIA", "ACADÊMICO", "OUTRAS", "TOTAL", "% ACADÊMICO"]):
        if h:
            put(r_, 35, 2 + j, h, fnt(7, P1, bold=True), align=HEAD, fill_c=G1)
        else:
            r_.cell(35, 2 + j).fill = fill(G1)
    yr = 'tblLanc[Data],">="&DATE(selAno,1,1),tblLanc[Data],"<="&DATE(selAno,12,31)'
    rec = 'tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim"'
    linhas = [("Mês selecionado", f"=kOdonto", f"=kAcad", f"=kRec-kOdonto-kAcad"),
              ('="Ano de "&selAno', f"=SUMIFS({rec},tblLanc[Categoria],catOdonto,{yr})", f"=SUMIFS({rec},tblLanc[Categoria],catAcad,{yr})",
               f"=SUMIFS({rec},{yr})-E37-F37"),
              ("Desde o início", f"=SUMIFS({rec},tblLanc[Categoria],catOdonto)", f"=SUMIFS({rec},tblLanc[Categoria],catAcad)",
               f"=SUMIFS({rec})-E38-F38")]
    for i, (lab, a, bb, o) in enumerate(linhas):
        r = 36 + i
        put(r_, r, 2, lab, fnt(9, G1, bold=True), align=LEFT0, merge_to=(r, 4), border=b)
        put(r_, r, 5, a, fnt(10, G1), fmt=BRL, align=RIGHT, border=b)
        put(r_, r, 6, bb, fnt(10, G1), fmt=BRL, align=RIGHT, border=b)
        put(r_, r, 7, o, fnt(10, G1), fmt=BRL, align=RIGHT, border=b)
        put(r_, r, 8, f"=E{r}+F{r}+G{r}", fnt(10, G1, bold=True), fmt=BRL, align=RIGHT, border=b)
        put(r_, r, 9, f"=IF(H{r}=0,0,F{r}/H{r})", fnt(10, T1), fmt=PCT, align=RIGHT, border=b)

    # ---- bloco 07: consulta por cliente
    section(r_, 34, 15, "07 · Consulta por cliente")
    row_kv(r_, 36, 15, 16, 17, 19, "Cliente (escolha ou digite)", None, fmt="@", inp=True)
    r_.cell(36, 17).alignment = LEFT
    dv(r_, "lstClientes", "Q36", strict=False)
    cli = "$Q$36"
    put(r_, 37, 15, "CONTRATOS", fnt(7, TX, bold=True), align=LEFT0)
    put(r_, 37, 17, "COBRADO", fnt(7, TX, bold=True), align=RIGHT)
    put(r_, 37, 18, "RECEBIDO", fnt(7, TX, bold=True), align=RIGHT)
    put(r_, 37, 19, "A RECEBER", fnt(7, TX, bold=True), align=RIGHT)
    put(r_, 37, 20, "NO CAIXA", fnt(7, TX, bold=True), align=RIGHT)
    put(r_, 38, 15, f'=IF({cli}="",0,COUNTIFS(tblFreela[Cliente],{cli}))', fnt(10, G1), fmt="0", align=LEFT0, merge_to=(38, 16), border=b)
    put(r_, 38, 17, f'=IF({cli}="",0,SUMIFS(tblFreela[Valor cobrado],tblFreela[Cliente],{cli},tblFreela[Status do serviço],"<>Cancelado"))', fnt(10, G1), fmt=BRL, align=RIGHT, border=b)
    put(r_, 38, 18, f'=IF({cli}="",0,SUMIFS(tblFreela[Valor recebido],tblFreela[Cliente],{cli}))', fnt(10, G1), fmt=BRL, align=RIGHT, border=b)
    put(r_, 38, 19, f'=IF({cli}="",0,SUMIFS(tblFreela[A receber],tblFreela[Cliente],{cli}))', fnt(10, G1), fmt=BRL, align=RIGHT, border=b)
    put(r_, 38, 20, f'=IF({cli}="",0,SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",tblLanc[Efetivado],"Sim",tblLanc[Clínica ou cliente],{cli}))', fnt(10, G1), fmt=BRL, align=RIGHT, border=b)
    put(r_, 39, 15, "“No caixa” soma os lançamentos recebidos com esse nome em “Clínica ou cliente”.",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(39, 24))

    section(r_, 43, 2, "08 · Produção odontológica · registro por atendimento")
    put(r_, 44, 2, "Controle de produção: não altera o saldo. O dinheiro entra no caixa quando lançado em Lançamentos.",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(44, 12))
    section(r_, 43, 15, "09 · Trabalhos acadêmicos · registro por contrato")
    put(r_, 44, 15, "Controle de contratos: não altera o saldo. Ao receber, lance em Lançamentos (Freelancer acadêmico).",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(44, 25))
    protect(r_)

    # =========================================================== DASHBOARD
    d_ = ws_d
    bg(d_, 140, 19)
    widths(d_, {"A": 2, "R": 2, "S": 2})
    for x in range(2, 18):
        d_.column_dimensions[L(x)].width = 11.5
    d_.row_dimensions[1].height = 10
    paint(d_, 2, 4, 2, 17, G1)
    d_.row_dimensions[2].height = 22
    d_.row_dimensions[3].height = 26
    d_.row_dimensions[4].height = 22
    logo = XLImage(str(ASSETS / "logo-clara.png"))
    logo.width, logo.height = 288, 64
    d_.add_image(logo, "B2")
    put(d_, 2, 10, "SISTEMA DE GESTÃO FINANCEIRA", fnt(8, T3, bold=True), align=Alignment(horizontal="right", vertical="bottom"), merge_to=(2, 17))
    put(d_, 3, 10, "DANIEL DOS PASSOS GOMES ODONTOLOGIA LTDA", fnt(14, P1), align=Alignment(horizontal="right", vertical="center"), merge_to=(3, 17))
    put(d_, 4, 10, "CNPJ 70.288.232/0001-72  ·  RESPONSÁVEL: DANIEL DOS PASSOS GOMES", fnt(7, TXD, bold=True),
        align=Alignment(horizontal="right", vertical="top"), merge_to=(4, 17))

    d_.row_dimensions[5].height = 12
    d_.row_dimensions[6].height = 24
    label(d_, 6, 2, "01 · Período", T1, 8)
    d_.cell(6, 2).border = Border(bottom=teal_line)
    put(d_, 6, 3, "MÊS", fnt(7, TX, bold=True), align=RIGHT)
    put(d_, 6, 4, "Atual", fnt(10, G1, bold=True), align=LEFT, fill_c=WH, merge_to=(6, 5), unlock=True,
        border=Border(bottom=Side(style="thin", color=T1)))
    put(d_, 6, 6, "ANO", fnt(7, TX, bold=True), align=RIGHT)
    put(d_, 6, 7, "Atual", fnt(10, G1, bold=True), align=LEFT, fill_c=WH, unlock=True,
        border=Border(bottom=Side(style="thin", color=T1)))
    dv(d_, "lstMeses", "D6", title="Mês", msg="Escolha um mês ou “Atual”.")
    dv(d_, "lstAnos", "G6", title="Ano", msg="Escolha um ano ou “Atual”.")
    put(d_, 6, 8, "=selMes", fnt(10, T1, bold=True), fmt=MES_LONGO, align=LEFT, merge_to=(6, 9))
    navs = [("LANÇAMENTOS →", "Lançamentos"), ("CONTAS FIXAS →", "Contas Fixas"),
            ("RECEITAS E METAS →", "Receitas e Metas"), ("CONFIGURAÇÕES →", "Configurações")]
    for i, (t, sh) in enumerate(navs):
        cc = 10 + i * 2
        cell = put(d_, 6, cc, t, fnt(7, G1, bold=True), align=CENTER, merge_to=(6, cc + 1),
                   border=Border(left=thin_nv, right=thin_nv, top=thin_nv, bottom=thin_nv))
        cell.hyperlink = f"#'{sh}'!A1"
    d_.row_dimensions[7].height = 12

    def card(r, c0, lab, val, cap, fmt=BRL, dark=False):
        bgc = G1 if dark else P2
        paint(d_, r, r + 2, c0, c0 + 3, bgc)
        d_.row_dimensions[r].height = 20
        d_.row_dimensions[r + 1].height = 36
        d_.row_dimensions[r + 2].height = 18
        put(d_, r, c0, lab, fnt(7, T3 if dark else TX, bold=True), align=Alignment(horizontal="left", vertical="bottom", indent=1),
            merge_to=(r, c0 + 3), fill_c=bgc)
        put(d_, r + 1, c0, val, fnt(20, P1 if dark else G1), fmt=fmt,
            align=Alignment(horizontal="left", vertical="center", indent=1), merge_to=(r + 1, c0 + 3), fill_c=bgc)
        put(d_, r + 2, c0, cap, fnt(7, TXD if dark else TX), align=Alignment(horizontal="left", vertical="top", indent=1),
            merge_to=(r + 2, c0 + 3), fill_c=bgc)
        # traço verde-água curto (primeira coluna do cartão)
        d_.cell(r + 2, c0).border = Border(bottom=Side(style="medium", color=T3 if dark else T2))

    cards = [
        [("Saldo disponível", "=kSaldo", '="Conta + reserva: R$ "&FIXED(kPatrim,2)', BRL, True),
         ("Receitas do mês", "=kRec", '="Pendente a receber: R$ "&FIXED(kRecPend,2)', BRL, False),
         ("Despesas do mês", "=kDesp", '="Ainda a pagar no mês: R$ "&FIXED(kDespPend,2)', BRL, False),
         ("Resultado do mês", "=kResult", '=IF(kResult>0,"Superávit",IF(kResult<0,"Déficit","Sem movimento"))&" · receitas − despesas pagas"', BRL, False)],
        [('="Recebido · "&UPPER(nomeClin1)', "=kClin1", '="Comissão gerada no mês: R$ "&FIXED(kComClin1,2)', BRL, False),
         ('="Recebido · "&UPPER(nomeClin2)', "=kClin2", '="Comissão gerada no mês: R$ "&FIXED(kComClin2,2)', BRL, False),
         ("Freelancer acadêmico", "=kAcad", '="A receber de clientes: R$ "&FIXED(kFreelaAReceber,2)', BRL, False),
         ("Reserva acumulada", "=kReserva", '="Guardado no mês (líquido): R$ "&FIXED(kGuard,2)', BRL, False)],
        [("Contas fixas mensais", "=kFixMes", '="Por ano: R$ "&FIXED(kFixAno,2)', BRL, False),
         ("Contas pendentes", "=kPend", '=kPendQtd&" em aberto · "&kAtrasQtd&" atrasada(s)"', BRL, False),
         ("% da renda à reserva", "=kPctRes", '="Meta selecionada: "&ROUND(metaEcon*100,0)&"% da receita recebida"', PCT, False),
         ("Falta guardar no mês", "=kMetaFalta", '="Meta R$ "&FIXED(kMetaDev,2)&" · atingido "&ROUND(kMetaPct*100,0)&"%"', BRL, False)],
    ]
    for i, row in enumerate(cards):
        r = 8 + i * 4
        for j, (lab, val, cap, fmt, dark) in enumerate(row):
            lab_v = lab if lab.startswith("=") else lab.upper()
            card(r, 2 + j * 4, lab_v, val, cap, fmt, dark)
        d_.row_dimensions[r + 3].height = 10

    # ---- gráficos
    CH0 = 20
    section(d_, CH0, 2, "02 · Evolução e distribuição")
    put(d_, CH0, 6, "Últimos 12 meses até o período selecionado.", fnt(8, TX, italic=True), align=LEFT0, merge_to=(CH0, 12))
    HIST = 96   # cabeçalho da tabela de histórico
    H1, H2 = HIST + 1, HIST + 12
    DET = 117   # detalhamento do mês

    def chart_box(ws, r, c0, title):
        label(ws, r, c0, title, G1, 8)
        ws.cell(r, c0).border = Border(bottom=teal_line)

    def place(ch, anchor, w=17.8, h=7.6):
        ch.width, ch.height = w, h
        d_.add_chart(ch, anchor)

    cats = Reference(d_, min_col=2, min_row=H1, max_row=H2)

    rows_c = [CH0 + 2, CH0 + 20, CH0 + 38, CH0 + 56]
    # 1 receitas x despesas
    chart_box(d_, rows_c[0], 2, "Receitas × despesas por mês")
    ch = BarChart(); ch.type = "col"; ch.grouping = "clustered"; ch.gapWidth = 70; ch.overlap = -10
    ch.add_data(Reference(d_, min_col=3, max_col=4, min_row=HIST, max_row=H2), titles_from_data=True)
    ch.set_categories(cats)
    style_chart(ch)
    color_series(ch.series[0], T1); color_series(ch.series[1], TXD)
    place(ch, f"B{rows_c[0] + 1}")
    # 2 saldo
    chart_box(d_, rows_c[0], 10, "Evolução do saldo disponível")
    ch = LineChart()
    ch.add_data(Reference(d_, min_col=7, min_row=HIST, max_row=H2), titles_from_data=True)
    ch.set_categories(cats)
    style_chart(ch, legend=False)
    color_series(ch.series[0], G1, line=True)
    place(ch, f"J{rows_c[0] + 1}")
    # 3 receitas por fonte (doughnut)
    chart_box(d_, rows_c[1], 2, "Receitas do mês por fonte")
    ch = DoughnutChart(); ch.holeSize = 62
    ch.add_data(Reference(d_, min_col=5, min_row=DET + 1, max_row=DET + 8), titles_from_data=True)
    ch.set_categories(Reference(d_, min_col=2, min_row=DET + 2, max_row=DET + 8))
    style_chart(ch, axes=False)
    ch.legend.position = "r"
    pal = [T1, G1, T3, T2, TX, TXD, NV]
    for i, col in enumerate(pal):
        pt = DataPoint(idx=i); pt.graphicalProperties.solidFill = col; pt.graphicalProperties.line.solidFill = P1
        ch.series[0].dPt.append(pt)
    place(ch, f"B{rows_c[1] + 1}")
    # 4 despesas por categoria (barras horizontais)
    chart_box(d_, rows_c[1], 10, "Despesas do mês por categoria")
    ch = BarChart(); ch.type = "bar"; ch.grouping = "clustered"; ch.gapWidth = 50
    ch.add_data(Reference(d_, min_col=17, min_row=DET + 1, max_row=DET + 12), titles_from_data=True)
    ch.set_categories(Reference(d_, min_col=10, min_row=DET + 2, max_row=DET + 12))
    style_chart(ch, legend=False)
    ch.x_axis.scaling.orientation = "maxMin"
    color_series(ch.series[0], T2)
    place(ch, f"J{rows_c[1] + 1}")
    # 5 clínicas
    chart_box(d_, rows_c[2], 2, "Comparativo entre clínicas (recebido)")
    ch = BarChart(); ch.type = "col"; ch.grouping = "clustered"; ch.gapWidth = 70; ch.overlap = -10
    ch.add_data(Reference(d_, min_col=9, max_col=10, min_row=HIST, max_row=H2), titles_from_data=True)
    ch.set_categories(cats)
    style_chart(ch)
    color_series(ch.series[0], T1); color_series(ch.series[1], T3)
    place(ch, f"B{rows_c[2] + 1}")
    # 6 odonto x acadêmico
    chart_box(d_, rows_c[2], 10, "Odontologia × trabalhos acadêmicos")
    ch = BarChart(); ch.type = "col"; ch.grouping = "clustered"; ch.gapWidth = 70; ch.overlap = -10
    ch.add_data(Reference(d_, min_col=11, max_col=12, min_row=HIST, max_row=H2), titles_from_data=True)
    ch.set_categories(cats)
    style_chart(ch)
    color_series(ch.series[0], G1); color_series(ch.series[1], T3)
    place(ch, f"J{rows_c[2] + 1}")
    # 7 reserva
    chart_box(d_, rows_c[3], 2, "Evolução da reserva financeira")
    ch = LineChart()
    ch.add_data(Reference(d_, min_col=8, min_row=HIST, max_row=H2), titles_from_data=True)
    ch.set_categories(cats)
    style_chart(ch, legend=False)
    color_series(ch.series[0], T1, line=True)
    place(ch, f"B{rows_c[3] + 1}")

    # próximos vencimentos (ao lado do gráfico da reserva)
    rv = rows_c[3]
    chart_box(d_, rv, 10, "Contas a pagar · próximos vencimentos")
    put(d_, rv + 2, 10, "CONTA", fnt(7, TX, bold=True), align=LEFT0, merge_to=(rv + 2, 12))
    put(d_, rv + 2, 13, "VENCIMENTO", fnt(7, TX, bold=True), align=CENTER, merge_to=(rv + 2, 14))
    put(d_, rv + 2, 15, "VALOR", fnt(7, TX, bold=True), align=RIGHT)
    put(d_, rv + 2, 16, "STATUS", fnt(7, TX, bold=True), align=LEFT, merge_to=(rv + 2, 17))
    for j in range(8):
        r = rv + 3 + j
        src = 7 + j
        d_.row_dimensions[r].height = 19
        put(d_, r, 10, f"='Contas Fixas'!I{src}", fnt(9, G1), align=LEFT0, merge_to=(r, 12), border=b)
        put(d_, r, 13, f"='Contas Fixas'!K{src}", fnt(9, G1), fmt=DATA, align=CENTER, merge_to=(r, 14), border=b)
        put(d_, r, 15, f"='Contas Fixas'!L{src}", fnt(9, G1), fmt=BRL, align=RIGHT, border=b)
        put(d_, r, 16, f"='Contas Fixas'!N{src}", fnt(9, G1), align=LEFT, merge_to=(r, 17), border=b)
    pr_ = f"P{rv + 3}:Q{rv + 10}"
    d_.conditional_formatting.add(pr_, FormulaRule(formula=[f'$P{rv + 3}="Atrasado"'], fill=fill(G1), font=Font(color=P1, bold=True)))
    d_.conditional_formatting.add(pr_, FormulaRule(formula=[f'$P{rv + 3}="Vence em breve"'], fill=fill(T3), font=Font(color=G1, bold=True)))
    d_.conditional_formatting.add(pr_, FormulaRule(formula=[f'$P{rv + 3}="Pendente"'], font=Font(color=T1, bold=True)))
    put(d_, rv + 12, 10, '="Total em aberto (contas fixas + despesas pendentes): R$ "&FIXED(kPend,2)', fnt(8, T1, bold=True),
        align=LEFT0, merge_to=(rv + 12, 17))

    # ---- histórico 12 meses
    section(d_, HIST - 2, 2, "03 · Histórico · últimos 12 meses")
    hh = ["Mês", "Receitas", "Despesas", "Resultado", "Guardado", "Saldo", "Reserva",
          None, None, None, None]
    hh[7] = '=IF(nomeClin1="","Clínica 1",nomeClin1)'
    hh[8] = '=IF(nomeClin2="","Clínica 2",nomeClin2)'
    hh[9] = '=IF(catOdonto="","Odontologia",catOdonto)'
    hh[10] = '="Acadêmico"'
    for j, h in enumerate(hh):
        put(d_, HIST, 2 + j, h, fnt(7, P1, bold=True), align=Alignment(horizontal="right" if j else "left", vertical="center", indent=1), fill_c=G1)
    d_.row_dimensions[HIST].height = 22
    efet = 'tblLanc[Efetivado],"Sim",tblLanc[Mês],$B{r}'
    for k in range(12):
        r = H1 + k
        e = efet.format(r=r)
        fml = [
            f"=EDATE(selMes,{k - 11})",
            f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",{e})',
            f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Despesa",{e})',
            f"=C{r}-D{r}",
            f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Transferência para reserva",{e})-SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Resgate da reserva",{e})',
            f'=IF(EOMONTH($B{r},0)<cfgInicio,0,cfgSaldoIni+SUMIFS(tblLanc[Movimento no saldo],tblLanc[Data],"<="&EOMONTH($B{r},0)))',
            f'=IF(EOMONTH($B{r},0)<cfgInicio,0,cfgReservaIni+SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Transferência para reserva",tblLanc[Efetivado],"Sim",tblLanc[Data],"<="&EOMONTH($B{r},0))'
            f'-SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Resgate da reserva",tblLanc[Efetivado],"Sim",tblLanc[Data],"<="&EOMONTH($B{r},0)))',
            f'=IF(nomeClin1="",0,SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",{e},tblLanc[Origem],nomeClin1))',
            f'=IF(nomeClin2="",0,SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",{e},tblLanc[Origem],nomeClin2))',
            f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",{e},tblLanc[Categoria],catOdonto)',
            f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",{e},tblLanc[Categoria],catAcad)',
        ]
        for j, f in enumerate(fml):
            put(d_, r, 2 + j, f, fnt(9, G1, bold=(j == 0)), fmt=MES if j == 0 else BRL,
                align=LEFT if j == 0 else RIGHT, border=b)
        d_.row_dimensions[r].height = 18
    d_.conditional_formatting.add(f"B{H1}:L{H2}", FormulaRule(formula=[f"$B{H1}=selMes"], fill=fill(P2), font=Font(bold=True)))
    rt = H2 + 1
    put(d_, rt, 2, "12 MESES", fnt(7, T1, bold=True), align=LEFT, border=Border(top=thin_g3))
    for j in range(1, 11):
        x = L(2 + j)
        f = f"={x}{H2}" if j in (5, 6) else f"=SUM({x}{H1}:{x}{H2})"
        put(d_, rt, 2 + j, f, fnt(9, G1, bold=True), fmt=BRL, align=RIGHT, border=Border(top=thin_g3))
    put(d_, rt + 1, 2, "Saldo e reserva: posição no fim de cada mês. Meses anteriores a 01/12/2026 aparecem zerados.",
        fnt(8, TX, italic=True), align=LEFT0, merge_to=(rt + 1, 12))

    # comparativo anual (M..Q ao lado do histórico)
    put(d_, HIST, 13, "COMPARATIVO ANUAL", fnt(7, P1, bold=True), align=LEFT, fill_c=G1, merge_to=(HIST, 14))
    put(d_, HIST, 15, "=selAno", fnt(7, P1, bold=True), fmt="0", align=RIGHT, fill_c=G1)
    put(d_, HIST, 16, "=selAno-1", fnt(7, P1, bold=True), fmt="0", align=RIGHT, fill_c=G1)
    put(d_, HIST, 17, "VARIAÇÃO", fnt(7, P1, bold=True), align=RIGHT, fill_c=G1)
    yrf = lambda y: f'tblLanc[Data],">="&DATE({y},1,1),tblLanc[Data],"<="&DATE({y},12,31)'
    ok = 'tblLanc[Efetivado],"Sim"'
    comp = [
        ("Receitas", lambda y: f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",{ok},{yrf(y)})'),
        ("Despesas", lambda y: f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Despesa",{ok},{yrf(y)})'),
        ("Resultado", None),
        ("Guardado", lambda y: f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Transferência para reserva",{ok},{yrf(y)})-SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Resgate da reserva",{ok},{yrf(y)})'),
        ("Odontologia", lambda y: f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",{ok},tblLanc[Categoria],catOdonto,{yrf(y)})'),
        ("Acadêmico", lambda y: f'=SUMIFS(tblLanc[Valor],tblLanc[Tipo],"Receita",{ok},tblLanc[Categoria],catAcad,{yrf(y)})'),
    ]
    for i, (lab, fn) in enumerate(comp):
        r = H1 + i * 2
        put(d_, r, 13, lab, fnt(9, G1, bold=True), align=LEFT, merge_to=(r + 1, 14), border=b)
        if fn:
            a, bb = fn("selAno"), fn("(selAno-1)")
        else:
            a, bb = f"=O{H1}-O{H1 + 2}", f"=P{H1}-P{H1 + 2}"
        put(d_, r, 15, a, fnt(9, G1), fmt=BRL0, align=RIGHT, merge_to=(r + 1, 15), border=b)
        put(d_, r, 16, bb, fnt(9, TX), fmt=BRL0, align=RIGHT, merge_to=(r + 1, 16), border=b)
        put(d_, r, 17, f'=IF(P{r}=0,"—",(O{r}-P{r})/ABS(P{r}))', fnt(9, T1, bold=True), fmt='+0%;-0%;0%', align=RIGHT,
            merge_to=(r + 1, 17), border=b)

    # detalhamento do mês (dados dos gráficos de distribuição)
    section(d_, DET - 1, 2, "04 · Detalhamento do mês")
    put(d_, DET, 2, "FONTE DE RECEITA", fnt(7, P1, bold=True), align=LEFT, fill_c=G1, merge_to=(DET, 4))
    put(d_, DET + 1, 2, None)
    put(d_, DET, 5, "Recebido", fnt(7, P1, bold=True), align=RIGHT, fill_c=G1)
    put(d_, DET, 6, "%", fnt(7, P1, bold=True), align=RIGHT, fill_c=G1)
    # o título da série do donut fica na célula E{DET+1}? -> usar linha DET+1 como cabeçalho da série
    put(d_, DET + 1, 2, "Fontes (top 6 + demais)", fnt(7, TX, italic=True), align=LEFT, merge_to=(DET + 1, 4))
    put(d_, DET + 1, 5, "Receitas", fnt(7, TX, italic=True), align=RIGHT)
    for j in range(1, 7):
        r = DET + 1 + j
        lg = f"LARGE(Sistema!$R$2:$R$41,{j})"
        put(d_, r, 2, f'=IFERROR(INDEX(Sistema!$H$2:$H$41,MATCH({lg},Sistema!$R$2:$R$41,0)),"")', fnt(9, G1), align=LEFT, merge_to=(r, 4), border=b)
        put(d_, r, 5, f"=IFERROR(ROUND({lg},2),0)", fnt(9, G1), fmt=BRL, align=RIGHT, border=b)
        put(d_, r, 6, f"=IF(kRec=0,0,E{r}/kRec)", fnt(9, TX), fmt=PCT, align=RIGHT, border=b)
    r = DET + 8
    put(d_, r, 2, "Demais fontes", fnt(9, TX), align=LEFT, merge_to=(r, 4), border=b)
    put(d_, r, 5, f"=MAX(kRec-SUM(E{DET + 2}:E{DET + 7}),0)", fnt(9, G1), fmt=BRL, align=RIGHT, border=b)
    put(d_, r, 6, f"=IF(kRec=0,0,E{r}/kRec)", fnt(9, TX), fmt=PCT, align=RIGHT, border=b)

    put(d_, DET, 10, "CATEGORIA DE DESPESA", fnt(7, P1, bold=True), align=LEFT, fill_c=G1, merge_to=(DET, 15))
    put(d_, DET, 16, "%", fnt(7, P1, bold=True), align=RIGHT, fill_c=G1)
    put(d_, DET, 17, "Pago", fnt(7, P1, bold=True), align=RIGHT, fill_c=G1)
    put(d_, DET + 1, 10, "Categorias (top 10 + demais)", fnt(7, TX, italic=True), align=LEFT, merge_to=(DET + 1, 15))
    put(d_, DET + 1, 17, "Despesas", fnt(7, TX, italic=True), align=RIGHT)
    for j in range(1, 11):
        r = DET + 1 + j
        lg = f"LARGE(Sistema!$U$2:$U$41,{j})"
        put(d_, r, 10, f'=IFERROR(INDEX(Sistema!$S$2:$S$41,MATCH({lg},Sistema!$U$2:$U$41,0)),"")', fnt(9, G1), align=LEFT, merge_to=(r, 15), border=b)
        put(d_, r, 16, f"=IF(kDesp=0,0,Q{r}/kDesp)", fnt(9, TX), fmt=PCT, align=RIGHT, border=b)
        put(d_, r, 17, f"=IFERROR(ROUND({lg},2),0)", fnt(9, G1), fmt=BRL, align=RIGHT, border=b)
    r = DET + 12
    put(d_, r, 10, "Demais categorias", fnt(9, TX), align=LEFT, merge_to=(r, 15), border=b)
    put(d_, r, 16, f"=IF(kDesp=0,0,Q{r}/kDesp)", fnt(9, TX), fmt=PCT, align=RIGHT, border=b)
    put(d_, r, 17, f"=MAX(kDesp-SUM(Q{DET + 2}:Q{DET + 11}),0)", fnt(9, G1), fmt=BRL, align=RIGHT, border=b)

    put(d_, DET + 15, 2, "Todos os números consideram apenas valores efetivamente recebidos ou pagos. Transferências e resgates da reserva "
                         "não são despesa nem receita. Fonte única: aba Lançamentos.", fnt(8, TX, italic=True), align=LEFT0, merge_to=(DET + 15, 17))
    put(d_, DET + 17, 2, "ODONTOLOGIA · TECNOLOGIA · DESIGN · CIÊNCIA", fnt(7, TXD, bold=True), align=LEFT0, merge_to=(DET + 17, 9))
    put(d_, DET + 17, 10, "DR. DANIEL PASSOS  ·  CRO-BA 32800", fnt(7, TXD, bold=True),
        align=Alignment(horizontal="right", vertical="center"), merge_to=(DET + 17, 17))
    d_.freeze_panes = None
    protect(d_)

    # impressão / visual
    d_.print_area = f"A1:R{DET + 18}"
    d_.page_setup.orientation = "portrait"
    d_.page_setup.fitToWidth = 1
    d_.sheet_properties.pageSetUpPr.fitToPage = True
    d_.page_setup.fitToHeight = 0
    wb.active = 0

    # ---------------------------------------------------- dados de teste
    if teste:
        def wl(rows):
            for i, row in enumerate(rows):
                for j, v in enumerate(row):
                    if v is not None:
                        l.cell(LH + 1 + i, 2 + j, v)
        D = dt.date
        wl([
            [D(2026, 12, 1), "Comissão nov", "Receita", "Odontologia", "Clínica 1", None, "PIX", 1000, "Recebido"],
            [D(2026, 12, 1), "Comissão pendente", "Receita", "Odontologia", "Clínica 2", None, "PIX", 500, "Pendente"],
            [D(2026, 12, 1), "TCC Ana", "Receita", "Freelancer acadêmico", "Freelancer", "Ana Teste", "PIX", 800, "Recebido"],
            [D(2026, 12, 1), "Claude", "Despesa", "Assinaturas", "Pessoal", None, "Cartão de crédito", 110, "Pago", None, "Claude"],
            [D(2026, 12, 1), "Mercado", "Despesa", "Alimentação", "Pessoal", None, "PIX", 200, "Pago"],
            [D(2026, 12, 2), "Bel", "Despesa", "Contas fixas", "Pessoal", None, "PIX", 300, "Pendente", None, "Bel"],
            [D(2026, 12, 1), "Reserva", "Transferência para reserva", "Reserva financeira", "Pessoal", None, "PIX", 150, "Pago"],
            [D(2026, 12, 2), "Resgate", "Resgate da reserva", "Reserva financeira", "Pessoal", None, "PIX", 50, "Recebido"],
            [D(2026, 12, 1), "Ração", "Despesa", "Pets", "Pessoal", None, "PIX", 40, "Pago"],
            [D(2026, 12, 1), "Clínica nova", "Receita", "Odontologia", "Clínica 3", None, "PIX", 25, "Recebido"],
            [D(2027, 1, 5), "Comissão jan", "Receita", "Odontologia", "Clínica 1", None, "PIX", 2000, "Recebido"],
            [D(2027, 1, 6), "Aluguel", "Despesa", "Moradia", "Pessoal", None, "PIX", 900, "Pago"],
            [D(2026, 12, 1), "Erro proposital", "Receita", "Outras receitas", "Outros", None, "PIX", 10, "Pago"],
        ])

    wb.save(out)


if __name__ == "__main__":
    out = sys.argv[1]
    build(out, teste="--teste" in sys.argv)
    print("ok", out)
