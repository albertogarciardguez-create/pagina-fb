// Plantilla «¿Cómo funcionan las cosas?» (Impulso Real). Todo el contenido llega por props (tema + timing);
// este archivo solo sabe dibujar: mundo (piezas + tramos con flujo), cámara, etiquetas, insignias, subtítulos.
import React, { useMemo, useState, useEffect } from 'react';
import { AbsoluteFill, Audio, staticFile, useCurrentFrame, useVideoConfig, delayRender, continueRender } from 'remotion';

const W = 1080, H = 1920, CY = 880;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = (p) => (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
const out = (p) => 1 - Math.pow(1 - p, 3);
const lerp = (a, b, p) => a + (b - a) * p;
const back = (p) => { const c = 1.9; return 1 + (c + 1) * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2); };
const hex = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, p) => { const x = hex(a), y = hex(b); return `rgb(${x.map((v, i) => Math.round(lerp(v, y[i], p))).join(',')})`; };

// ---------- fuentes
const useFuentes = () => {
  const [h] = useState(() => delayRender('fuentes'));
  useEffect(() => {
    const f = [['Bebas', 'BebasNeue-Regular.ttf', 400], ['Montserrat', 'Montserrat-ExtraBold.ttf', 800], ['Montserrat', 'Montserrat-SemiBold.ttf', 600]];
    Promise.all(f.map(([n, a, w]) => new FontFace(n, `url(${staticFile('fonts/' + a)})`, { weight: String(w) }).load().then((x) => document.fonts.add(x))))
      .then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
};

// ---------- tiempos
const makeT = (tm) => (i, s = 0, at = 0) => {
  const sc = tm.scenes[i]; const x = tm.sents[sc.sents[Math.min(s, sc.sents.length - 1)]];
  return x.start + at * (x.end - x.start);
};

// pistas animadas: [{t, dur, a}] → valor en el tiempo t (cada tramo parte del valor que había al empezar)
const pista = (ini, kfs) => {
  const k = [...kfs].sort((a, b) => a.t - b.t);
  const val = (t, n = k.length) => {
    let v = ini;
    for (let j = 0; j < n; j++) {
      const f = k[j]; if (t < f.t) break;
      const from = f.from ?? v;
      v = lerp(from, f.a, ease(clamp((t - f.t) / Math.max(0.001, f.dur))));
    }
    return v;
  };
  k.forEach((f, j) => { f.from = val(f.t, j); });
  return (t) => val(t);
};

const DEF = { tapa: 1, flujo: 0, termo: 0.45, vel: 1, vibra: 0, puerta: 0, atenua: 0, spray: 0 };

const construir = (tema, tm) => {
  const T = makeT(tm);
  const E = tema.escenas;
  // valores
  const kf = {};
  E.forEach((sc, i) => Object.entries(sc.v || {}).forEach(([key, val]) => {
    (kf[key] = kf[key] || []).push(typeof val === 'number'
      ? { t: tm.scenes[i].start - 0.15, a: val, dur: 0.7 }
      : { t: T(i, val.s || 0, val.at || 0), a: val.a, dur: val.dur || 0.6 });
  }));
  const V = {};
  Object.keys(kf).forEach((key) => { V[key] = pista(DEF[key] ?? 0, kf[key]); });
  const v = (key, t) => (V[key] ? V[key](t) : DEF[key] ?? 0);
  // cámara
  const segs = [];
  E.forEach((sc, i) => {
    const a = tm.scenes[i].start, b = tm.scenes[i].until;
    segs.push({ t: i ? a - 0.35 : 0, dur: i ? 0.95 : 0.001, to: sc.cam });
    if (sc.cam2) segs.push({ t: a + 0.6, dur: Math.max(0.5, b - a - 0.6), to: sc.cam2, lin: true });
    (sc.camSteps || []).forEach((c) => segs.push({ t: T(i, c.s, c.at), dur: c.dur || 1, to: c.cam }));
  });
  segs.sort((x, y) => x.t - y.t);
  const camAt = (t, n = segs.length) => {
    let c = E[0].cam;
    for (let j = 0; j < n; j++) {
      const s = segs[j]; if (t < s.t) break;
      const f = s.from || c; const p = clamp((t - s.t) / s.dur); const e = s.lin ? p : ease(p);
      c = { x: lerp(f.x, s.to.x, e), y: lerp(f.y, s.to.y, e), z: lerp(f.z, s.to.z, e) };
    }
    return c;
  };
  segs.forEach((s, j) => { s.from = camAt(s.t, j); });
  // foco
  const focos = [];
  E.forEach((sc, i) => {
    focos.push({ t: tm.scenes[i].start - 0.2, set: sc.foco || null });
    if (sc.focoFin) focos.push({ t: T(i, sc.focoFin.s, sc.focoFin.at), set: null });
  });
  const op1 = (set, id) => (!set || set.includes(id) ? 1 : 0.22);
  const foco = (id, t) => {
    let prev = null, cur = null, t0 = -9;
    for (const f of focos) { if (t < f.t) break; prev = cur; cur = f; t0 = f.t; }
    if (!cur) return 1;
    const p = ease(clamp((t - t0) / 0.5));
    return lerp(op1(prev && prev.set, id), op1(cur.set, id), p);
  };
  const escena = (t) => { let k = 0; tm.scenes.forEach((s, i) => { if (t >= s.start - 0.2) k = i; }); return k; };
  return { T, v, camAt, foco, escena };
};

// ---------- geometría de los tramos
const expandir = (tr) => {
  if (tr.pts) return tr.pts;
  const { x0, x1, y0, y1, paso, desde } = tr.serp; const p = desde ? [desde] : [];
  for (let k = 0, y = y0; y <= y1; k++, y += paso) { if (k % 2 === 0) { p.push([x0, y], [x1, y]); } else { p.push([x1, y], [x0, y]); } }
  return p;
};
const largo = (p) => { let L = 0; for (let i = 1; i < p.length; i++) L += Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); return L; };
const punto = (p, d) => {
  for (let i = 1; i < p.length; i++) {
    const l = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]);
    if (d <= l) { const q = d / (l || 1); return [lerp(p[i - 1][0], p[i][0], q), lerp(p[i - 1][1], p[i][1], q)]; }
    d -= l;
  }
  return p[p.length - 1];
};

