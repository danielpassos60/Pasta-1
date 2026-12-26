// Convite de sócio: quem recebeu o link e o código cria a conta e já entra com o papel "socio".
import { admin, getIdentityConfig, verifyRequestOrigin } from "@netlify/identity";
import { codigoConfere, comPapel, contas, daPapel, emailOk, erro, idDoConvite, json, leConvite, MAX_ERROS, mudaConvite, PAPEL, papeis, situacao, texto } from "../lib/acessos.mts";

const STATUS: Record<string, number> = { bloqueado: 423, usado: 409, vencido: 410 };

async function senhaConfere(email: string, senha: string) {
  const r = await fetch(`${getIdentityConfig()!.url}/token`, { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: new URLSearchParams({ grant_type: "password", username: email, password: senha }) });
  if (r.status >= 500 || r.status === 429) throw new Error("identity " + r.status);
  return r.ok;
}

async function ativa(email: string, senha: string, nome: string, usoMedido: boolean): Promise<"ok" | "ja-tem-conta"> {
  const ja = (await contas()).find((u) => u.email?.toLowerCase() === email);
  if (!ja) {
    const novo = await admin.createUser({ email, password: senha, data: { app_metadata: { roles: [PAPEL] }, user_metadata: { full_name: nome } } });
    if (!papeis(novo).includes(PAPEL)) await daPapel(novo);
    return "ok";
  }
  // Conta que nunca foi usada (e-mail sem confirmar ou acesso provisório em que ninguém entrou): vale a senha escolhida agora.
  if (!ja.confirmedAt || (usoMedido && !ja.lastSignInAt)) {
    await admin.updateUser(ja.id, { password: senha, confirm: true, app_metadata: comPapel(ja), user_metadata: { ...(ja.userMetadata ?? {}), full_name: ja.name || nome } });
    return "ok";
  }
  // Conta em uso: só vira sócio quem souber a senha dela.
  if (!(await senhaConfere(email, senha))) return "ja-tem-conta";
  await daPapel(ja);
  return "ok";
}

export default async (req: Request) => {
  try {
    if (req.method !== "POST") return erro(405, "metodo");
    try { verifyRequestOrigin(req); } catch { return erro(403, "origem"); }
    const cru = await req.text();
    if (cru.length > 4000) return erro(413, "grande");
    let p: any; try { p = JSON.parse(cru); } catch { return erro(400, "formato"); }

    const id = idDoConvite(p?.convite);
    if (!id) return erro(404, "nao-existe");
    if (p.op === "ver") {
      const c = await leConvite(id); if (!c) return erro(404, "nao-existe");
      const s = situacao(c);
      return s === "aberto" ? json({ vence: c.vence }) : erro(STATUS[s], s);
    }
    if (p.op !== "ativar") return erro(400, "pedido");

    const nome = texto(p.nome, 120), email = emailOk(p.email), senha = typeof p.senha === "string" ? p.senha : "";
    if (nome.length < 2) return erro(400, "nome");
    if (!email) return erro(400, "email");
    if (senha.length < 8 || Buffer.byteLength(senha) > 72) return erro(400, "senha");
    if (!/^\d{6}$/.test(String(p.codigo ?? ""))) return erro(400, "codigo", { restam: MAX_ERROS });

    // Confere o código e já reserva a vaga, numa gravação só.
    const v = await mudaConvite(id, (c) => {
      const s = situacao(c), repetido = c.usos.some((u) => u.email === email);
      if (s !== "aberto" && !(s === "usado" && repetido)) return { erro: s };
      if (!codigoConfere(c, id, String(p.codigo))) { c.erros++; return { erro: c.erros >= MAX_ERROS ? "bloqueado" : "codigo", restam: MAX_ERROS - c.erros }; }
      if (!repetido) c.usos.push({ email, em: new Date().toISOString() });
      return { reservou: !repetido, usoMedido: c.usoMedido };
    });
    if (!v) return erro(404, "nao-existe");
    if (v.erro) return erro(STATUS[v.erro] ?? 400, v.erro, { restam: v.restam });

    let r: Awaited<ReturnType<typeof ativa>> | undefined;
    try { r = await ativa(email, senha, nome, v.usoMedido!); }
    finally {
      if (r !== "ok") await mudaConvite(id, (c) => { if (v.reservou) c.usos = c.usos.filter((u) => u.email !== email); if (r === "ja-tem-conta") c.erros++; });
    }
    if (r !== "ok") return erro(409, r!);
    console.log("convite: conta de sócio ativada");
    return json({ ok: true });
  } catch (e) {
    console.error("convite", e instanceof Error ? e.message : e);
    return erro(500, "servidor");
  }
};
export const config = { path: "/api/convite" };
