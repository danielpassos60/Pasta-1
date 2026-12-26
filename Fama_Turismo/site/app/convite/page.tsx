import type { Metadata } from "next";
import { Convite } from "@/components/Convite";
import { Foto } from "@/components/Foto";
import { Rastro } from "@/components/Rastro";

export const metadata: Metadata = {
  title: "Convite para o painel",
  description: "Crie seu acesso ao painel da Fama Turismo.",
  alternates: { canonical: "/convite/" },
  robots: { index: false, follow: false },
};

export default function PaginaConvite() {
  return (
    <section className="entrar">
      <div className="entrar__foto"><Foto src="/fotos/buzios.jpg" alt="" prioridade sizes="(max-width: 900px) 100vw, 50vw" /><div className="entrar__frase"><p>A experiência começa antes do embarque.</p><Rastro cor="#fff" /></div><span className="legenda">Búzios</span></div>
      <Convite />
    </section>
  );
}