// ---------- piezas
const Rect = ({ pz }) => <rect x={pz.x} y={pz.y} width={pz.w} height={pz.h} rx={pz.r || 0} fill={pz.fill || 'none'} stroke={pz.stroke || 'none'} strokeWidth={pz.sw || 0} />;

const Comida = ({ pz }) => (
  <g>
    {pz.items.map((it, i) => {
      const { x, y } = it;
      if (it.k === 'botella') return <g key={i}><rect x={x} y={y - 120} width={34} height={120} rx={10} fill="#3C8F6B" /><rect x={x + 10} y={y - 142} width={14} height={26} rx={4} fill="#2C6E52" /><rect x={x + 4} y={y - 86} width={26} height={34} fill="#E9F3EE" opacity={0.85} /></g>;
      if (it.k === 'leche') return <g key={i}><path d={`M${x} ${y} v-110 l18 -26 h40 l18 26 v110 z`} fill="#E8EEF8" /><rect x={x} y={y - 80} width={76} height={36} fill="#3FB4F5" /></g>;
      if (it.k === 'manzana') return <g key={i}><circle cx={x + 30} cy={y - 30} r={30} fill="#E0433B" /><rect x={x + 28} y={y - 72} width={5} height={16} fill="#6B4A2B" /><ellipse cx={x + 42} cy={y - 66} rx={11} ry={6} fill="#4CAF50" /></g>;
      return <g key={i}><rect x={x} y={y - 70} width={90} height={70} rx={8} fill="#F2B84B" /><rect x={x} y={y - 48} width={90} height={14} fill="#D9962B" /></g>;
    })}
  </g>
);

