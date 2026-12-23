import type { Metadata } from "next";
import { Entrar } from "@/components/Entrar";
import { Foto } from "@/components/Foto";
import { Rastro } from "@/components/Rastro";

export const metadata: Metadata = {
  title: "Entrar ou criar conta",
  description: "Acesse sua conta na Fama Turismo.",
  alternates: { canonical: "/entrar/" },
  robots: { index: false },
};

export default function PaginaEntrar() {
  return (
    <section className="entrar">
      <div className="entrar__foto"><Foto src="/fotos/buzios.jpg" alt="" prioridade sizes="(max-width: 900px) 100vw, 50vw" /><div className="entrar__frase"><p>A experiência começa antes do embarque.</p><Rastro cor="#fff" /></div><span className="legenda">Búzios</span></div>
      <Entrar />
    </section>
  );
}
