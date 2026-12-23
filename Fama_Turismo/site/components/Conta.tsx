"use client";
import { useEffect, useState } from "react";
import type { User } from "@netlify/identity";
import { podeAbrirPainel, erroEmPortugues, erroNascimento, identidade } from "@/lib/conta";
import { Viagem } from "@/lib/viagens";
import { waSac } from "@/lib/contato";
import { Passagem } from "./Passagem";

const dado = (u: User, k: string) => String(u.userMetadata?.[k] ?? "");

export function Conta({ viagens }: { viagens: Viagem[] }) {
  const [u, setU] = useState<User | null>(null);
  const [nota, setNota] = useState<{ ok: boolean; t: string } | null>(null);
  const [ocupado, setOcupado] = useState(false);
  const [socio, setSocio] = useState(false);
  useEffect(() => {
    identidade().then((i) => i.getUser()).then((x) => { if (!x) { window.location.replace("/entrar/"); return; } setU(x); podeAbrirPainel(x).then(setSocio); }).catch(() => window.location.replace("/entrar/"));
  }, []);
  if (!u) return <p className="wrap conta__espera" role="status">Abrindo sua conta...</p>;

  const salvar = async (e: React.FormEvent<HTMLFormElement>, tipo: "dados" | "senha") => {
    e.preventDefault();
    const form = e.currentTarget, d = new FormData(form);
    const nasc = String(d.get("nascimento") ?? ""), ruim = tipo === "dados" ? erroNascimento(nasc) : "";
    if (ruim) { setNota({ ok: false, t: ruim }); return; }
    setOcupado(true); setNota(null);
    try {
      const i = await identidade();
      await i.hydrateSession();
      if (tipo === "dados") {
        setU(await i.updateUser({ data: { full_name: String(d.get("nome")).trim(), telefone: String(d.get("telefone")).trim(), nascimento: nasc } }));
        setNota({ ok: true, t: "Dados salvos." });
      } else {
        await i.updateUser({ password: String(d.get("senha")) }); form.reset();
        setNota({ ok: true, t: "Senha trocada." });
      }
    } catch (x) { setNota({ ok: false, t: erroEmPortugues(x) }); }
    setOcupado(false);
  };
  const sair = async () => { try { await (await identidade()).logout(); } catch {} window.location.assign("/"); };
  const nome = dado(u, "full_name");
  return (
    <>
      <section className="conta__topo">
        <div className="wrap">
          <div><h1>Olá{nome ? `, ${nome.split(" ")[0]}` : ""}!</h1><p>{u.email}</p></div>
          <div className="conta__acoes">
            {socio && <a className="btn btn--coral" href="/painel/">Abrir painel dos sócios</a>}
            <button className="btn btn--branco" onClick={sair}>Sair</button>
          </div>
        </div>
      </section>
      <div className="wrap conta">
        {nota && <p className={`nota ${nota.ok ? "nota--ok" : "nota--erro"}`} role={nota.ok ? "status" : "alert"}>{nota.t}</p>}
        <div className="conta__grade">
          <section>
            <h2>Seus dados</h2>
            <form className="form" onSubmit={(e) => salvar(e, "dados")}>
              <label className="campo">Nome completo<input name="nome" autoComplete="name" defaultValue={nome} required /></label>
              <label className="campo">WhatsApp<input name="telefone" type="tel" autoComplete="tel" defaultValue={dado(u, "telefone")} required /></label>
              <label className="campo">Data de nascimento<input name="nascimento" type="date" autoComplete="bday" min="1900-01-01" defaultValue={dado(u, "nascimento")} required /></label>
              <button className="btn btn--marinho" disabled={ocupado}>Salvar dados</button>
            </form>
          </section>
          <section>
            <h2>Trocar senha</h2>
            <form className="form" onSubmit={(e) => salvar(e, "senha")}>
              <label className="campo">Nova senha<input name="senha" type="password" autoComplete="new-password" minLength={8} required /></label>
              <button className="btn btn--marinho" disabled={ocupado}>Trocar senha</button>
            </form>
          </section>
          <section className="conta__reservas">
            <h2>Suas reservas</h2>
            <p>As reservas são confirmadas pelo SAC no WhatsApp. Já comprou? Peça ali o comprovante e os dados do embarque.</p>
            <a className="btn btn--coral" href={waSac(`Olá! Sou ${nome || u.email} e quero consultar minha reserva.`)} target="_blank" rel="noopener">Consultar reserva</a>
            <a className="btn btn--linha" href="/monte-sua-mala/">Montar minha mala</a>
          </section>
        </div>
        <h2 className="sub">Viagens com vendas abertas</h2>
        <div className="passagens">{viagens.map((v) => <Passagem key={v.slug} v={v} />)}</div>
      </div>
    </>
  );
}