const Motor = ({ pz, t, vib, C }) => {
  const j = vib * 2.2; const dx = Math.sin(t * 71) * j, dy = Math.cos(t * 53) * j;
  const glow = vib;
  return (
    <g transform={`translate(${pz.x + dx} ${pz.y + dy})`}>
      <circle r={pz.r + 26} fill={C.calor} opacity={0.18 * glow} />
      <ellipse cx={0} cy={pz.r * 0.55} rx={pz.r * 1.15} ry={pz.r * 0.38} fill="#0A0F1A" />
      <path d={`M${-pz.r} ${pz.r * 0.5} v${-pz.r * 0.6} a${pz.r} ${pz.r * 0.95} 0 0 1 ${pz.r * 2} 0 v${pz.r * 0.6} z`} fill={mix('#3A4A6B', '#7A3B3B', glow)} stroke="#C9D6F2" strokeWidth={4} />
      <ellipse cx={-pz.r * 0.35} cy={-pz.r * 0.35} rx={pz.r * 0.35} ry={pz.r * 0.18} fill="#fff" opacity={0.18} />
      <rect x={-pz.r * 0.5} y={pz.r * 0.05} width={pz.r} height={pz.r * 0.18} rx={4} fill="#0A0F1A" opacity={0.5} />
    </g>
  );
};

const Termometro = ({ pz, lvl, C }) => {
  const h = pz.h, col = mix(C.frio, C.calor, clamp((lvl - 0.3) / 0.6));
  return (
    <g transform={`translate(${pz.x} ${pz.y})`}>
      <rect x={-18} y={0} width={36} height={h} rx={18} fill="#0A0F1A" stroke="#C9D6F2" strokeWidth={4} />
      <rect x={-9} y={h - h * lvl} width={18} height={h * lvl} rx={9} fill={col} />
      <circle cx={0} cy={h + 22} r={32} fill={col} stroke="#C9D6F2" strokeWidth={4} />
      {[0.2, 0.4, 0.6, 0.8].map((q) => <line key={q} x1={22} x2={40} y1={h * q} y2={h * q} stroke="#7F8DAA" strokeWidth={3} />)}
      <text x={0} y={h + 100} textAnchor="middle" fontFamily="Bebas" fontSize={48} fill="#7F8DAA" letterSpacing={3}>{pz.t}</text>
    </g>
  );
};

const Tapa = ({ pz, val, t }) => {
  if (val <= 0.001) return null;
  const y = pz.y + pz.h * (1 - val);
  return (
    <g>
      <clipPath id="cortina"><rect x={pz.x - 10} y={y} width={pz.w + 20} height={pz.h + 20} /></clipPath>
      <g clipPath="url(#cortina)">
        <rect x={pz.x} y={pz.y} width={pz.w} height={pz.h} rx={30} fill="#DDE5F3" />
        <rect x={pz.x} y={pz.y} width={pz.w} height={pz.h} rx={30} fill="url(#brillo)" />
        <line x1={pz.x + 4} x2={pz.x + pz.w - 4} y1={pz.y + 250} y2={pz.y + 250} stroke="#A8B4CB" strokeWidth={6} />
        <rect x={pz.x + 36} y={pz.y + 90} width={16} height={120} rx={8} fill="#A8B4CB" />
        <rect x={pz.x + 36} y={pz.y + 300} width={16} height={200} rx={8} fill="#A8B4CB" />
      </g>
      {val < 0.999 && <g><rect x={pz.x - 30} y={y - 4} width={pz.w + 60} height={8} fill="#8FE3FF" /><rect x={pz.x - 30} y={y - 30} width={pz.w + 60} height={30} fill="#8FE3FF" opacity={0.18} /></g>}
    </g>
  );
};

