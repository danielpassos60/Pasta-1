// API do painel dos sócios. Só responde a quem entrou com uma conta que tem o papel "socio".
// O papel fica em app_metadata, que só o servidor consegue mudar (o próprio usuário não).
import { admin, getIdentityConfig, refreshSession, verifyRequestOrigin } from "@netlify/identity";
import { getStore } from "@netlify/blobs";

const COLECOES = ["viagens", "reservas", "lancamentos", "campanhas", "clientes", "fornecedores", "eventos"];
const PAPEL = "socio";
type Doc = Record<string, unknown>;
type Colecao = Record<string, Doc>;
type Conta = { id: string; email: string; confirmed_at?: string; app_metadata?: { roles?: string[] } };

const VIAGENS_INICIAIS: Colecao = {
  praiadosaco2027: { titulo: "Praia do Saco + Lagoa dos Tambaquis", curto: "Praia do Saco", preco: 175, ida: "2027-02-21", volta: "2027-02-21", lugares: 42, status: "venda", embarque: "Terminal Rodoviário de Salvador", obs: "Casadinha (2 pessoas): R$ 300" },
  xingo2027: { titulo: "Cânions do Xingó + Piranhas", curto: "Xingó", preco: 650, ida: "2027-03-11", volta: "2027-03-14", lugares: 42, status: "venda", embarque: "", obs: "Crianças até 6 anos: R$ 50. Reserva: R$ 50" },
  portoseguro2027: { titulo: "Porto Seguro + Eco Parque Arraial d'Ajuda", curto: "Porto Seguro", preco: 799, ida: "2027-04-29", volta: "2027-05-02", lugares: 42, status: "venda", embarque: "", obs: "" },
};

const json = (corpo: unknown, status = 200) => Response.json(corpo, { status, headers: { "Cache-Control": "private, no-store" } });
const erro = (status: number, motivo: string) => json({ erro: motivo }, status);

// Confere o login direto no Netlify Identity. Nunca confia no conteúdo do cookie sem essa conferência.
async function quemE(req: Request): Promise<Conta | null> {
  let token = await refreshSession().catch(() => null);
  token ??= /(?:^|;\s*)nf_jwt=([^;]+)/.exec(req.headers.get("cookie") ?? "")?.[1] ?? null;
  const url = getIdentityConfig()?.url;
  if (!token || !url) return null;
  const r = await fetch(`${url}/user`, { headers: { Authorization: `Bearer ${decodeURIComponent(token)}` } });
  if (r.status === 401 || r.status === 403 || r.status === 404) return null;
  if (!r.ok) throw new Error("identity " + r.status);
  return r.json();
}
const ehSocio = (u: { app_metadata?: { roles?: string[] } }) => Array.isArray(u.app_metadata?.roles) && u.app_metadata.roles.includes(PAPEL);

const loja = () => getStore({ name: "painel-socios", consistency: "strong" });
// Troca segura: se o outro sócio salvou no mesmo instante, lê de novo e tenta outra vez.
async function altera(col: string, f: (c: Colecao) => void) {
  const s = loja();
  for (let i = 0; i < 6; i++) {
    const atual = await s.getWithMetadata(col, { type: "json" });
    const dados: Colecao = structuredClone((atual?.data as Colecao) ?? (col === "viagens" ? VIAGENS_INICIAIS : {}));
    if (atual) await s.setJSON(`copia/${new Date().toISOString().slice(0, 10)}/${col}`, atual.data, { onlyIfNew: true }); // cópia de segurança do dia
    f(dados);
    const r = await s.setJSON(col, dados, atual ? { onlyIfMatch: atual.etag! } : { onlyIfNew: true });
    if (r.modified) return;
    await new Promise((ok) => setTimeout(ok, 40 + Math.random() * 120));
  }
  throw new Error("concorrencia");
}

const texto = (v: unknown, max: number) => (typeof v === "string" && v.trim().length > 0 && v.length <= max ? v.trim() : "");
const emailOk = (v: unknown) => { const e = texto(v, 200).toLowerCase(); return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e) ? e : ""; };
async function contas() { const l = []; for (let page = 1; page <= 50; page++) { const p = await admin.listUsers({ page, perPage: 100 }); l.push(...p); if (p.length < 100) break; } return l; }
const papeis = (u: { roles?: string[]; appMetadata?: Record<string, unknown> }) => (u.roles ?? (u.appMetadata?.roles as string[]) ?? []);

