// Liga o painel ao servidor do site (/api/painel). O login é o mesmo de /entrar/.
(() => {
  const porta = (t, link, nome) => { const p = document.getElementById("porta"); if (!p) return; document.body.classList.add("espera"); p.hidden = false; p.replaceChildren(Object.assign(document.createElement("p"), { textContent: t })); if (link) p.append(Object.assign(document.createElement("a"), { href: link, textContent: nome })); };
  const abre = () => { document.body.classList.remove("espera"); document.getElementById("porta").hidden = true; };
  let dados = null, ouvintes = [], aberto = false;
  async function pede(corpo) {
    const r = await fetch("/api/painel", corpo ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) } : { cache: "no-store" });
    const j = await r.json().catch(() => ({}));
    if (r.status === 401) { if (!aberto) location.replace("/entrar/#painel"); else porta("Sua sessão terminou. Entre de novo para continuar.", "/entrar/#painel", "Entrar"); }
    if (r.status === 403 && j.erro === "sem-acesso") porta("Esta conta não tem acesso ao painel dos sócios.", "/conta/", "Ir para minha conta");
    if (!r.ok) throw Object.assign(new Error(j.erro || "rede"), { status: r.status });
    return j;
  }
  const foto = (c) => ({ metadata: { fromCache: false }, docs: Object.entries(dados[c] || {}).map(([id, d]) => ({ id, data: () => d })) });
  async function busca() {
    const j = await pede(), antes = dados; dados = j.dados; window.FAMA.eu = j.eu;
    for (const [c, f] of ouvintes) if (!antes || JSON.stringify(antes[c]) !== JSON.stringify(dados[c])) f(foto(c));
  }
  // Uma gravação por vez, na ordem em que foram feitas.
  let fila = Promise.resolve();
  const grava = (corpo) => { const p = fila.then(async () => { await pede(corpo); await busca(); }); fila = p.catch(() => {}); return p; };
  const doc = (caminho) => { const [col, id] = caminho.split("/"); return { set: (d) => grava({ op: "set", col, id, dados: d }), update: (d) => grava({ op: "update", col, id, dados: d }), delete: () => grava({ op: "delete", col, id }) }; };
  window.FAMA = {
    eu: "", abre, pede,
    db: { doc, collection: (c) => ({ onSnapshot: (f) => { ouvintes.push([c, f]); if (dados) f(foto(c)); } }) },
    async comeca() {
      try { await busca(); aberto = true; abre(); } catch (e) { if (e.status !== 401 && e.message !== "sem-acesso") porta("O painel não abriu agora. Confira a internet e tente de novo.", "/painel/", "Tentar de novo"); throw e; }
      const de = () => { if (!document.hidden) fila = fila.then(busca).catch(() => {}); };
      setInterval(de, 30000); addEventListener("focus", de);
    },
  };
})();