const Ondas = ({ pz, val, t, C }) => {
  if (val <= 0.01) return null;
  const col = C[pz.col] || pz.col;
  return (
    <g opacity={val}>
      {pz.lista.map(([a, b], i) => {
        const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L, nx = -uy, ny = ux;
        let d = '';
        for (let k = 0; k <= 40; k++) { const q = k / 40, w = Math.sin(q * Math.PI * 4 - t * 6 + i) * 14 * Math.sin(q * Math.PI); d += `${k ? 'L' : 'M'}${a[0] + dx * q + nx * w} ${a[1] + dy * q + ny * w}`; }
        const hx = b[0], hy = b[1];
        return (
          <g key={i}>
            <path d={d} fill="none" stroke={col} strokeWidth={10} strokeLinecap="round" strokeDasharray="26 18" strokeDashoffset={-t * 90} opacity={0.9} />
            <path d={`M${hx + ux * 14} ${hy + uy * 14} L${hx - ux * 26 + nx * 20} ${hy - uy * 26 + ny * 20} L${hx - ux * 26 - nx * 20} ${hy - uy * 26 - ny * 20} Z`} fill={col} />
          </g>
        );
      })}
    </g>
  );
};

const Spray = ({ at, val, t, C }) => {
  if (val <= 0.01) return null;
  const pts = [];
  for (let k = 0; k < 26; k++) {
    const ph = ((t * 1.3 + k / 26) % 1); const ang = Math.PI + (((k * 37) % 17) / 17 - 0.5) * 0.9;
    pts.push(<circle key={k} cx={at[0] + Math.cos(ang) * ph * 120} cy={at[1] + Math.sin(ang) * ph * 60 + ph * 20} r={3 + ph * 7} fill={C.frio} opacity={val * (1 - ph) * 0.8} />);
  }
  return <g>{pts}</g>;
};

// ---------- overlays
const Rico = ({ t, C, style }) => (
  <span style={style}>{t.split('\n').map((l, i) => <div key={i}>{l.split(/(<em>.*?<\/em>)/).map((p, j) => p.startsWith('<em>') ? <span key={j} style={{ color: C.acento }}>{p.slice(4, -5)}</span> : p)}</div>)}</span>
);

const Icono = ({ k, c }) => {
  const s = { width: 44, height: 44 };
  if (k === 'sube' || k === 'baja') return <svg {...s} viewBox="0 0 44 44"><path d={k === 'sube' ? 'M22 6 L36 22 H27 V38 H17 V22 H8 Z' : 'M22 38 L36 22 H27 V6 H17 V22 H8 Z'} fill={c} /></svg>;
  if (k === 'calor') return <svg {...s} viewBox="0 0 44 44"><path d="M22 4 C30 14 34 20 34 28 A12 12 0 0 1 10 28 C10 22 14 18 16 14 C18 20 20 22 22 22 C22 16 20 10 22 4 Z" fill={c} /></svg>;
  if (k === 'frio') return <svg {...s} viewBox="0 0 44 44">{[0, 60, 120].map((a) => <line key={a} x1={22} y1={4} x2={22} y2={40} stroke={c} strokeWidth={5} strokeLinecap="round" transform={`rotate(${a} 22 22)`} />)}</svg>;
  if (k === 'ciclo') return <svg {...s} viewBox="0 0 44 44"><path d="M36 22 A14 14 0 1 1 30 10" fill="none" stroke={c} strokeWidth={5} strokeLinecap="round" /><path d="M24 4 L34 10 L26 18 Z" fill={c} /></svg>;
  return null;
};

