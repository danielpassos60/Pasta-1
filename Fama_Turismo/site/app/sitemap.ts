import type { MetadataRoute } from "next";
import { VIAGENS, venda } from "@/lib/viagens";
import { GUIAS } from "@/lib/guias";
import { SITE } from "@/lib/seo";

export const dynamic = "force-static";

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    { url: `${SITE}/`, changeFrequency: "weekly", priority: 1 },
    ...[["viagens", 0.9], ["destinos", 0.8], ["como-funciona", 0.7], ["monte-sua-mala", 0.7], ["feriados-2027", 0.8], ["duvidas", 0.7], ["pergunte-ao-chatgpt", 0.5], ["contato", 0.6], ["sobre", 0.6], ["termos", 0.2], ["privacidade", 0.2]].map(([p, n]) => ({ url: `${SITE}/${p}/`, changeFrequency: "monthly" as const, priority: n as number })),
    { url: `${SITE}/guias/`, changeFrequency: "monthly", priority: 0.7 },
    ...VIAGENS.map((v) => ({ url: `${SITE}/viagens/${v.slug}/`, changeFrequency: "weekly" as const, priority: venda(v) ? 0.9 : 0.5 })),
    ...GUIAS.map((g) => ({ url: `${SITE}/guias/${g.slug}/`, lastModified: g.atualizado, changeFrequency: "monthly" as const, priority: 0.8 })),
  ];
}
