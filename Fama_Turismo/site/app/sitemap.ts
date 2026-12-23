import type { MetadataRoute } from "next";
import { VIAGENS } from "@/lib/viagens";
import { GUIAS } from "@/lib/guias";
import { SITE } from "@/lib/seo";

export const dynamic = "force-static";

export default function sitemap(): MetadataRoute.Sitemap {
  return [
    { url: `${SITE}/`, changeFrequency: "weekly", priority: 1 },
    { url: `${SITE}/guias/`, changeFrequency: "monthly", priority: 0.7 },
    ...VIAGENS.map((v) => ({ url: `${SITE}/viagens/${v.slug}/`, changeFrequency: "weekly" as const, priority: v.status === "disponivel" ? 0.9 : 0.5 })),
    ...GUIAS.map((g) => ({ url: `${SITE}/guias/${g.slug}/`, lastModified: g.atualizado, changeFrequency: "monthly" as const, priority: 0.8 })),
  ];
}
