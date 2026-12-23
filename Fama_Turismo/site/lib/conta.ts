"use client";
// Conta do cliente: Netlify Identity guarda e-mail e senha. A biblioteca só é baixada nas páginas /entrar/ e /conta/.
export const identidade = () => import("@netlify/identity");

export const logadoNesteAparelho = () => typeof document !== "undefined" && /(^|;\s*)nf_jwt=/.test(document.cookie);

// Links que chegam por e-mail (confirmar cadastro, trocar senha) abrem o site com um destes códigos no endereço.
export const TOKEN_DO_EMAIL = /[#&](confirmation|recovery|invite|email_change)_token=/;

export function erroEmPortugues(e: unknown): string {
  const x = e as { name?: string; status?: number; message?: string; cause?: { status?: number } }, m = (x?.message ?? "").toLowerCase();
  const status = x?.status ?? x?.cause?.status;
  if (x?.name === "MissingIdentityError" || status === 404) return "O login ainda está sendo ativado. Enquanto isso, reserve pelo WhatsApp do SAC.";
  if (m.includes("not confirmed")) return "Falta confirmar seu e-mail. Abra a mensagem que enviamos e toque no link.";
  if (m.includes("already registered") || m.includes("already been registered")) return "Este e-mail já tem conta. Use Entrar ou Esqueci a senha.";
  if (m.includes("signups not allowed") || m.includes("disabled")) return "O cadastro está fechado no momento. Fale com o SAC pelo WhatsApp.";
  if (status === 429) return "Muitas tentativas seguidas. Espere alguns minutos e tente de novo.";
  if (m.includes("token") || m.includes("expired")) return "Este link venceu ou já foi usado. Peça um novo em Esqueci a senha.";
  if (status === 400 || status === 401 || m.includes("password")) return "E-mail ou senha não conferem. Tente de novo ou use Esqueci a senha.";
  return "Não conseguimos conectar agora. Confira sua internet e tente de novo.";
}

// Data de nascimento: conta é só para maiores de 18 (menor viaja na reserva do responsável).
const iso = (d: Date) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
export const limiteNascimento = () => { const d = new Date(); d.setFullYear(d.getFullYear() - 18); return iso(d); };
export function erroNascimento(v: string): string {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(v) || v < "1900-01-01" || v > iso(new Date())) return "Confira a data de nascimento.";
  if (v > limiteNascimento()) return "Para criar conta é preciso ter 18 anos. Menores viajam na reserva do responsável: fale com o SAC.";
  return "";
}

// Só decide o que mostrar na tela. A permissão de verdade é conferida no servidor.
export const ehSocio = (u: { roles?: string[]; appMetadata?: Record<string, unknown> } | null) =>
  Boolean(u && (u.roles ?? (u.appMetadata?.roles as string[] | undefined) ?? []).includes("socio"));

// Quando o login ainda não traz o papel, pergunta ao servidor. Cliente comum recebe 403 e segue como cliente.
export const podeAbrirPainel = async (u: Parameters<typeof ehSocio>[0]) =>
  ehSocio(u) || (Boolean(u) && (await fetch("/api/painel", { cache: "no-store" }).then((r) => r.ok).catch(() => false)));
