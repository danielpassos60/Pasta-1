"use client";
import { useEffect, useRef, useState } from "react";
import { identidade } from "@/lib/conta";

type Passo = "abrindo" | "fora" | "dados" | "codigo" | "pronto";
const SEM_REDE = "Não conseguimos conectar agora. Confira sua internet e tente de novo.";
const FORA: Record<string, string> = {
  "nao-existe": "Este convite não existe ou foi cancelado.",
  vencido: "Este convite venceu.",
  usado: "Este convite já foi usado.",
  bloqueado: "Este convite foi bloqueado depois de várias tentativas erradas.",
};

async function pede(corpo: Record<string, string>) {
  const r = await fetch("/api/convite", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) });
  return { ok: r.ok, ...((await r.json().catch(() => ({}))) as { erro?: string; restam?: number }) };
}

export function Convite() {
  const [passo, setPasso] = useState<Passo>("abrindo");
  const [dados, setDados] = useState({ nome: "", email: "", senha: "" });
  const [ver, setVer] = useState(false);
  const [ocupado, setOcupado] = useState(false);
  const [erro, setErro] = useState("");
  const convite = useRef("");

  useEffect(() => {
    const abre = () => {
      convite.current = /#c=([\w-]+)/.exec(window.location.hash)?.[1] ?? "";
      setErro(""); setPasso("abrindo");
      pede({ op: "ver", convite: convite.current })
        .then((r) => { if (r.ok) setPasso("dados"); else { setErro(FORA[r.erro ?? ""] ?? SEM_REDE); setPasso("fora"); } })
        .catch(() => { setErro(SEM_REDE); setPasso("fora"); });
    };
    abre();
    window.addEventListener("hashchange", abre);
    return () => window.removeEventListener("hashchange", abre);
  }, []);

  function guarda(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const d = new FormData(e.currentTarget), g = (k: string) => String(d.get(k) ?? "");
    setDados({ nome: g("nome").trim(), email: g("email").trim().toLowerCase(), senha: g("senha") });
    setErro(""); setPasso("codigo");
  }

  async function ativa(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const codigo = String(new FormData(e.currentTarget).get("codigo") ?? "").replace(/\D/g, "");
    if (codigo.length !== 6) { setErro("O código tem 6 números."); return; }
    setErro(""); setOcupado(true);
    try {
      const r = await pede({ op: "ativar", convite: convite.current, codigo, ...dados });
      if (r.ok) {
        setPasso("pronto");
        window.history.replaceState(null, "", window.location.pathname);
        try { await (await identidade()).login(dados.email, dados.senha); window.location.assign("/painel/"); }
        catch { window.location.assign("/entrar/#painel"); }
        return;
      }
      if (r.erro === "codigo") setErro(`Código errado. Confira os 6 números. ${r.restam === 1 ? "Resta 1 tentativa" : `Restam ${r.restam} tentativas`}.`);
      else if (r.erro === "ja-tem-conta") { setErro("Este e-mail já tem conta no site. Digite a senha dessa conta. Se não lembra, crie outra em Entrar, Esqueci a senha, e volte a este link."); setPasso("dados"); }
      else if (r.erro === "nome") { setErro("Digite seu nome completo."); setPasso("dados"); }
      else if (r.erro === "email") { setErro("Confira o e-mail."); setPasso("dados"); }
      else if (r.erro === "senha") { setErro("Escolha uma senha entre 8 e 72 caracteres."); setPasso("dados"); }
      else if (FORA[r.erro ?? ""]) { setErro(FORA[r.erro!]); setPasso("fora"); }
      else setErro(SEM_REDE);
    } catch { setErro(SEM_REDE); }
    setOcupado(false);
  }

  const aviso = erro && <p className="nota nota--erro" role="alert">{erro}</p>;
  if (passo === "abrindo") return <div className="entrar__cx"><h1>Convite da Fama</h1><p className="entrar__txt" role="status">Abrindo seu convite...</p></div>;
  if (passo === "pronto") return <div className="entrar__cx"><h1>Conta ativada</h1><p className="nota nota--ok" role="status">Tudo certo. Abrindo o painel...</p></div>;
  if (passo === "fora") return (
    <div className="entrar__cx">
      <h1>Convite da Fama</h1>
      <p className="entrar__txt">Não deu para abrir este convite.</p>
      {aviso}
      {erro === SEM_REDE
        ? <button className="btn btn--coral btn--lg btn--full" onClick={() => window.location.reload()}>Tentar de novo</button>
        : <><p>Peça um link novo para quem te convidou. Se você já ativou sua conta, é só entrar.</p><a className="btn btn--coral btn--lg btn--full convite__entrar" href="/entrar/#painel">Entrar</a></>}
    </div>
  );
  if (passo === "codigo") return (
    <div className="entrar__cx">
      <p className="convite__passo">Passo 2 de 2</p>
      <h1>Digite o código</h1>
      <p className="entrar__txt">São 6 números. Quem te convidou manda o código pelo WhatsApp.</p>
      {aviso}
      <form className="form" method="post" onSubmit={ativa}>
        <label className="campo">Código<input className="convite__codigo" name="codigo" inputMode="numeric" autoComplete="one-time-code" pattern="[0-9 ]*" maxLength={7} placeholder="000000" required autoFocus /></label>
        <button className="btn btn--coral btn--lg btn--full" disabled={ocupado}>{ocupado ? "Aguarde..." : "Ativar minha conta"}</button>
      </form>
      <button className="entrar__link" onClick={() => { setErro(""); setPasso("dados"); }}>Voltar e corrigir meus dados</button>
      <p className="convite__email">Conta: <b>{dados.email}</b></p>
    </div>
  );
  return (
    <div className="entrar__cx">
      <p className="convite__passo">Passo 1 de 2</p>
      <h1>Crie seu acesso de sócio</h1>
      <p className="entrar__txt">Com ele você abre o painel da Fama. Já tem conta no site? Use o mesmo e-mail e a mesma senha.</p>
      {aviso}
      <form className="form" method="post" onSubmit={guarda}>
        <label className="campo">Nome completo<input name="nome" autoComplete="name" minLength={2} maxLength={120} defaultValue={dados.nome} required /></label>
        <label className="campo">E-mail<input name="email" type="email" autoComplete="email" maxLength={200} defaultValue={dados.email} required /></label>
        <div className="campo"><label htmlFor="senha">Senha</label>
          <span className="campo__senha">
            <input id="senha" name="senha" type={ver ? "text" : "password"} autoComplete="new-password" minLength={8} maxLength={72} defaultValue={dados.senha} required aria-describedby="dica-senha" />
            <button type="button" onClick={() => setVer(!ver)}>{ver ? "Esconder" : "Mostrar"}</button>
          </span>
          <small id="dica-senha">Mínimo de 8 caracteres.</small>
        </div>
        <label className="aceite"><input type="checkbox" defaultChecked={Boolean(dados.email)} required /><span>Li e aceito os <a href="/termos/" target="_blank">Termos de uso</a> e a <a href="/privacidade/" target="_blank">Política de privacidade</a>.</span></label>
        <button className="btn btn--coral btn--lg btn--full">Continuar</button>
      </form>
    </div>
  );
}
