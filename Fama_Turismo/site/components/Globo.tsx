"use client";
import { useEffect, useRef, useState } from "react";
import { geoDistance, geoGraticule10, geoOrthographic, geoPath, type GeoPermissibleObjects } from "d3-geo";
import { COORD } from "@/lib/mapa";
import { Viagem, PONTO_DO_MAPA } from "@/lib/viagens";
import { AVIAO } from "./Rastro";

type Dados = { mundo: GeoPermissibleObjects; sul: GeoPermissibleObjects; brasil: GeoPermissibleObjects };
type Vista = { lon: number; lat: number; k: number };
const SSA = COORD.salvador, K_MIN = 0.92, K_MAX = 5.2;
const MARINHO = "#142A43", CORAL = "#E77B59";
const ABERTURA: Vista = { lon: -46, lat: -13, k: 1.45 }; // primeira parada: o Brasil inteiro na curva da Terra
const suave = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2);
const grade = geoGraticule10();
const ponto = (v: Viagem) => COORD[PONTO_DO_MAPA[v.slug]];
// Centro entre Salvador e o destino; quanto mais perto o destino, mais zoom.
const vistaDe = (p: [number, number]): Vista => {
  const graus = (geoDistance(SSA, p) * 180) / Math.PI;
  return { lon: (SSA[0] + p[0]) / 2, lat: (SSA[1] + p[1]) / 2, k: Math.min(4.4, Math.max(2.3, 17 / graus)) };
};

