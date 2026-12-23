// Gera public/img/globo.json (Natural Earth, domínio público): mundo leve, América do Sul com mais detalhe. Uso: node ferramentas/globo.mjs
import fs from "fs";
import { feature } from "topojson-client";
const le = (n) => JSON.parse(fs.readFileSync(`node_modules/world-atlas/countries-${n}.json`));
const f = (n) => { const t = le(n); return feature(t, t.objects.countries).features; };
const SUL = new Set(["076", "032", "858", "600", "068", "604", "218", "170", "862", "328", "740"]); // sem a Guiana Francesa (parte da França no arquivo)
const red = (p, d) => { const r = []; for (const [x, y] of p) { const q = [+x.toFixed(d), +y.toFixed(d)], u = r[r.length - 1]; if (!u || u[0] !== q[0] || u[1] !== q[1]) r.push(q); } return r; };
const geo = (g, d, min) => {
  const P = (g.type === "Polygon" ? [g.coordinates] : g.coordinates).map((p) => p.map((a) => red(a, d)).filter((a) => a.length > 3)).filter((p) => p.length && p[0].length > min);
  return { type: "MultiPolygon", coordinates: P };
};
const junta = (l) => ({ type: "MultiPolygon", coordinates: l.flatMap((g) => g.coordinates) });
const a = f("110m"), b = f("50m");
const saida = {
  mundo: junta(a.filter((x) => !SUL.has(x.id) && x.id !== "010").map((x) => geo(x.geometry, 1, 3))),
  sul: junta(b.filter((x) => SUL.has(x.id) && x.id !== "076").map((x) => geo(x.geometry, 2, 8))),
  brasil: geo(b.find((x) => x.id === "076").geometry, 2, 8),
};
fs.writeFileSync("public/img/globo.json", JSON.stringify(saida));
