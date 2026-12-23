import type { Metadata } from "next";
import { Conta } from "@/components/Conta";
import { disponiveis } from "@/lib/viagens";

export const metadata: Metadata = { title: "Minha conta", alternates: { canonical: "/conta/" }, robots: { index: false } };

export default function PaginaConta() { return <Conta viagens={disponiveis()} />; }