export function Globo({ viagens, sel, aoEscolher }: { viagens: Viagem[]; sel: string; aoEscolher: (slug: string) => void }) {
  const tela = useRef<HTMLCanvasElement>(null);
  const [pronto, setPronto] = useState(false);
  const [falhou, setFalhou] = useState(false);
  const api = useRef<{ ir: (slug: string) => void; zoom: (f: number) => void } | null>(null);
  const props = useRef({ viagens, sel, aoEscolher }); props.current = { viagens, sel, aoEscolher };

  useEffect(() => {
    const cv = tela.current!, c = cv.getContext("2d")!;
    const parado = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const fonte = getComputedStyle(cv).fontFamily;
    const aviao = new Path2D(AVIAO), proj = geoOrthographic().clipAngle(90).precision(0.4), caminho = geoPath(proj, c);
    let dados: Dados | null = null, w = 0, h = 0, quadro = 0, vivo = true, visto = false;
    let vista: Vista = { lon: 12, lat: 8, k: K_MIN };
    let voo: { de: Vista; para: Vista; t0: number; ms: number } | null = null, rota = { slug: props.current.sel, t0: 0, p: 1 };

    const pinta = () => {
      const { viagens, sel } = props.current, r = Math.min(w, h) * 0.47 * vista.k;
      proj.scale(r).translate([w / 2, h / 2]).rotate([-vista.lon, -vista.lat]);
      c.clearRect(0, 0, w, h);
      const desenha = (g: GeoPermissibleObjects, cor: string | null, borda?: string, esp = 1) => {
        c.beginPath(); caminho(g);
        if (cor) { c.fillStyle = cor; c.fill(); }
        if (borda) { c.strokeStyle = borda; c.lineWidth = esp; c.stroke(); }
      };
      desenha({ type: "Sphere" }, "#235A93");
      desenha(grade, null, "rgba(255,255,255,.09)");
      if (dados) { desenha(dados.mundo, "#7FA3C4"); desenha(dados.sul, "#7FA3C4", "#235A93", 0.8); desenha(dados.brasil, "#F2F6F9", "#fff", 1); }
      const frente = (p: [number, number]) => geoDistance(p, [vista.lon, vista.lat]) < 1.5;
      if (!frente(SSA)) return;
      const [sx, sy] = proj(SSA)!;
      const curva = (x: number, y: number, t: number): [number, number] => {
        const qx = (sx + x) / 2 - (y - sy) * 0.25, qy = (sy + y) / 2 + (x - sx) * 0.25, u = 1 - t;
        return [u * u * sx + 2 * u * t * qx + t * t * x, u * u * sy + 2 * u * t * qy + t * t * y];
      };
      const pontos = (x: number, y: number, ate: number, cor: string, raio: number, passo: number) => {
        const n = Math.max(2, Math.round((Math.hypot(x - sx, y - sy) * 1.08) / passo)); c.fillStyle = cor;
        for (let i = 1; i < n; i++) { const t = i / n; if (t > ate) break; const [a, b] = curva(x, y, t); c.beginPath(); c.arc(a, b, raio, 0, 7); c.fill(); }
      };
      const bola = (x: number, y: number, raio: number, cor: string) => { c.beginPath(); c.arc(x, y, raio, 0, 7); c.fillStyle = cor; c.fill(); c.strokeStyle = "#fff"; c.lineWidth = 2; c.stroke(); };
      const longe = vista.k < 1.35;
      for (const v of viagens) {
        const p = ponto(v); if (!p || v.slug === sel || !frente(p)) continue;
        const [x, y] = proj(p)!; bola(x, y, longe ? 3 : 5, v.status === "disponivel" ? CORAL : "#2864A5");
      }
      const texto = (t: string, x: number, y: number, lado: CanvasTextAlign, tam: number) => {
        c.font = `800 ${tam}px ${fonte}`; c.textAlign = lado; c.textBaseline = "middle"; c.lineJoin = "round";
        c.lineWidth = 5; c.strokeStyle = MARINHO; c.strokeText(t, x, y); c.fillStyle = "#fff"; c.fillText(t, x, y);
      };
      const alvo = viagens.find((v) => v.slug === sel), pa = alvo && ponto(alvo);
      const tam = w < 420 ? 14 : 16;
      if (alvo && pa && frente(pa)) {
        const [x, y] = proj(pa)!, dist = Math.hypot(x - sx, y - sy), t = rota.p;
        pontos(x, y, t, CORAL, 1.9, 7);
        bola(sx, sy, 6, MARINHO); bola(x, y, 8, CORAL);
        if (!longe) {
          if (dist > 34) {
          const pos = Math.min(t, 0.62), [ax, ay] = curva(x, y, pos), [bx, by] = curva(x, y, pos + 0.02), e = Math.min(42, Math.max(17, dist * 0.55)) / 58;
          c.save(); c.translate(ax, ay); c.rotate(Math.atan2(by - ay, bx - ax)); c.scale(e, e); c.lineWidth = 5 / e / 2; c.strokeStyle = "#fff"; c.lineJoin = "round"; c.stroke(aviao); c.fillStyle = CORAL; c.fill(aviao); c.restore(); }
          // Os nomes ficam em lados opostos para não se cruzarem.
          const acima = y <= sy, larg = (s: string) => { c.font = `800 ${tam}px ${fonte}`; return c.measureText(s).width / 2 + 8; };
          const cabe = (cx: number, s: string) => Math.max(larg(s), Math.min(w - larg(s), cx));
          texto(alvo.curto, cabe(x, alvo.curto), y + (acima ? -23 : 23), "center", tam);
          texto("Salvador", cabe(sx, "Salvador"), sy + (acima ? 22 : -22), "center", tam - 1);
        }
      } else bola(sx, sy, 6, MARINHO);
    };
    const passo = (agora: number) => {
      quadro = 0; let segue = false;
      if (voo) {
        const t = Math.min(1, (agora - voo.t0) / voo.ms), e = suave(t), { de, para } = voo;
        // No meio de um voo longo a câmera recua um pouco.
        const recuo = 1 - Math.sin(Math.PI * t) * Math.min(0.35, geoDistance([de.lon, de.lat], [para.lon, para.lat]) * 1.6) * (de.k > 1.5 ? 1 : 0);
        vista = { lon: de.lon + (para.lon - de.lon) * e, lat: de.lat + (para.lat - de.lat) * e, k: (de.k + (para.k - de.k) * e) * recuo };
        if (t < 1) segue = true; else { voo = null; rota.t0 = agora; segue = true; }
      }
      if (!voo && rota.p < 1) { rota.p = Math.min(1, Math.max(0, (agora - rota.t0) / 1100)); segue = segue || rota.p < 1; }
      pinta();
      if (segue && vivo) pede();
    };
    const pede = () => { if (!quadro) quadro = requestAnimationFrame(passo); };
    const vai = (para: Vista, ms: number) => {
      if (parado) { vista = para; voo = null; rota.p = 1; }
      else voo = { de: vista, para, t0: performance.now(), ms };
      pede();
    };
    api.current = {
      ir: (slug) => { const v = props.current.viagens.find((x) => x.slug === slug), p = v && ponto(v); if (!p || !visto) return pede(); rota = { slug, t0: performance.now(), p: 0 }; vai(vistaDe(p), 1100); },
      zoom: (f) => vai({ ...(voo?.para ?? vista), k: Math.max(K_MIN, Math.min(K_MAX, (voo?.para ?? vista).k * f)) }, 420),
    };

    const mede = () => { const b = cv.getBoundingClientRect(), d = Math.min(2, window.devicePixelRatio || 1); w = b.width; h = b.height; cv.width = Math.round(w * d); cv.height = Math.round(h * d); c.setTransform(d, 0, 0, d, 0, 0); pinta(); };
    const ro = new ResizeObserver(mede); ro.observe(cv);
    const chega = () => { if (!dados || !visto) return; const p = ponto(props.current.viagens.find((v) => v.slug === props.current.sel)!); rota = { slug: props.current.sel, t0: 0, p: 0 }; if (p) vai(ABERTURA, 2600); };
    const perto = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return; perto.disconnect();
      fetch("/img/globo.json").then((r) => { if (!r.ok) throw new Error(); return r.json(); }).then((d) => { if (!vivo) return; dados = d; setPronto(true); pinta(); chega(); }).catch(() => vivo && setFalhou(true));
    }, { rootMargin: "500px" });
    const naTela = new IntersectionObserver(([e]) => { if (e.isIntersecting) { naTela.disconnect(); visto = true; chega(); } }, { threshold: 0.35 });
    perto.observe(cv); naTela.observe(cv);

    // Arrastar gira; no celular, arrastar na vertical continua rolando a página (touch-action: pan-y).
    let dedo: { x: number; y: number; v: Vista; andou: boolean } | null = null;
    const achaPin = (x: number, y: number) => {
      let melhor: string | null = null, d = 24;
      for (const v of props.current.viagens) { const p = ponto(v); if (!p || geoDistance(p, [vista.lon, vista.lat]) > 1.5) continue; const q = proj(p)!, k = Math.hypot(q[0] - x, q[1] - y); if (k < d) { d = k; melhor = v.slug; } }
      return melhor;
    };
    const onde = (e: PointerEvent) => { const b = cv.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top] as const; };
    const desce = (e: PointerEvent) => { const [x, y] = onde(e); voo = null; rota.p = 1; dedo = { x, y, v: vista, andou: false }; };
    const move = (e: PointerEvent) => {
      const [x, y] = onde(e);
      if (!dedo) { cv.style.cursor = achaPin(x, y) ? "pointer" : "grab"; return; }
      const dx = x - dedo.x, dy = y - dedo.y;
      if (!dedo.andou) { if (Math.hypot(dx, dy) < 5) return; dedo.andou = true; cv.setPointerCapture(e.pointerId); cv.style.cursor = "grabbing"; }
      const g = 57.3 / (Math.min(w, h) * 0.47 * dedo.v.k);
      vista = { ...vista, lon: dedo.v.lon - dx * g, lat: Math.max(-75, Math.min(75, dedo.v.lat + dy * g)) }; pede();
    };
    const sobe = (e: PointerEvent) => { const d = dedo; dedo = null; cv.style.cursor = "grab"; if (d && !d.andou && e.type === "pointerup") { const s = achaPin(...onde(e)); if (s) { if (s === props.current.sel) api.current!.ir(s); else props.current.aoEscolher(s); } } };
    cv.addEventListener("pointerdown", desce); cv.addEventListener("pointermove", move); cv.addEventListener("pointerup", sobe); cv.addEventListener("pointercancel", sobe);
    document.fonts?.ready.then(() => vivo && pede());
    return () => { vivo = false; cancelAnimationFrame(quadro); ro.disconnect(); perto.disconnect(); naTela.disconnect(); cv.removeEventListener("pointerdown", desce); cv.removeEventListener("pointermove", move); cv.removeEventListener("pointerup", sobe); cv.removeEventListener("pointercancel", sobe); };
  }, []);
  const primeira = useRef(true);
  useEffect(() => { if (primeira.current) { primeira.current = false; return; } api.current?.ir(sel); }, [sel]);

  const atual = viagens.find((v) => v.slug === sel)!;
  return (
    <div className="globo">
      <canvas ref={tela} className="globo__tela" role="img" aria-label={`Globo com a rota de Salvador até ${atual.curto}. Use a lista de destinos para trocar.`} />
      {!pronto && !falhou && <p className="globo__nota" role="status">Abrindo o globo...</p>}
      {falhou && <p className="globo__nota" role="alert">O globo não abriu. Toque em Mapa para ver os destinos.</p>}
      <div className="globo__zoom">
        <button type="button" aria-label="Aproximar" onClick={() => api.current?.zoom(1.5)}>+</button>
        <button type="button" aria-label="Afastar" onClick={() => api.current?.zoom(1 / 1.5)}>−</button>
      </div>
    </div>
  );
}