const Subtitulos = ({ tm, t, C, claves }) => {
  const chunks = useMemo(() => {
    const out = [];
    tm.sents.forEach((s) => {
      let cur = [];
      s.words.forEach((w, i) => {
        cur.push(w);
        const len = cur.map((x) => x.w).join(' ').length;
        const corte = /[,.:;?!]$/.test(w.w) || cur.length >= 3 || len > 15;
        if (corte || i === s.words.length - 1) { out.push({ w: cur, s: cur[0].s, e: cur[cur.length - 1].e }); cur = []; }
      });
    });
    out.forEach((c, i) => { c.hasta = i < out.length - 1 ? Math.min(out[i + 1].s, c.e + 0.6) : c.e + 0.8; });
    return out;
  }, [tm]);
  const c = chunks.find((x) => t >= x.s - 0.05 && t < x.hasta);
  if (!c) return null;
  const p = clamp((t - c.s + 0.05) / 0.16);
  const tipo = (w) => { const l = w.toLowerCase(); for (const k of ['calor', 'frio', 'acento']) if ((claves[k] || []).includes(l)) return k; return null; };
  return (
    <div style={{ position: 'absolute', top: 1380, left: 40, right: 40, display: 'flex', justifyContent: 'center', flexWrap: 'wrap', gap: '6px 22px', transform: `scale(${0.82 + 0.18 * back(p)})` }}>
      {c.w.map((w, i) => {
        const on = t >= w.s && t < w.e + 0.05; const k = tipo(w.w);
        return (
          <span key={i} style={{ fontFamily: 'Montserrat', fontWeight: 800, fontSize: 86, textTransform: 'uppercase', lineHeight: 1.12, padding: '2px 16px', borderRadius: 18,
            color: on ? '#fff' : k ? C[k === 'frio' ? 'frio' : k] : '#fff', background: on ? C.acento : 'transparent',
            textShadow: on ? 'none' : '0 6px 0 rgba(0,0,0,.55), 0 0 24px rgba(0,0,0,.6)', transform: on ? 'scale(1.06)' : 'none' }}>{w.w}</span>
        );
      })}
    </div>
  );
};