const daPapel = (u: { id: string; roles?: string[]; appMetadata?: Record<string, unknown> }) => admin.updateUser(u.id, { app_metadata: { ...(u.appMetadata ?? {}), roles: [...new Set([...papeis(u), PAPEL])] } });

async function criaAcesso(email: string, senha: string) {
  const ja = (await contas()).find((u) => u.email?.toLowerCase() === email);
  if (ja) { await daPapel(ja); return "existente"; }
  if (senha.length < 10) return "senha-curta";
  const novo = await admin.createUser({ email, password: senha, data: { app_metadata: { roles: [PAPEL] } } });
  if (!papeis(novo).includes(PAPEL)) await daPapel(novo); // a criação pode ignorar o papel: confere e grava
  return "criado";
}

export default async (req: Request) => {
  try {
    if (req.method !== "GET") { try { verifyRequestOrigin(req); } catch { return erro(403, "origem"); } }
    const eu = await quemE(req);
    if (!eu) return erro(401, "entrar");
    if (!ehSocio(eu)) {
      // Dono do painel: o e-mail confirmado que está na variável SOCIO_PRINCIPAL do Netlify sempre recebe o papel.
      const dono = (process.env.SOCIO_PRINCIPAL ?? "").trim().toLowerCase();
      if (!dono || !eu.confirmed_at || eu.email?.toLowerCase() !== dono) return erro(403, "sem-acesso");
      await daPapel({ id: eu.id, appMetadata: eu.app_metadata, roles: eu.app_metadata?.roles });
      console.log("painel: papel de sócio gravado para o dono");
    }

    if (req.method === "GET") {
      const s = loja(), dados = await Promise.all(COLECOES.map((c) => s.get(c, { type: "json" })));
      return json({ eu: eu.email, dados: Object.fromEntries(COLECOES.map((c, i) => [c, dados[i] ?? (c === "viagens" ? VIAGENS_INICIAIS : {})])) });
    }
    if (req.method !== "POST") return erro(405, "metodo");
    const cru = await req.text();
    if (cru.length > 40_000) return erro(413, "grande");
    let p: any; try { p = JSON.parse(cru); } catch { return erro(400, "formato"); }

    if (p?.op === "acessos") return json({ lista: (await contas()).filter((u) => papeis(u).includes(PAPEL)).map((u) => ({ id: u.id, email: u.email, ultimo: u.lastSignInAt ?? "" })) });
    if (p?.op === "acesso-criar") { const e = emailOk(p.email); if (!e) return erro(400, "email"); const r = await criaAcesso(e, String(p.senha ?? "")); return r === "senha-curta" ? erro(400, r) : json({ resultado: r }); }
    if (p?.op === "acesso-tirar") {
      if (p.id === eu.id) return erro(400, "proprio");
      const u = (await contas()).find((x) => x.id === p.id); if (!u) return erro(404, "conta");
      await admin.updateUser(u.id, { app_metadata: { ...(u.appMetadata ?? {}), roles: papeis(u).filter((x) => x !== PAPEL) } });
      return json({ ok: true });
    }

    const { op, col, id, dados } = p ?? {};
    if (!COLECOES.includes(col) || !/^[a-z0-9]{4,64}$/i.test(String(id)) || !["set", "update", "delete"].includes(op)) return erro(400, "pedido");
    if (op !== "delete" && (typeof dados !== "object" || dados === null || Array.isArray(dados))) return erro(400, "dados");
    let achou = true;
    await altera(col, (c) => {
      achou = true;
      if (op === "delete") delete c[id];
      else if (op === "set") c[id] = dados;
      else if (Object.hasOwn(c, id)) c[id] = { ...c[id], ...dados };
      else achou = false;
    });
    return achou ? json({ ok: true }) : erro(404, "excluido");
  } catch (e) {
    console.error("painel", e instanceof Error ? e.message : e);
    return erro(500, "servidor");
  }
};
export const config = { path: "/api/painel" };
