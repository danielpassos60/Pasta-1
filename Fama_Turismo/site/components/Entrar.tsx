"use client";
import { useEffect, useState } from "react";
import { rastrear } from "@/lib/rastreio";
import { ehSocio, podeAbrirPainel, erroEmPortugues, erroNascimento, identidade, logadoNesteAparelho, TOKEN_DO_EMAIL } from "@/lib/conta";

type Modo = "entrar" | "criar" | "esqueci" | "nova-senha" | "convite";
const TXT: Record<Modo, [string, string, string]> = {
  entrar: ["Entrar na sua conta", "Use o e-mail do seu cadastro.", "Entrar"],
  criar: ["Criar sua conta", "Leva menos de um minuto.", "Criar conta"],
  esqueci: ["Esqueci a senha", "Enviamos um link para você criar outra.", "Enviar link"],
  "nova-senha": ["Criar nova senha", "Escolha uma senha com 8 letras ou números, no mínimo.", "Salvar senha"],
  convite: ["Bem-vindo à Fama", "Crie sua senha para ativar a conta.", "Ativar conta"],
};

export function Entrar() {
  const [modo, setModo] = useState<Modo>("entrar");
  const [ver, setVer] = useState(false);
  const [ocupado, setOcupado] = useState(false);
  const [erro, setErro] = useState("");
  const [aviso, setAviso] = useState("");
  const [token, setToken] = useState("");
  // Sócio vai direto para o painel. Quem protege os dados é o servidor (/api/painel), não esta escolha.
  const irConta = async () => {
    const u = await identidade().then((i) => i.getUser()).catch(() => null);
    window.location.assign((await podeAbrirPainel(u)) ? "/painel/" : "/conta/");
  };
  const troca = (m: Modo) => { setModo(m); setErro(""); setAviso(""); };

  useEffect(() => {
    if (!TOKEN_DO_EMAIL.test(window.location.hash)) {
      if (window.location.hash === "#criar") setModo("criar");
      if (logadoNesteAparelho()) identidade().then((i) => i.getUser()).then((u) => { if (u && !(window.location.hash === "#painel" && ehSocio(u))) irConta(); }).catch(() => {});
      return;
    }
    setOcupado(true);
    identidade().then((i) => i.handleAuthCallback()).then((r) => {
      if (r?.type === "recovery") setModo("nova-senha");
      else if (r?.type === "invite") { setToken(r.token ?? ""); setModo("convite"); }
      else irConta();
    }).catch((e) => {
      // Link do e-mail vale uma vez só. Usado ou vencido, o servidor responde 404 ou 4xx: já abre o pedido de outro.
      const st = e?.status ?? e?.cause?.status;
      window.history.replaceState(null, "", window.location.pathname);
      if (st >= 400 && st < 500 && st !== 429) { setModo("esqueci"); setErro("Este link já foi usado ou venceu. Digite seu e-mail para receber outro."); }
      else setErro(erroEmPortugues(e));
    }).finally(() => setOcupado(false));
  }, []);

  async function enviar(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const d = new FormData(e.currentTarget), g = (k: string) => String(d.get(k) ?? "");
    const email = g("email").trim(), senha = g("senha");
    setErro(""); setAviso("");
    if (modo === "criar") { const n = erroNascimento(g("nascimento")); if (n) { setErro(n); return; } }
    setOcupado(true);
    try {
      const i = await identidade();
      if (modo === "entrar") { await i.login(email, senha); await irConta(); }
      else if (modo === "criar") {
        await i.signup(email, senha, { full_name: g("nome").trim(), telefone: g("telefone").trim(), nascimento: g("nascimento") });
        rastrear("cadastro");
        if (logadoNesteAparelho()) await irConta();
        else { setModo("entrar"); setAviso(`Quase lá! Enviamos um link para ${email}. Toque nele para confirmar sua conta.`); }
      } else if (modo === "esqueci") {
        await i.requestPasswordRecovery(email);
        setAviso(`Se ${email} tiver conta, o link chega em alguns minutos. Olhe também o spam.`);
      } else if (modo === "nova-senha") { await i.updateUser({ password: senha }); await irConta(); }
      else { await i.acceptInvite(token, senha); await irConta(); }
    } catch (x) { setErro(erroEmPortugues(x)); }
    setOcupado(false);
  }

  const [titulo, texto, botao] = TXT[modo];
  const pedeEmail = modo === "entrar" || modo === "criar" || modo === "esqueci", pedeSenha = modo !== "esqueci", senhaNova = modo !== "entrar";
  return (
    <div className="entrar__cx">
      {(modo === "entrar" || modo === "criar") && (
        <div className="entrar__abas" role="group" aria-label="Entrar ou criar conta">
          <button aria-pressed={modo === "entrar"} onClick={() => troca("entrar")}>Entrar</button>
          <button aria-pressed={modo === "criar"} onClick={() => troca("criar")}>Criar conta</button>
        </div>
      )}
      <h1>{titulo}</h1>
      <p className="entrar__txt">{texto}</p>
      {aviso && <p className="nota nota--ok" role="status">{aviso}</p>}
      {erro && <p className="nota nota--erro" role="alert">{erro}</p>}
      <form className="form" method="post" onSubmit={enviar}>
        {modo === "criar" && <>
          <label className="campo">Nome completo<input name="nome" autoComplete="name" required /></label>
          <label className="campo">WhatsApp<input name="telefone" type="tel" autoComplete="tel" placeholder="(71) 90000-0000" required /></label>
          <label className="campo">Data de nascimento<input name="nascimento" type="date" autoComplete="bday" min="1900-01-01" required /></label>
        </>}
        {pedeEmail && <label className="campo">E-mail<input name="email" type="email" autoComplete="email" required /></label>}
        {pedeSenha && (
          <div className="campo"><label htmlFor="senha">Senha</label>
            <span className="campo__senha">
              <input id="senha" name="senha" type={ver ? "text" : "password"} autoComplete={senhaNova ? "new-password" : "current-password"} minLength={senhaNova ? 8 : undefined} required aria-describedby={senhaNova ? "dica-senha" : undefined} />
              <button type="button" onClick={() => setVer(!ver)}>{ver ? "Esconder" : "Mostrar"}</button>
            </span>
            {senhaNova && <small id="dica-senha">Mínimo de 8 caracteres.</small>}
          </div>
        )}
        {modo === "criar" && <label className="aceite"><input type="checkbox" required /><span>Li e aceito os <a href="/termos/">Termos de uso</a> e a <a href="/privacidade/">Política de privacidade</a>.</span></label>}
        <button className="btn btn--coral btn--lg btn--full" disabled={ocupado}>{ocupado ? "Aguarde..." : botao}</button>
      </form>
      {modo === "entrar" && <button className="entrar__link" onClick={() => troca("esqueci")}>Esqueci a senha</button>}
      {modo === "esqueci" && <button className="entrar__link" onClick={() => troca("entrar")}>Voltar para Entrar</button>}
    </div>
  );
}