export const Video = ({ tema, timing }) => {
  useFuentes();
  const frame = useCurrentFrame(); const { fps } = useVideoConfig();
  const t = frame / fps;
  const C = tema.tema;
  const M = useMemo(() => construir(tema, timing), [tema, timing]);
  const tramos = useMemo(() => {
    let prev = null;
    return tema.mundo.tramos.map((tr) => { let p = expandir(tr); if (prev) p = [prev, ...p]; prev = p[p.length - 1]; return { ...tr, p, L: largo(p) }; });
  }, [tema]);
  const Ltot = tramos.reduce((a, x) => a + x.L, 0);
  // fase del flujo (integral de la velocidad)
  const fases = useMemo(() => {
    const n = Math.ceil(timing.total * fps) + 2; const f = new Float64Array(n);
    for (let i = 1; i < n; i++) f[i] = f[i - 1] + M.v('vel', i / fps) / fps;
    return f;
  }, [M, timing, fps]);
  const fase = fases[Math.min(frame, fases.length - 1)] * 150;

  const i = M.escena(t); const sc = tema.escenas[i]; const sT = timing.scenes[i];
  const cam = M.camAt(t);
  const scr = (p) => [540 + (p[0] - cam.x) * cam.z, CY + (p[1] - cam.y) * cam.z];
  const vib = M.v('vibra', t), flujo = M.v('flujo', t), aten = M.v('atenua', t);
  const piezas = tema.mundo.piezas;
  const puerta = M.v('puerta', t);
  const valv = piezas.find((x) => x.k === 'valvula');

  const mundo = (
    <g transform={`translate(${540 - cam.x * cam.z} ${CY - cam.y * cam.z}) scale(${cam.z})`}>
      {piezas.map((pz) => {
        const o = M.foco(pz.id, t);
        let el = null;
        if (pz.k === 'rect') el = <Rect pz={pz} />;
        else if (pz.k === 'linea') el = <polyline points={pz.pts.map((q) => q.join(',')).join(' ')} fill="none" stroke={pz.col} strokeWidth={pz.w} strokeLinecap="round" />;
        else if (pz.k === 'comida') el = <Comida pz={pz} />;
        else if (pz.k === 'termometro') el = <Termometro pz={pz} lvl={M.v('termo', t)} C={C} />;
        else return null;
        return <g key={pz.id} opacity={o}>{el}</g>;
      })}
      {/* tubos */}
      {tramos.map((tr) => {
        const o = M.foco(tr.id, t); const c0 = C[tr.c[0]] || tr.c[0], c1 = C[tr.c[1]] || tr.c[1];
        const n = Math.max(2, Math.round(tr.L / 14)); const seg = [];
        for (let k = 0; k < n; k++) { const a = punto(tr.p, (k / n) * tr.L), b = punto(tr.p, ((k + 1) / n) * tr.L); seg.push(<line key={k} x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={mix(c0, c1, k / n)} strokeWidth={tr.w} strokeLinecap="round" />); }
        return (
          <g key={tr.id} opacity={o}>
            <polyline points={tr.p.map((q) => q.join(',')).join(' ')} fill="none" stroke="#070B14" strokeWidth={tr.w + 8} strokeLinejoin="round" strokeLinecap="round" />
            <g opacity={0.35 + 0.45 * Math.max(flujo, 0.3)}>{seg}</g>
          </g>
        );
      })}
      {/* partículas del refrigerante */}
      {flujo > 0.01 && (() => {
        const out = []; const paso = 34; const N = Math.floor(Ltot / paso);
        for (let k = 0; k < N; k++) {
          let d = (k * paso + fase) % Ltot; let tr = tramos[0];
          for (const x of tramos) { if (d <= x.L) { tr = x; break; } d -= x.L; }
          const q = d / tr.L; const p = punto(tr.p, d); const col = mix(C[tr.c[0]] || tr.c[0], C[tr.c[1]] || tr.c[1], q);
          out.push(<circle key={k} cx={p[0]} cy={p[1]} r={tr.w * 0.42 + 1.5} fill="#fff" opacity={flujo * M.foco(tr.id, t)} />);
          out.push(<circle key={'g' + k} cx={p[0]} cy={p[1]} r={tr.w * 0.95 + 3} fill={col} opacity={0.35 * flujo * M.foco(tr.id, t)} />);
        }
        return <g>{out}</g>;
      })()}
      {piezas.map((pz) => {
        const o = M.foco(pz.id, t);
        if (pz.k === 'motor') return <g key={pz.id} opacity={o}><Motor pz={pz} t={t} vib={vib} C={C} /></g>;
        if (pz.k === 'valvula') return <g key={pz.id} opacity={o}><path d={`M${pz.x - 22} ${pz.y} L${pz.x} ${pz.y - 18} L${pz.x + 22} ${pz.y} L${pz.x} ${pz.y + 18} Z`} fill={C.frio} stroke="#EAF1FF" strokeWidth={3} /><Spray at={[pz.x - 24, pz.y]} val={M.v('spray', t)} t={t} C={C} /></g>;
        if (pz.k === 'puerta') return <g key={pz.id} transform={`translate(${-100 * puerta} 0) rotate(${-10 * puerta} ${pz.x} ${pz.y + pz.h})`}><rect x={pz.x} y={pz.y} width={pz.w} height={pz.h} rx={12} fill="#C9D6F2" /><rect x={pz.x + 6} y={pz.y + 10} width={pz.w - 12} height={pz.h - 20} rx={8} fill="#A8B4CB" /></g>;
        if (pz.k === 'ondas') return <g key={pz.id} opacity={o}><Ondas pz={pz} val={M.v(pz.id, t)} t={t} C={C} /></g>;
        if (pz.k === 'tapa') return <Tapa key={pz.id} pz={pz} val={M.v('tapa', t)} t={t} />;
        return null;
      })}
    </g>
  );

  // etiquetas con línea guía (en pantalla, ancladas al mundo)
  const etiquetas = (sc.etiquetas || []).map((e, k) => {
    const a = M.T(i, e.s || 0, e.at || 0); if (t < a) return null;
    const p = out(clamp((t - a) / 0.45)); const zE = e.hasta ? M.T(i, e.hasta[0], e.hasta[1]) : sT.until; if (t > zE + 0.3) return null; const fade = clamp((zE - t) / 0.3 + 1) * clamp((sT.until - t) / 0.3);
    const [x, y] = scr(e.p); const izq = e.lado === 'izq'; const col = C[e.col] || C.acento;
    const lx = izq ? x - 150 : x + 150, ly = y - 110;
    return (
      <React.Fragment key={k}>
        <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0, opacity: fade }}>
          <circle cx={x} cy={y} r={14 + 10 * Math.abs(Math.sin(t * 4))} fill="none" stroke={col} strokeWidth={4} opacity={0.8} />
          <circle cx={x} cy={y} r={9} fill={col} />
          <polyline points={`${x},${y} ${lerp(x, lx, p)},${lerp(y, ly, p)}`} stroke={col} strokeWidth={5} fill="none" />
        </svg>
        <div style={{ position: 'absolute', top: ly - 64, left: izq ? undefined : lx, right: izq ? W - lx : undefined, opacity: fade * p, transform: `scale(${0.7 + 0.3 * back(p)})`, transformOrigin: izq ? 'right bottom' : 'left bottom',
          background: 'rgba(10,15,26,.92)', border: `4px solid ${col}`, borderRadius: 22, padding: '10px 24px 12px', whiteSpace: 'nowrap' }}>
          <div style={{ fontFamily: 'Bebas', fontSize: 64, color: col, letterSpacing: 2, lineHeight: 1 }}>{e.t}</div>
          {e.sub && <div style={{ fontFamily: 'Montserrat', fontWeight: 600, fontSize: 30, color: C.tinta, marginTop: 2 }}>{e.sub}</div>}
        </div>
      </React.Fragment>
    );
  });

  const insignias = (sc.insignias || []).map((b, k) => {
    const a = M.T(i, b.s || 0, b.at || 0); if (t < a) return null;
    const p = clamp((t - a) / 0.35); const fade = clamp((sT.until - t) / 0.3); const col = C[b.col] || C.acento;
    return (
      <div key={k} style={{ display: 'flex', alignItems: 'center', gap: 12, background: col, color: '#0A0F1A', borderRadius: 50, padding: '10px 30px 10px 20px', opacity: fade,
        transform: `translateY(${(1 - out(p)) * 40}px) scale(${0.6 + 0.4 * back(p)})`, fontFamily: 'Bebas', fontSize: 56, letterSpacing: 2, boxShadow: '0 10px 30px rgba(0,0,0,.45)' }}>
        {b.icono && <Icono k={b.icono} c="#0A0F1A" />}{b.t}
      </div>
    );
  });

  let big = null;
  if (sc.big) {
    const a = i === 0 ? 0 : M.T(i, sc.big.s || 0, sc.big.at || 0); const z = sc.big.hasta ? M.T(i, sc.big.hasta[0], sc.big.hasta[1]) : sT.until;
    const p = i === 0 ? 1 : clamp((t - a) / 0.4), f = clamp((z - t) / 0.3);
    if (t >= a && t < z + 0.3) big = (
      <div style={{ position: 'absolute', top: sc.big.y || 360, left: 0, right: 0, textAlign: 'center', opacity: f, transform: `scale(${0.5 + 0.5 * back(p)})` }}>
        <Rico t={sc.big.t} C={C} style={{ fontFamily: 'Bebas', fontSize: 178, lineHeight: 0.92, color: C.tinta, letterSpacing: 3, textShadow: '0 10px 0 rgba(0,0,0,.5)' }} />
      </div>
    );
  }

  let pregunta = null;
  if (sc.pregunta) {
    const a = M.T(i, sc.pregunta.s || 0, sc.pregunta.at || 0); const p = clamp((t - a) / 0.5);
    if (t >= a) pregunta = (
      <div style={{ position: 'absolute', top: 470, left: 80, right: 80, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 34, transform: `scale(${0.6 + 0.4 * back(p)})`, opacity: p }}>
        <Rico t={sc.pregunta.q} C={C} style={{ fontFamily: 'Bebas', fontSize: 190, lineHeight: 0.9, color: C.tinta, textAlign: 'center', textShadow: '0 10px 0 rgba(0,0,0,.5)' }} />
        {sc.pregunta.opts.map((o, k) => {
          const q = clamp((t - a - 0.3 - k * 0.2) / 0.4);
          return <div key={k} style={{ width: 760, display: 'flex', alignItems: 'center', gap: 24, background: 'rgba(10,15,26,.92)', border: `5px solid ${k ? C.frio : C.acento}`, borderRadius: 30, padding: '18px 30px', opacity: q, transform: `translateX(${(1 - out(q)) * (k ? 200 : -200)}px)` }}>
            <div style={{ width: 76, height: 76, borderRadius: 40, background: k ? C.frio : C.acento, color: '#0A0F1A', fontFamily: 'Bebas', fontSize: 60, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{k ? 'B' : 'A'}</div>
            <div style={{ fontFamily: 'Montserrat', fontWeight: 800, fontSize: 50, color: C.tinta }}>{o}</div>
          </div>;
        })}
        <div style={{ fontFamily: 'Montserrat', fontWeight: 600, fontSize: 38, color: C.tenue, opacity: clamp((t - a - 0.9) / 0.4) }}>Te leo en los comentarios</div>
      </div>
    );
  }

  const chipP = clamp((t - sT.start + 0.2) / 0.4);
  const fin = t > timing.scenes[timing.scenes.length - 1].start;

  return (
    <AbsoluteFill style={{ background: `radial-gradient(120% 80% at 50% 45%, ${C.fondo2} 0%, ${C.fondo} 70%)`, overflow: 'hidden' }}>
      <svg width={W} height={H} style={{ position: 'absolute' }}>
        <defs>
          <linearGradient id="brillo" x1="0" x2="1"><stop offset="0" stopColor="#fff" stopOpacity="0.35" /><stop offset="0.5" stopColor="#fff" stopOpacity="0" /><stop offset="1" stopColor="#000" stopOpacity="0.12" /></linearGradient>
          <pattern id="cuad" width={60} height={60} patternUnits="userSpaceOnUse"><path d="M60 0 H0 V60" fill="none" stroke={C.linea} strokeWidth={1.5} opacity={0.45} /></pattern>
        </defs>
        <rect width={W} height={H} fill="url(#cuad)" transform={`translate(${(-cam.x * cam.z) % 60} ${(-cam.y * cam.z) % 60})`} />
        <g opacity={1 - aten}>{mundo}</g>
      </svg>
      {/* cabecera */}
      <div style={{ position: 'absolute', top: 120, left: 0, right: 0, textAlign: 'center', fontFamily: 'Montserrat', fontWeight: 800, fontSize: 34, letterSpacing: 6, color: C.tenue }}>{tema.serie}</div>
      {sc.chip && !fin && (
        <div style={{ position: 'absolute', top: 178, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: chipP, transform: `translateY(${(1 - out(chipP)) * -30}px)` }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: 18, background: 'rgba(10,15,26,.9)', border: `4px solid ${C[sc.chip.col] || C.acento}`, borderRadius: 50, padding: '8px 30px 8px 10px' }}>
            <span style={{ background: C[sc.chip.col] || C.acento, color: '#0A0F1A', borderRadius: 40, padding: '4px 22px', fontFamily: 'Bebas', fontSize: 52, letterSpacing: 2 }}>{sc.chip.n}</span>
            <span style={{ fontFamily: 'Bebas', fontSize: 60, color: C.tinta, letterSpacing: 2 }}>{sc.chip.t}</span>
          </div>
        </div>
      )}
      {etiquetas}
      <div style={{ position: 'absolute', top: 1230, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 18 }}>{insignias}</div>
      {big}
      {pregunta}
      <Subtitulos tm={timing} t={t} C={C} claves={tema.claves || {}} />
      <div style={{ position: 'absolute', bottom: 80, left: 0, right: 0, textAlign: 'center', fontFamily: 'Bebas', fontSize: 44, letterSpacing: 8, color: C.tenue, opacity: 0.7 }}>{tema.marca}</div>
      <div style={{ position: 'absolute', top: 0, left: 0, height: 12, width: `${(t / timing.total) * 100}%`, background: C.acento }} />
      <Audio src={staticFile(`${tema.id}/voz.wav`)} />
      <Audio src={staticFile(`${tema.id}/fondo.wav`)} />
    </AbsoluteFill>
  );
};
