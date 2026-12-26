// Contas com papel de sócio e convites por link. Usado por /api/painel e /api/convite.
import { createHash, randomBytes, randomInt, timingSafeEqual } from "node:crypto";
import { admin } from "@netlify/identity";
import { getStore } from "@netlify/blobs";

export const PAPEL = "socio";
export const json = (corpo: unknown, status = 200) => Response.json(corpo, { status, headers: { "Cache-Control": "private, no-store" } });
export const erro = (status: number, motivo: string, mais: Record<string, unknown> = {}) => json({ erro: motivo, ...mais }, status);
export const texto = (v: unknown, max: number) => (typeof v === "string" && v.trim().length > 0 && v.length <= max ? v.trim() : "");
export const emailOk = (v: unknown) => { const e = texto(v, 200).toLowerCase(); return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e) ? e : ""; };

type ComPapel = { id: string; roles?: string[]; appMetadata?: Record<string, unknown> };
export const papeis = (u: Omit<ComPapel, "id">) => (u.roles ?? (u.appMetadata?.roles as string[]) ?? []);
export const comPapel = (u: Omit<ComPapel, "id">) => ({ ...(u.appMetadata ?? {}), roles: [...new Set([...papeis(u), PAPEL])] });
export const daPapel = (u: ComPapel) => admin.updateUser(u.id, { app_metadata: comPapel(u) });
export async function contas() { const l = []; for (let page = 1; page <= 50; page++) { const p = await admin.listUsers({ page, perPage: 100 }); l.push(...p); if (p.length < 100) break; } return l; }

// ---------- convites ----------
// O link leva um segredo e o código de 6 números vai separado. Aqui só ficam os resumos (hash) dos dois.
export type Convite = { codigo: string; vagas: number; erros: number; usos: { email: string; em: string }[]; vence: string; por: string; usoMedido: boolean };
export const DIAS = 3, MAX_ERROS = 6;
const loja = () => getStore({ name: "painel-convites", consistency: "strong" });
const resumo = (t: string) => createHash("sha256").update(t).digest("hex");
export const idDoConvite = (segredo: unknown) => (typeof segredo === "string" && /^[\w-]{32}$/.test(segredo) ? resumo(segredo) : "");
const codigoResumo = (id: string, codigo: string) => resumo(`${id}:${codigo}`);
export const codigoConfere = (c: Convite, id: string, codigo: string) => timingSafeEqual(Buffer.from(c.codigo), Buffer.from(codigoResumo(id, codigo)));
export const situacao = (c: Convite) => (c.erros >= MAX_ERROS ? "bloqueado" : c.usos.length >= c.vagas ? "usado" : Date.parse(c.vence) < Date.now() ? "vencido" : "aberto");

export async function criaConvite(vagas: number, por: string, usoMedido: boolean) {
  const segredo = randomBytes(24).toString("base64url"), id = idDoConvite(segredo), codigo = String(randomInt(1_000_000)).padStart(6, "0");
  const c: Convite = { codigo: codigoResumo(id, codigo), vagas, erros: 0, usos: [], vence: new Date(Date.now() + DIAS * 864e5).toISOString(), por, usoMedido };
  await loja().setJSON(id, c, { onlyIfNew: true });
  return { segredo, codigo, vagas, vence: c.vence };
}
export const leConvite = (id: string) => loja().get(id, { type: "json" }) as Promise<Convite | null>;
export const apagaConvite = (id: string) => loja().delete(id);
export async function listaConvites() {
  const s = loja(), { blobs } = await s.list(), l = [];
  for (const { key } of blobs) {
    const c = (await s.get(key, { type: "json" })) as Convite | null;
    if (!c) continue;
    if (Date.parse(c.vence) < Date.now() - 30 * 864e5) { await s.delete(key); continue; } // faxina: um mês depois de vencer
    l.push({ id: key, vagas: c.vagas, usos: c.usos.map((u) => u.email), vence: c.vence, situacao: situacao(c) });
  }
  return l.sort((a, b) => b.vence.localeCompare(a.vence));
}
// Troca segura: duas pessoas usando o mesmo link ao mesmo tempo nunca passam do número de vagas.
export async function mudaConvite<T>(id: string, f: (c: Convite) => T): Promise<T | null> {
  const s = loja();
  for (let i = 0; i < 8; i++) {
    const atual = await s.getWithMetadata(id, { type: "json" });
    if (!atual) return null;
    const c = structuredClone(atual.data as Convite), antes = JSON.stringify(c), r = f(c);
    if (JSON.stringify(c) === antes) return r;
    if ((await s.setJSON(id, c, { onlyIfMatch: atual.etag! })).modified) return r;
    await new Promise((ok) => setTimeout(ok, 40 + Math.random() * 120));
  }
  throw new Error("concorrencia");
}
