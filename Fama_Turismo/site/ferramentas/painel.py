"""Gera public/painel/index.html a partir de ../Dashboard/index.html (fonte única do painel).
Rodar depois de mudar o Dashboard: python3 ferramentas/painel.py"""
import os, re, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = f"{A}/public/painel"
h = open(f"{A}/../Dashboard/index.html").read()
def troca(a, b):
    global h
    assert h.count(a) == 1, (h.count(a), a[:70]); h = h.replace(a, b)
os.makedirs(f"{O}/fontes", exist_ok=True)
F = [("Inter", 400, "Inter"), ("Inter", 500, "InterMedium"), ("Inter", 600, "InterSemiBold"), ("Plus Jakarta Sans", 700, "PlusJakartaSansBold"), ("Plus Jakarta Sans", 800, "PlusJakartaSansExtraBold")]
for _, _, f in F: shutil.copy(f"{A}/app/fonts/{f}.woff2", f"{O}/fontes/")
h = re.sub(r'<link rel="stylesheet" href="https://fonts[^>]+>', "<style>" + "".join(f'@font-face{{font-family:"{n}";font-weight:{p};font-display:swap;src:url(fontes/{f}.woff2) format("woff2")}}' for n, p, f in F) + "</style>", h)
h = re.sub(r'<meta name="claude:search"[^>]+>', '<meta name="robots" content="noindex,nofollow">', h)
troca("<body>", '<body class="espera">')
troca("</head>", "<style>.espera #app{visibility:hidden}#porta{position:fixed;inset:0;display:grid;place-content:center;justify-items:center;gap:16px;padding:24px;text-align:center;background:#142A43;color:#fff;font-size:18px;z-index:5}#porta a{color:#142A43;background:#fff;border-radius:10px;padding:12px 18px;font-weight:600;text-decoration:none}</style></head>")
troca('<div id="app">', '<div id="porta" role="status"><p>Abrindo o painel…</p></div>\n<div id="app">')
troca('<script>\n{', '<script src="banco.js"></script>\n<script>\n{')
open(f"{O}/index.html", "w").write(h); print("ok", len(h))
