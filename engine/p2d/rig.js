// ============================================================================
// p2d/rig.js — personajes humanos 2D articulados (Impulso Real y Señor Fútbol)
// Cada personaje se dibuja por capas (pierna lejana, brazo lejano, torso, pierna
// cercana, brazo cercano, cabeza) con articulaciones (hombro, codo, cadera, rodilla,
// cuello) para animarlo por código. Vistas: frente (v=0), lado (v=1, con dir ±1)
// y espalda. Caras con ojos, párpados, cejas, boca, mejillas y barba.
// Todo es vectorial y original (licencia del proyecto). Ver p2d/LEEME.md.
// ============================================================================
(function () {
const P2 = window.P2 = window.P2 || {};
const cl = (x, a, b) => Math.max(a, Math.min(b, x));
const lerp = (a, b, p) => a + (b - a) * p;
const ease = p => { p = cl(p, 0, 1); return 0.5 - 0.5 * Math.cos(Math.PI * p); };
P2.cl = cl; P2.lerp = lerp; P2.ease = ease;
const shade = (hex, k) => { const n = parseInt(hex.slice(1), 16); let r = n >> 16, gg = (n >> 8) & 255, b = n & 255;
  const f = v => Math.round(cl(k < 0 ? v * (1 + k) : v + (255 - v) * k, 0, 255)); return `rgb(${f(r)},${f(gg)},${f(b)})`; };
P2.shade = shade;

// ---------- medidas (esc = 1 → ~560 px de alto) ----------
const M = { L1: 118, L2: 112, pie: 16, torso: 150, cuello: 20, r: 70, sw: 56, hw: 32, A1: 94, A2: 86, mano: 15,
  gMuslo: 42, gPierna: 34, gBrazo: 30, gAnte: 26 };
P2.M = M;

// ---------- biblioteca de personajes (originales) ----------
P2.PERSONAJES = {
  // Impulso Real
  daniel:  { nombre: 'Daniel', piel: '#E9B48C', pelo: { c: '#2B1D16', e: 'peinado' }, ropa: { t: 'sudadera', c: '#3B4A63', c2: '#FF6A3D' }, pantalon: { c: '#2A2D35' }, zapatos: '#E8E4DC', barba: 0 },
  sofia:   { nombre: 'Sofía', piel: '#C98E64', pelo: { c: '#1E1412', e: 'largo' }, ropa: { t: 'camisa', c: '#E9E3D8', c2: '#FF6A3D' }, pantalon: { c: '#33405A' }, zapatos: '#2A2A2E', mujer: true },
  ernesto: { nombre: 'Don Ernesto', piel: '#D9A07A', pelo: { c: '#D8D4CC', e: 'calvo' }, ropa: { t: 'saco', c: '#5A4636', c2: '#E9E3D8' }, pantalon: { c: '#3A332C' }, zapatos: '#3A2A20', barba: 0.7, barbaC: '#D8D4CC', lentes: true },
  lucia:   { nombre: 'Lucía', piel: '#F0C3A0', pelo: { c: '#7A3B1E', e: 'coleta' }, ropa: { t: 'playera', c: '#FF6A3D', c2: '#FFFFFF' }, pantalon: { c: '#2A2D35' }, zapatos: '#FFFFFF', mujer: true },
  marco:   { nombre: 'Marco (jefe)', piel: '#B97E58', pelo: { c: '#121212', e: 'corto' }, ropa: { t: 'saco', c: '#1E2433', c2: '#FFFFFF', corbata: '#B3261E' }, pantalon: { c: '#1E2433' }, zapatos: '#121212', barba: 0.35 },
  ana:     { nombre: 'Ana', piel: '#8A5A3C', pelo: { c: '#120C0A', e: 'rizado' }, ropa: { t: 'camisa', c: '#2F6F73', c2: '#E9E3D8' }, pantalon: { c: '#E9E3D8' }, zapatos: '#2A2A2E', mujer: true },
  nino:    { nombre: 'Mateo (niño)', piel: '#E9B48C', pelo: { c: '#3A2418', e: 'corto' }, ropa: { t: 'playera', c: '#3BA9FF', c2: '#FFFFFF' }, pantalon: { c: '#2A2D35', corto: true }, zapatos: '#FF6A3D', nino: true },
  // Señor Fútbol
  jugador:   { nombre: 'Jugador', piel: '#C98E64', pelo: { c: '#1A1210', e: 'peinado' }, ropa: { t: 'jersey', c: '#F4F4F0', c2: '#121212', num: 9 }, pantalon: { c: '#121212', corto: true }, medias: '#F4F4F0', zapatos: '#B5E12F' },
  portero:   { nombre: 'Portero', piel: '#E2A77E', pelo: { c: '#2B1D16', e: 'rapado' }, ropa: { t: 'portero', c: '#B5E12F', c2: '#121212', num: 1 }, pantalon: { c: '#121212', corto: true }, medias: '#B5E12F', zapatos: '#121212', guantes: '#F4F4F0', barba: 0.5 },
  entrenador:{ nombre: 'Entrenador', piel: '#D9A07A', pelo: { c: '#5A5550', e: 'corto' }, ropa: { t: 'sudadera', c: '#121212', c2: '#B5E12F' }, pantalon: { c: '#121212' }, zapatos: '#121212', barba: 0.6, barbaC: '#5A5550' },
  arbitro:   { nombre: 'Árbitro', piel: '#B97E58', pelo: { c: '#121212', e: 'rapado' }, ropa: { t: 'jersey', c: '#F2C14E', c2: '#121212' }, pantalon: { c: '#121212', corto: true }, medias: '#121212', zapatos: '#121212' },
  aficionado:{ nombre: 'Aficionado', piel: '#C98E64', pelo: { c: '#1A1210', e: 'rizado' }, ropa: { t: 'jersey', c: '#B5E12F', c2: '#121212', num: 10 }, pantalon: { c: '#33405A' }, zapatos: '#E8E4DC', barba: 0.4 },
  periodista:{ nombre: 'Periodista', piel: '#F0C3A0', pelo: { c: '#3A2418', e: 'largo' }, ropa: { t: 'saco', c: '#7A2E3A', c2: '#E9E3D8' }, pantalon: { c: '#1E2433' }, zapatos: '#1E1412', mujer: true },
  suplente:  { nombre: 'Suplente', piel: '#8A5A3C', pelo: { c: '#120C0A', e: 'rapado' }, ropa: { t: 'pechera', c: '#FF6A3D', c2: '#F4F4F0', num: 18 }, pantalon: { c: '#121212', corto: true }, medias: '#F4F4F0', zapatos: '#121212' },
  rival:     { nombre: 'Delantero rival', piel: '#9A6644', pelo: { c: '#121212', e: 'peinado' }, ropa: { t: 'jersey', c: '#C8102E', c2: '#F4F4F0', num: 7 }, pantalon: { c: '#F4F4F0', corto: true }, medias: '#C8102E', zapatos: '#F4F4F0' },
};

// ---------- expresiones ----------
// cA: ceja interior arriba(+)/abajo(-) · cY: altura de cejas · oA: apertura de ojos · boca · rub: rubor
P2.CARAS = {
  neutral:     { cA: 0, cY: 0, oA: 1, boca: 'neutra' },
  feliz:       { cA: 0.1, cY: 0.25, oA: 0.9, boca: 'sonrisa', rub: 0.35 },
  muyfeliz:    { cA: 0.15, cY: 0.45, oA: 0.8, boca: 'grande', rub: 0.45 },
  triste:      { cA: 0.6, cY: 0.05, oA: 0.72, boca: 'triste' },
  sorpresa:    { cA: 0.15, cY: 0.95, oA: 1.25, boca: 'o' },
  preocupado:  { cA: 0.6, cY: 0.35, oA: 1.0, boca: 'mueca' },
  frustrado:   { cA: -0.5, cY: -0.2, oA: 0.8, boca: 'dientes' },
  enojado:     { cA: -0.7, cY: -0.3, oA: 0.9, boca: 'grito' },
  determinado: { cA: -0.35, cY: -0.12, oA: 0.92, boca: 'firme' },
  cansado:     { cA: 0.25, cY: -0.1, oA: 0.42, boca: 'neutra' },
  concentrado: { cA: -0.25, cY: -0.08, oA: 0.78, boca: 'linea' },
  dormido:     { cA: 0.1, cY: -0.05, oA: 0, boca: 'neutra' },
  asustado:    { cA: 0.7, cY: 0.85, oA: 1.2, boca: 'o' },
  grito:       { cA: -0.4, cY: 0.2, oA: 0.95, boca: 'grito' },
};
const mixCara = (a, b, k) => ({ cA: lerp(a.cA, b.cA, k), cY: lerp(a.cY, b.cY, k), oA: lerp(a.oA, b.oA, k), boca: k < 0.5 ? a.boca : b.boca, rub: lerp(a.rub || 0, b.rub || 0, k) });
P2.mixCara = mixCara;

// ---------- poses (ángulos desde "hacia abajo"; + = hacia afuera en vista frontal, hacia adelante en vista lateral) ----------
// ai/ad: brazo izquierdo/derecho [hombro, codo] · pi/pd: pierna [cadera, rodilla] · lean: torso · hd: cabeza · hy: baja la cadera · fs: muslo en escorzo (sentado de frente)
const Z = { lean: 0, hd: 0, hy: 0, rot: 0, fs: 1, ai: [0.12, 0.08], ad: [0.12, 0.08], pi: [0.03, 0], pd: [0.03, 0] };
P2.POSES = {
  pie: Z,
  relajado: { ...Z, ai: [0.08, 0.15], ad: [0.08, 0.15] },
  brazos_cruzados: { ...Z, ai: [0.3, -2.55], ad: [0.32, -2.65] },
  manos_cadera: { ...Z, ai: [0.55, -1.9], ad: [0.55, -1.9] },
  telefono: { ...Z, hd: 0.12, ai: [0.1, 0.1], ad: [-0.32, -2.5] },
  telefono2: { ...Z, hd: 0.15, ai: [-0.1, -2.0], ad: [-0.15, -2.15] },
  auricular: { ...Z, ai: [0.08, 0.15], ad: [0.55, 2.78] },  // teléfono de disco al oído, de frente (obj: 'auricular'; 15 dic 2026)
  saludar: { ...Z, ad: [2.5, 0.5] },
  senalar: { ...Z, ad: [1.45, 0.05] },
  manos_cabeza: { ...Z, ai: [2.35, 1.95], ad: [2.35, 1.95] },
  puno: { ...Z, ad: [0.35, 2.35] },
  celebrar: { ...Z, ai: [2.75, 0.2], ad: [2.75, 0.2] },
  encoger: { ...Z, ai: [0.6, -1.5], ad: [0.6, -1.5], hd: 0.05 },
  pensar: { ...Z, ai: [0.25, -2.2], ad: [-0.05, -2.55], hd: -0.05 },
  // vista lateral
  sentado: { ...Z, hy: -118, pi: [1.5, -1.5], pd: [1.45, -1.45], ai: [0.55, -0.9], ad: [0.5, -0.85] },
  sentado_frente: { ...Z, hy: -100, fs: 0.3, pi: [0.12, 0], pd: [0.12, 0], ai: [0.25, -0.6], ad: [0.25, -0.6] },
  sentado_telefono: { ...Z, hy: -100, fs: 0.3, hd: 0.15, pi: [0.12, 0], pd: [0.12, 0], ai: [0.2, -0.9], ad: [-0.1, -2.1] },
  sentado_encorvado: { ...Z, hy: -118, lean: 0.35, hd: 0.25, pi: [1.5, -1.5], pd: [1.45, -1.45], ai: [0.9, -1.2], ad: [0.85, -1.1] },
  sentado_borde: { ...Z, hy: -75, pi: [1.2, -1.2], pd: [1.15, -1.15], ai: [0.5, -0.7], ad: [0.45, -0.7] },
  sentado_borde_tel: { ...Z, hy: -75, lean: 0.1, hd: 0.28, pi: [1.2, -1.2], pd: [1.15, -1.15], ai: [0.6, -0.9], ad: [0.5, 1.9] },
  pie_tel: { ...Z, lean: 0.05, hd: 0.28, ai: [0.1, 0.1], ad: [0.5, 1.9] },
  escribir: { ...Z, hy: -118, lean: 0.12, pi: [1.5, -1.5], pd: [1.45, -1.45], ai: [0.95, 0.55], ad: [0.9, 0.6] },
  agachado: { ...Z, hy: -150, lean: 0.55, hd: 0.15, pi: [1.95, -2.55], pd: [1.7, -2.3], ai: [0.7, 0.15], ad: [0.8, 0.1] },
  acostado: { ...Z, rot: -1.5708, ai: [0.25, 0.3], ad: [0.25, 0.3] },
  // fútbol
  portero_listo: { ...Z, hy: -34, pi: [0.38, -0.32], pd: [0.38, -0.32], ai: [0.95, 0.35], ad: [0.95, 0.35] },
  lanzarse_izq: { ...Z, rot: 1.15, hy: -40, ai: [2.9, 0.1], ad: [2.6, 0.2], pi: [0.15, -0.2], pd: [0.45, -0.6] },
  lanzarse_der: { ...Z, rot: -1.15, hy: -40, ai: [2.6, 0.2], ad: [2.9, 0.1], pi: [0.45, -0.6], pd: [0.15, -0.2] },
  carrera_tiro: { ...Z, lean: 0.18, ai: [0.8, -0.6], ad: [-0.6, -0.9], pi: [-0.55, -0.4], pd: [0.25, -0.15] },
  patear: { ...Z, lean: -0.12, ai: [1.4, 0.2], ad: [-0.6, -0.5], pi: [0.1, 0], pd: [1.25, 0.05] },
  // comedia amateur (SF 3.0, 15 dic 2026): vista lateral; hy baja la cadera hasta el piso
  chilena: { ...Z, rot: -1.75, ai: [2.3, 0.3], ad: [2.7, 0.2], pi: [0.75, -1.5], pd: [1.7, -0.1] },
  tirado: { ...Z, rot: -1.5, hy: -196, ai: [2.2, 0.4], ad: [1.9, 0.3], pi: [0.35, -0.55], pd: [0.15, -0.2] },
  sentado_piso: { ...Z, hy: -205, lean: -0.12, pi: [1.35, 0.05], pd: [1.6, -0.5], ai: [-0.5, -0.2], ad: [2.0, 0.35] },
  reclamar: { ...Z, ai: [1.35, 0.5], ad: [1.35, 0.5], hd: -0.05 },
  jarras: { ...Z, ai: [0.82, -1.62], ad: [0.82, -1.62] },
  anotar: { ...Z, ai: [0.35, -1.75], ad: [0.3, -1.85], hd: 0.12 },
  microfono: { ...Z, ai: [0.1, 0.1], ad: [1.35, 0.35] },
  asar: { ...Z, ai: [0.1, 0.15], ad: [0.75, 0.55], hd: 0.06 },
  apoyo_frente: { ...Z, hy: -18, ai: [0.85, 0.3], ad: [0.55, -0.4], pi: [0.18, -0.15], pd: [-0.05, -0.55] },
};
const mixP = (a, b, k) => { const o = {}; for (const n in Z) { const x = a[n] !== undefined ? a[n] : Z[n], y = b[n] !== undefined ? b[n] : Z[n];
  o[n] = Array.isArray(x) ? [lerp(x[0], y[0], k), lerp(x[1], y[1], k)] : lerp(x, y, k); } return o; };
P2.mixP = mixP;
// ciclos
P2.caminar = (ph, A = 1) => { const s = Math.sin(ph), c = Math.cos(ph);
  return { ...Z, lean: 0.05 * A, hy: -6 * Math.abs(c) * A, pi: [0.5 * s * A, -Math.max(0, 0.9 * Math.sin(ph + 1.1)) * A], pd: [-0.5 * s * A, -Math.max(0, 0.9 * Math.sin(ph + Math.PI + 1.1)) * A],
    ai: [-0.4 * s * A, -0.25 * A], ad: [0.4 * s * A, -0.25 * A] }; };
P2.correr = (ph, A = 1) => { const s = Math.sin(ph);
  return { ...Z, lean: 0.22 * A, hd: -0.1 * A, hy: -14 + 10 * Math.abs(Math.cos(ph)) * A, pi: [0.85 * s * A, -(0.5 + 0.9 * Math.max(0, Math.sin(ph + 1.3))) * A], pd: [-0.85 * s * A, -(0.5 + 0.9 * Math.max(0, Math.sin(ph + Math.PI + 1.3))) * A],
    ai: [-0.8 * s * A, -1.5 * A], ad: [0.8 * s * A, -1.5 * A] }; };

// ---------- dibujo ----------
function seg(g, x0, y0, x1, y1, w, c) { g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); }
function circ(g, x, y, r, c) { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
function ell(g, x, y, rx, ry, c, rot) { g.fillStyle = c; g.beginPath(); g.ellipse(x, y, Math.max(0.1, rx), Math.max(0.1, ry), rot || 0, 0, 7); g.fill(); }
P2.seg = seg; P2.circ = circ; P2.ell = ell;

// sp.grosor = brazos y piernas más gruesos o flacos (1 = normal)
function medidas(sp) { const q = sp.grosor || 1; return q === 1 ? M : { ...M, gMuslo: M.gMuslo * q, gPierna: M.gPierna * q, gBrazo: M.gBrazo * q, gAnte: M.gAnte * q }; }
// extremidad de dos segmentos: devuelve las articulaciones
function cadena(x, y, a1, a2, L1, L2, sx, base) { const t1 = base + a1, t2 = t1 + a2;
  const kx = x + sx * Math.sin(t1) * L1, ky = y + Math.cos(t1) * L1, ex = kx + sx * Math.sin(t2) * L2, ey = ky + Math.cos(t2) * L2; return { kx, ky, ex, ey, t2 }; }

function brazo(g, sp, x, y, ang, sx, base, lejos) { const M = medidas(sp), c = cadena(x, y, ang[0], ang[1], M.A1, M.A2, sx, base), k = lejos ? -0.22 : 0;
  const ropa = shade(sp.ropa.c, k), piel = shade(sp.piel, k), manga = sp.ropa.t === 'playera' || sp.ropa.t === 'jersey' || sp.ropa.t === 'pechera' || sp.ropa.t === 'arbitro';
  if (manga) { const mx = x + (c.kx - x) * 0.55, my = y + (c.ky - y) * 0.55; seg(g, x, y, c.kx, c.ky, M.gBrazo * 0.82, piel); seg(g, c.kx, c.ky, c.ex, c.ey, M.gAnte * 0.85, piel); seg(g, x, y, mx, my, M.gBrazo + 4, ropa); }
  else { seg(g, x, y, c.kx, c.ky, M.gBrazo, ropa); seg(g, c.kx, c.ky, c.ex, c.ey, M.gAnte, ropa); if (sp.ropa.t === 'portero') seg(g, x, y, c.kx, c.ky, 6, shade(sp.ropa.c2, k)); }
  const mano = sp.guantes ? shade(sp.guantes, k) : piel; circ(g, c.ex + sx * Math.sin(c.t2) * 6, c.ey + Math.cos(c.t2) * 6, sp.guantes ? (M.mano + 6) * (sp.guantesT || 1) : M.mano, mano);
  return { x: c.ex + sx * Math.sin(c.t2) * 8, y: c.ey + Math.cos(c.t2) * 8, a: c.t2 }; }

function pierna(g, sp, x, y, ang, sx, base, fs, lejos, zap) { const M = medidas(sp), k = lejos ? -0.22 : 0, t1 = base + ang[0], L1 = M.L1 * fs;
  const kx = x + sx * Math.sin(t1) * L1, ky = y + Math.cos(t1) * L1, t2 = t1 + ang[1], ex = kx + sx * Math.sin(t2) * M.L2, ey = ky + Math.cos(t2) * M.L2;
  const pan = shade(sp.pantalon.c, k), piel = shade(sp.piel, k);
  if (sp.pantalon.corto) { const mx = x + (kx - x) * 0.6, my = y + (ky - y) * 0.6; seg(g, x, y, kx, ky, M.gMuslo * 0.85, piel); seg(g, kx, ky, ex, ey, M.gPierna, sp.medias ? shade(sp.medias, k) : piel); seg(g, x, y, mx, my, M.gMuslo + 2, pan); }
  else { seg(g, x, y, kx, ky, M.gMuslo, pan); seg(g, kx, ky, ex, ey, M.gPierna, pan); }
  if (sp.rodilleras) circ(g, kx, ky, M.gPierna * 0.66, shade(sp.rodilleras, k));
  // zapato: apunta hacia adelante (lado) o un poco hacia afuera (frente)
  const za = shade(zap || sp.zapatos || '#2A2A2E', k); g.save(); g.translate(ex, ey); g.rotate(t2 * sx * 0.5); g.fillStyle = za; g.beginPath(); g.roundRect(-14 + (sx > 0 ? 0 : -12), -4, 40, 20, 9); g.fill(); g.restore();
  return { x: ex, y: ey }; }

function torso(g, sp, v, esp, dir) { const an = sp.ancho || 1, sw = M.sw * an * (1 - 0.42 * v), hw = M.hw * an * (1 - 0.3 * v), T = M.torso, c = sp.ropa.c;
  g.fillStyle = c; g.beginPath(); g.moveTo(-hw - 6, 4); g.lineTo(-sw - 4, -T + 22); g.quadraticCurveTo(-sw, -T - 6, -sw + 22, -T - 6); g.lineTo(sw - 22, -T - 6);
  g.quadraticCurveTo(sw, -T - 6, sw + 4, -T + 22); g.lineTo(hw + 6, 4); g.closePath(); g.fill();
  g.fillStyle = 'rgba(0,0,0,.14)'; g.beginPath(); g.moveTo(hw + 6, 4); g.lineTo(sw + 4, -T + 22); g.lineTo(sw - 10, -T + 22); g.lineTo(hw - 6, 4); g.fill();
  if (sp.barriga) { const b = sp.barriga, bx = v * (dir || 1) * 16 * b; ell(g, bx, -46, hw + 42 * b, 60 + 8 * b, c); if (!esp) { g.save(); g.globalAlpha = 0.16; g.strokeStyle = '#000'; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath(); g.ellipse(bx, -46, hw + 32 * b, 56, 0, 0.5, 2.64); g.stroke(); g.restore(); } }
  const c2 = sp.ropa.c2 || '#FFFFFF', t = sp.ropa.t;
  if (v < 0.5 && !esp) {
    if (t === 'camisa' || t === 'saco') { g.fillStyle = shade(c2, 0); g.beginPath(); g.moveTo(-18, -T - 4); g.lineTo(0, -T + 30); g.lineTo(18, -T - 4); g.fill(); }
    if (t === 'saco') { g.fillStyle = shade(c, -0.25); g.beginPath(); g.moveTo(-22, -T - 4); g.lineTo(-4, -T + 60); g.lineTo(-30, -T + 20); g.fill(); g.beginPath(); g.moveTo(22, -T - 4); g.lineTo(4, -T + 60); g.lineTo(30, -T + 20); g.fill();
      if (sp.ropa.corbata) { g.fillStyle = sp.ropa.corbata; g.beginPath(); g.moveTo(-6, -T + 2); g.lineTo(6, -T + 2); g.lineTo(9, -T + 58); g.lineTo(0, -T + 70); g.lineTo(-9, -T + 58); g.fill(); } }
    if (t === 'sudadera') { g.fillStyle = shade(c, -0.2); g.beginPath(); g.ellipse(0, -T - 2, 30, 12, 0, 0, Math.PI); g.fill(); seg(g, -8, -T + 6, -9, -T + 40, 4, c2); seg(g, 8, -T + 6, 9, -T + 40, 4, c2);
      g.fillStyle = shade(c, -0.12); g.beginPath(); g.roundRect(-34, -58, 68, 34, 10); g.fill(); }
    if (t === 'playera') { g.fillStyle = shade(c, -0.2); g.beginPath(); g.ellipse(0, -T - 3, 22, 9, 0, 0, Math.PI); g.fill(); }
    if (t === 'jersey' || t === 'portero' || t === 'pechera' || t === 'arbitro') { g.fillStyle = c2; g.beginPath(); g.moveTo(-18, -T - 4); g.lineTo(0, -T + 16); g.lineTo(18, -T - 4); g.lineTo(12, -T - 4); g.lineTo(0, -T + 8); g.lineTo(-12, -T - 4); g.fill();
      if (t === 'portero') { g.fillStyle = shade(c, -0.18); g.fillRect(-sw + 6, -T + 60, sw * 2 - 12, 10); }
      if (sp.ropa.num && !sp.delantal) { g.fillStyle = c2; g.font = '800 34px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(sp.ropa.num), 22, -T + 46); } }
  }
  if (esp && sp.ropa.num) { g.fillStyle = sp.ropa.c2 || '#121212'; g.font = '800 64px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(String(sp.ropa.num), 0, -T * (sp.ropa.nombre ? 0.45 : 0.55)); }
  if (esp && sp.ropa.nombre) { g.fillStyle = sp.ropa.c2 || '#FFFFFF'; let z = 22; g.font = `800 ${z}px MB`; while (g.measureText(sp.ropa.nombre).width > sw * 1.9 && z > 12) g.font = `800 ${--z}px MB`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(sp.ropa.nombre, 0, -T * 0.82); }
  if (sp.delantal && !esp) { const dx = v * (dir || 1) * 12; g.fillStyle = sp.delantal; g.beginPath(); g.moveTo(dx - sw * 0.5, -T + 46); g.lineTo(dx + sw * 0.5, -T + 46); g.lineTo(dx + hw + 22, -30); g.lineTo(dx + hw + 20, 74); g.lineTo(dx - hw - 20, 74); g.lineTo(dx - hw - 22, -30); g.fill(); seg(g, dx - sw * 0.45, -T + 48, dx - sw * 0.4, -T - 2, 7, shade(sp.delantal, -0.15)); seg(g, dx + sw * 0.45, -T + 48, dx + sw * 0.4, -T - 2, 7, shade(sp.delantal, -0.15)); rect2(g, dx - 26, -26, 52, 36, shade(sp.delantal, -0.12)); }
  if (sp.cangurera && !esp) { seg(g, -hw - 14, -22, hw + 14, -22, 12, shade(sp.cangurera, -0.3)); rect2(g, -32, -38, 64, 36, sp.cangurera); seg(g, -22, -28, 22, -28, 4, 'rgba(255,255,255,.45)'); }
  if (!sp.toalla && t !== 'saco' && t !== 'jersey' && t !== 'portero' && t !== 'pechera') { g.fillStyle = shade(sp.pantalon.c, -0.1); g.fillRect(-hw - 6, -6, (hw + 6) * 2, 12); }
}

function pelo(g, sp, r, fx, v, dir, capa, esp) { const c = sp.pelo.c, e = sp.pelo.e, rx = r * (0.93 - 0.08 * v);
  g.fillStyle = c;
  if (capa === 'atras') {
    if (e === 'melena') { for (const m of [-1, 1]) { g.beginPath(); g.moveTo(m * rx * 0.55, -r * 0.5); g.quadraticCurveTo(m * (rx + 26), -r * 0.1, m * (rx + 20) - dir * v * 14, r * 1.2); g.quadraticCurveTo(m * (rx + 2) - dir * v * 18, r * 1.62, m * rx * 0.5 - dir * v * 22, r * 1.34); g.quadraticCurveTo(m * rx * 0.86, r * 0.9, m * rx * 0.72, r * 0.2); g.closePath(); g.fill(); } }
    if (e === 'largo') { g.beginPath(); g.moveTo(-rx - 8, -r * 0.2); g.quadraticCurveTo(-rx - 20, r * 1.3, -rx * 0.2 - dir * v * 30, r * 1.45); g.lineTo(rx * 0.2 - dir * v * 30, r * 1.45); g.quadraticCurveTo(rx + 20, r * 1.3, rx + 8, -r * 0.2); g.fill(); }
    if (e === 'coleta') { const bx = -dir * (v > 0.3 ? 1 : 0) * rx * 0.95; ell(g, bx, r * 0.15, 16, 40, c, -dir * 0.3); }
    if (e === 'rizado') { for (let k = 0; k < 9; k++) { const a = Math.PI * (0.9 + k * 0.15); circ(g, Math.cos(a) * rx * 1.02, Math.sin(a) * r * 1.0 - r * 0.05, r * 0.3, c); } }
    return; }
  if (esp) { g.beginPath(); g.ellipse(0, -r * 0.08, rx + 3, r * 1.0, 0, 0, 7); g.fill(); return; }
  if (e === 'calvo') { g.beginPath(); g.ellipse(-rx * 0.92, -r * 0.05, 12, r * 0.38, 0.2, 0, 7); g.fill(); g.beginPath(); g.ellipse(rx * 0.92, -r * 0.05, 12, r * 0.38, -0.2, 0, 7); g.fill(); return; }
  const off = -dir * v * r * 0.15;
  if (e === 'rapado') { g.save(); g.globalAlpha = 0.9; g.beginPath(); g.ellipse(off, -r * 0.42, rx * 1.0, r * 0.62, 0, Math.PI * 1.02, Math.PI * 1.98); g.quadraticCurveTo(fx, -r * 0.66, -rx + off, -r * 0.4); g.fill(); g.restore(); return; }
  const top = 1;
  g.beginPath(); g.moveTo(-rx - 2 + off, -r * 0.05);
  g.bezierCurveTo(-rx - 4 + off, -r * 1.25 * top - r * 0.1, rx + 4 + off, -r * 1.25 * top - r * 0.1, rx + 2 + off, -r * 0.05);
  if (e === 'peinado') { g.quadraticCurveTo(rx * 0.2 + fx, -r * 0.55, -rx * 0.2 + fx, -r * 0.62); g.quadraticCurveTo(-rx * 0.6 + fx, -r * 0.35, -rx - 2 + off, -r * 0.05); }
  else if (e === 'largo' || e === 'melena' || e === 'coleta') { g.quadraticCurveTo(rx * 0.3 + fx, -r * 0.75, fx - rx * 0.1, -r * 0.55); g.quadraticCurveTo(-rx * 0.5 + fx, -r * 0.7, -rx - 2 + off, -r * 0.05); }
  else if (e === 'rizado') { g.quadraticCurveTo(fx, -r * 0.5, -rx - 2 + off, -r * 0.05); }
  else { g.quadraticCurveTo(fx, -r * 0.72, -rx - 2 + off, -r * 0.05); }
  g.fill();
  if (e === 'peinado') { g.beginPath(); g.ellipse(fx - rx * 0.25, -r * 0.92, r * 0.5, r * 0.28, -0.3, 0, 7); g.fill(); }
  if (e === 'copete') { const q = fx * 0.5; g.beginPath(); g.moveTo(q - r * 0.78, -r * 0.62); g.bezierCurveTo(q - r * 0.95, -r * 1.35, q - r * 0.25, -r * 1.72, q + r * 0.42, -r * 1.5); g.bezierCurveTo(q + r * 0.95, -r * 1.32, q + r * 0.8, -r * 0.85, q + r * 0.62, -r * 0.62); g.fill();
    g.strokeStyle = 'rgba(255,255,255,.3)'; g.lineWidth = 5; g.lineCap = 'round'; for (let k = 0; k < 3; k++) { g.beginPath(); g.arc(q - r * 0.1 + k * 16, -r * 0.95, r * (0.46 - k * 0.07), 3.5, 4.7); g.stroke(); } }
  if (e === 'revuelto') { for (let k = 0; k < 8; k++) { const a = Math.PI * (1.04 + k * 0.132), R2 = r * (1.16 + 0.12 * (k % 2)); g.beginPath(); g.moveTo(Math.cos(a - 0.16) * rx * 0.9 + off, Math.sin(a - 0.16) * r * 0.9); g.lineTo(Math.cos(a) * R2 * 0.95 + off, Math.sin(a) * R2); g.lineTo(Math.cos(a + 0.16) * rx * 0.9 + off, Math.sin(a + 0.16) * r * 0.9); g.fill(); } }
  if (e === 'rizado') { for (let k = 0; k < 7; k++) { const a = Math.PI * (1.05 + k * 0.15); circ(g, Math.cos(a) * rx * 0.95 + off, Math.sin(a) * r * 0.95, r * 0.24, c); } }
  g.fillStyle = 'rgba(255,255,255,.12)'; g.beginPath(); g.ellipse(fx - rx * 0.3, -r * 0.85, r * 0.3, r * 0.08, -0.4, 0, 7); g.fill();
}

function cabeza(g, sp, F, v, dir, t, o) { const r = M.r, esp = o.esp, rx = r * (0.93 - 0.08 * v), fx = dir * v * r * 0.4, piel = sp.piel;
  pelo(g, sp, r, fx, v, dir, 'atras', esp);
  // orejas
  if (!esp) { if (v < 0.6) { ell(g, -rx + 2, 6, 11, 17, shade(piel, -0.08)); ell(g, rx - 2, 6, 11, 17, shade(piel, -0.08)); } else ell(g, -dir * rx * 0.35, 6, 10, 16, shade(piel, -0.12)); }
  else { ell(g, -rx + 2, 6, 10, 16, shade(piel, -0.12)); ell(g, rx - 2, 6, 10, 16, shade(piel, -0.12)); }
  ell(g, 0, 0, rx, r, piel); g.fillStyle = 'rgba(0,0,0,.07)'; g.beginPath(); g.ellipse(rx * 0.25, r * 0.1, rx * 0.75, r * 0.9, 0, -1.2, 1.4); g.fill();
  if (esp) { pelo(g, sp, r, fx, v, dir, 'frente', true); if (sp.gorra) gorro(g, sp.gorra, r, rx, 0, 0, 1); return; }
  // barba / sombra de barba
  const bb = (o.barba !== undefined ? o.barba : sp.barba) || 0;
  if (bb > 0) { g.save(); g.globalAlpha = cl(bb, 0, 1) * 0.85; g.fillStyle = sp.barbaC || shade(sp.pelo.c, 0.15); g.beginPath(); g.ellipse(fx * 0.9, r * 0.42, rx * 0.78, r * 0.48, 0, 0.05, Math.PI - 0.05); g.fill();
    g.globalAlpha = cl(bb, 0, 1) * 0.6; g.fillStyle = piel; g.beginPath(); g.ellipse(fx, r * 0.47, rx * 0.3, r * 0.14, 0, 0, 7); g.fill(); g.restore(); }
  // ojos
  const ex = r * 0.33 * (1 - 0.25 * v), ey = -r * 0.02, er = 13, blink = o.blink ? 0.08 : 1, oa = cl(F.oA * blink, 0, 1.3), mx = (o.mira ? o.mira[0] : 0) * 5 + dir * v * 4, my = (o.mira ? o.mira[1] : 0) * 4;
  for (const s of [-1, 1]) { const x = fx + s * ex, far = v > 0.5 && s === -dir, sxk = far ? 0.65 : 1;
    if (oa < 0.12) { g.strokeStyle = '#2A1C16'; g.lineWidth = 5; g.lineCap = 'round'; g.beginPath(); g.arc(x, ey - 4, er * sxk, 0.3, Math.PI - 0.3); g.stroke(); continue; }
    const h = er * 1.15 * Math.min(oa, 1.25);
    ell(g, x, ey, er * sxk * (oa > 1 ? 1.12 : 1), h, '#FFFFFF');
    circ(g, x + mx * sxk, ey + my + 1, 7.5 * Math.min(1, sxk + 0.2), '#2A1C16'); circ(g, x + mx * sxk + 2.5, ey + my - 2, 2.6, '#FFFFFF');
    if (oa < 1) { g.fillStyle = piel; g.beginPath(); g.rect(x - er - 2, ey - h - 2, er * 2 + 4, (h * 2 + 4) * (1 - oa) * 0.55); g.fill();
      seg(g, x - er * sxk, ey - h + (h * 2) * (1 - oa) * 0.55 - 1, x + er * sxk, ey - h + (h * 2) * (1 - oa) * 0.55 - 1, 3, shade(piel, -0.35)); } }
  // cejas
  const cyy = ey - 27 - F.cY * 9;
  for (const s of [-1, 1]) { const x = fx + s * ex, far = v > 0.5 && s === -dir; const inner = x - s * 11 * (far ? 0.6 : 1), outer = x + s * 12 * (far ? 0.6 : 1);
    seg(g, inner, cyy - F.cA * 8, outer, cyy + F.cA * 3, 6.5, shade(sp.pelo.c === '#D8D4CC' ? '#8A847C' : sp.pelo.c, 0)); }
  // nariz
  g.strokeStyle = shade(piel, -0.3); g.lineWidth = 3.5; g.lineCap = 'round'; g.beginPath(); g.arc(fx + dir * v * 6, r * 0.2, 6, 0.2 * (dir > 0 ? 1 : -1) + 0.3, 2.4); g.stroke();
  // mejillas
  const rub = 0.18 + (F.rub || 0) * 0.5; g.save(); g.globalAlpha = rub; ell(g, fx - ex - 6, r * 0.3, 14, 8, '#FF8A80'); ell(g, fx + ex + 6, r * 0.3, 14, 8, '#FF8A80'); g.restore();
  if (sp.lentes === 'venda') { rect2(g, fx - r * 0.98, ey - 20, r * 1.96, 38, '#D9452B'); seg(g, fx - dir * r * 0.9, ey, fx - dir * (r * 1.25), ey + 30, 9, '#D9452B'); seg(g, fx - dir * r * 0.9, ey, fx - dir * (r * 1.3), ey + 4, 9, '#B3261E'); }
  else if (sp.lentes) { g.strokeStyle = '#2A2A2E'; g.lineWidth = 4; for (const s of [-1, 1]) { g.beginPath(); g.roundRect(fx + s * ex - 17, ey - 15, 34, 28, 8); if (sp.lentes === 'oscuros') { g.fillStyle = '#16171B'; g.fill(); } g.stroke(); } seg(g, fx - 6, ey - 4, fx + 6, ey - 4, 4, '#2A2A2E'); }
  // boca
  boca(g, o.hablando ? (Math.sin(t * 22) > 0 ? 'habla' : F.boca) : F.boca, fx + dir * v * 4, r * 0.48, piel);
  if (sp.bigote) { const bx = fx + dir * v * 4, by = r * 0.35; g.fillStyle = sp.bigote; g.beginPath(); g.moveTo(bx, by - 7); g.bezierCurveTo(bx + 14, by - 13, bx + 30, by - 2, bx + 31, by + 12); g.bezierCurveTo(bx + 20, by + 7, bx + 8, by + 9, bx, by + 3); g.bezierCurveTo(bx - 8, by + 9, bx - 20, by + 7, bx - 31, by + 12); g.bezierCurveTo(bx - 30, by - 2, bx - 14, by - 13, bx, by - 7); g.fill(); }
  pelo(g, sp, r, fx, v, dir, 'frente', false);
  if (sp.cinta) { g.save(); g.beginPath(); g.ellipse(0, 0, rx + 3, r + 3, 0, 0, 7); g.clip(); rect2(g, -rx - 6, -r * 0.74, rx * 2 + 12, 19, sp.cinta); g.restore(); }
  if (sp.pluma) { const px = (v > 0.5 ? -dir * rx * 0.3 : rx * 0.98); seg(g, px - 14 * dir, -r * 0.42, px + 16 * dir, -r * 0.16, 8, sp.pluma); }
  if (sp.gorra) gorro(g, sp.gorra, r, rx, fx, v, dir);
}

// Gorra o sombrero (13 dic 2026): cambia.gorra = {t: 'gorra' (de soldado, con visera) | 'sombrero' (de guardabosques, ala ancha), c, c2 (banda)}
function gorro(g, o, r, rx, fx, v, dir) { const c = o.c || '#6B6450', c2 = o.c2 || shade(c, -0.25), d = dir || 1;
  if (o.t === 'sombrero') { ell(g, fx * 0.3, -r * 0.62, rx * 1.75, r * 0.2, shade(c, -0.12));
    g.fillStyle = c; g.beginPath(); g.moveTo(-rx * 0.82, -r * 0.62); g.quadraticCurveTo(-rx * 0.8, -r * 1.25, -rx * 0.2, -r * 1.42); g.lineTo(0, -r * 1.25); g.lineTo(rx * 0.2, -r * 1.42); g.quadraticCurveTo(rx * 0.8, -r * 1.25, rx * 0.82, -r * 0.62); g.fill();
    g.fillStyle = c2; g.fillRect(-rx * 0.82, -r * 0.8, rx * 1.64, r * 0.14); return; }
  g.fillStyle = c; g.beginPath(); g.ellipse(fx * 0.2, -r * 0.78, rx * 1.02, r * 0.34, 0, Math.PI, 0); g.fill();
  g.fillRect(-rx * 0.98, -r * 0.8, rx * 1.96, r * 0.24); g.fillStyle = c2; g.fillRect(-rx * 0.98, -r * 0.62, rx * 1.96, r * 0.1);
  g.fillStyle = shade(c, -0.4); g.beginPath(); if (v > 0.5) g.ellipse(d * rx * 0.95, -r * 0.56, rx * 0.42, r * 0.09, d * 0.12, 0, 7); else g.ellipse(fx, -r * 0.54, rx * 0.72, r * 0.12, 0, 0, Math.PI); g.fill(); }

function boca(g, tipo, x, y, piel) { const lab = '#7A2E2A', os = '#4A1A18';
  g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = lab; g.lineWidth = 4.5;
  if (tipo === 'neutra') { g.beginPath(); g.moveTo(x - 10, y); g.quadraticCurveTo(x, y + 3, x + 10, y); g.stroke(); }
  else if (tipo === 'linea') { seg(g, x - 9, y + 1, x + 9, y + 1, 4.5, lab); }
  else if (tipo === 'firme') { g.beginPath(); g.moveTo(x - 12, y + 1); g.quadraticCurveTo(x, y + 4, x + 13, y - 3); g.stroke(); }
  else if (tipo === 'sonrisa') { g.beginPath(); g.moveTo(x - 15, y - 3); g.quadraticCurveTo(x, y + 13, x + 15, y - 3); g.stroke(); }
  else if (tipo === 'grande') { g.fillStyle = os; g.beginPath(); g.moveTo(x - 18, y - 4); g.quadraticCurveTo(x, y + 26, x + 18, y - 4); g.closePath(); g.fill(); g.fillStyle = '#FFFFFF'; g.fillRect(x - 13, y - 4, 26, 5); }
  else if (tipo === 'triste') { g.beginPath(); g.moveTo(x - 13, y + 6); g.quadraticCurveTo(x, y - 6, x + 13, y + 6); g.stroke(); }
  else if (tipo === 'mueca') { g.beginPath(); g.moveTo(x - 13, y + 3); g.quadraticCurveTo(x - 5, y - 3, x, y + 2); g.quadraticCurveTo(x + 6, y + 6, x + 13, y); g.stroke(); }
  else if (tipo === 'o') { ell(g, x, y + 3, 8, 11, os); }
  else if (tipo === 'habla') { ell(g, x, y + 2, 10, 7, os); }
  else if (tipo === 'dientes') { g.fillStyle = '#FFFFFF'; g.beginPath(); g.roundRect(x - 15, y - 5, 30, 13, 4); g.fill(); g.strokeStyle = lab; g.lineWidth = 3.5; g.stroke(); seg(g, x - 15, y + 1.5, x + 15, y + 1.5, 2, '#C9C2B8'); }
  else if (tipo === 'grito') { g.fillStyle = os; g.beginPath(); g.ellipse(x, y + 5, 15, 16, 0, 0, 7); g.fill(); g.fillStyle = '#FF7A7A'; g.beginPath(); g.ellipse(x, y + 13, 9, 6, 0, 0, 7); g.fill(); }
}

// toalla a la cintura, de frente (Toño recién bañado; 17 dic 2026): "cambia": {"toalla": "#F4F1EA", "ropa": {"t": "playera", "c": <piel>}}
function toalla(g, sp) { const w = M.hw + 26, c = sp.toalla; g.fillStyle = c; g.beginPath(); g.moveTo(-w + 8, -34); g.lineTo(w - 8, -34); g.lineTo(w + 12, 128); g.quadraticCurveTo(0, 142, -w - 12, 128); g.fill();
  seg(g, -w - 8, 98, w + 8, 98, 9, shade(c, -0.14)); seg(g, 14, -26, 26, 126, 5, shade(c, -0.2)); g.save(); g.translate(0, -34); rect2(g, -w + 2, -12, (w - 2) * 2, 22, shade(c, -0.08)); g.restore(); }

// persona completa. o: {v (0 frente → 1 lado), dir, esp (espalda), blink, mira, hablando, barba, objeto, sombra}
P2.persona = function (g, sp, P, F, t, o) {
  const v = o.v || 0, dir = o.dir || 1, lado = v >= 0.5, esp = !!o.esp, esc = sp.nino ? 0.72 : 1;
  g.save(); g.scale(esc, esc);
  if (o.sombra !== false && !P.rot) { g.fillStyle = 'rgba(0,0,0,.35)'; g.beginPath(); g.ellipse(0, 6, 85, 16, 0, 0, 7); g.fill(); }
  if (P.rot && (P.hy || 0) < -120) { g.save(); g.globalAlpha = cl((-(P.hy || 0) - 120) / 70, 0, 1) * 0.3; ell(g, 0, 6, 235, 22, '#000'); g.restore(); }  // tirado en el piso
  const hipY = -(M.L1 + M.L2 + M.pie) - (P.hy || 0) * -1;  // hy negativo baja la cadera
  g.translate(0, -(M.L1 + M.L2 + M.pie) - (P.hy || 0)); g.rotate((P.rot || 0) * (lado ? dir : 1));
  const lean = (P.lean || 0) * (lado ? dir : 0), sideSx = dir;
  const legX = lado ? 5 : M.hw * 0.62, armX = lado ? 6 : M.sw * (sp.ancho || 1) * (1 - 0.42 * v) - 4;
  const fs = P.fs !== undefined ? P.fs : 1;
  const L = { };
  const dibPiernaI = () => L.pieI = pierna(g, sp, -legX * (lado ? dir : 1), 0, P.pi, lado ? sideSx : -1, 0, fs, lado, sp.zapatoI);
  const dibPiernaD = () => L.pieD = pierna(g, sp, legX * (lado ? dir : 1), 0, P.pd, lado ? sideSx : 1, 0, fs, false);
  const conTorso = f => { g.save(); g.rotate(lean); f(); g.restore(); };
  const hombro = s => ({ x: s * armX * (lado ? dir : 1), y: -M.torso + 14 });
  const dibBrazoI = () => conTorso(() => { const h = hombro(-1); L.manoI = brazo(g, sp, h.x, h.y, P.ai, lado ? sideSx : -1, 0, lado);
    if (o.objetoI) { g.save(); g.translate(L.manoI.x, L.manoI.y); P2.objetoMano(g, o.objetoI, t, lado ? dir : -1); g.restore(); } });
  const dibBrazoD = () => conTorso(() => { const h = hombro(1); L.manoD = brazo(g, sp, h.x, h.y, P.ad, lado ? sideSx : 1, 0, false);
    if (o.objeto) { g.save(); g.translate(L.manoD.x, L.manoD.y); P2.objetoMano(g, o.objeto, t, lado ? dir : 1); g.restore(); } });
  const dibTorso = () => conTorso(() => { torso(g, sp, v, esp, dir);
    g.save(); g.translate(0, -M.torso - M.cuello); seg(g, 0, 14, 0, -4, 26, shade(sp.piel, -0.1)); g.translate(0, -M.r + 4); g.rotate((P.hd || 0) * (lado ? dir : 0.4)); if (!lado) g.translate(0, (P.hd || 0) * 18);
      cabeza(g, sp, F, v, dir, t, o); g.restore(); });
  if (lado) { dibBrazoI(); dibPiernaI(); dibTorso(); dibPiernaD(); dibBrazoD(); }
  else if (esp) { dibPiernaI(); dibPiernaD(); dibBrazoI(); dibBrazoD(); dibTorso(); }
  else { dibPiernaI(); dibPiernaD(); if (sp.toalla) toalla(g, sp); dibTorso(); dibBrazoI(); dibBrazoD(); }
  g.restore(); return L;
};

// objetos en la mano
P2.objetoMano = function (g, k, t, dir) {
  if (k === 'telefono') { g.save(); g.rotate(-0.25 * dir); g.fillStyle = '#18191D'; g.beginPath(); g.roundRect(-16, -44, 32, 58, 6); g.fill(); g.fillStyle = '#7FC4FF'; g.globalAlpha = 0.85; g.beginPath(); g.roundRect(-12, -40, 24, 48, 3); g.fill(); g.restore(); }
  else if (k === 'balon') { P2.balon(g, 0, 0, 22, t); }
  else if (k === 'pelota') { P2.pelota(g, 0, 0, 13); }
  else if (k === 'auricular') { g.save(); g.rotate(-0.15 * dir); const c = '#C8281E'; g.fillStyle = c; g.beginPath(); g.roundRect(-11, -62, 22, 112, 10); g.fill(); g.beginPath(); g.roundRect(-17, -72, 36, 32, 10); g.fill(); g.beginPath(); g.roundRect(-17, 30, 36, 32, 10); g.fill(); g.restore(); }  // teléfono de disco (15 dic 2026)
  else if (k === 'palo') { g.save(); g.rotate(-0.6 * dir); const cs = ['#FF4B6E', '#FFD45A', '#3BA9FF', '#7FD6A8']; for (let j = 0; j < 8; j++) { g.fillStyle = cs[j % 4]; g.fillRect(-7, -200 + j * 30, 14, 30); } g.restore(); }
  else if (k === 'libreta') { g.save(); g.rotate(-0.12 * dir); rect2(g, -34, -52, 68, 84, '#2E5E4E'); g.fillStyle = '#FBF7EA'; g.fillRect(-27, -45, 54, 70); for (let j = 0; j < 5; j++) seg(g, -20, -34 + j * 12, 18 - (j % 2) * 10, -34 + j * 12, 3, '#7A8490'); g.restore(); }  // Don Chuy
  else if (k === 'pinzas') { seg(g, 0, 0, 26 * dir, -78, 7, '#C9CED6'); seg(g, 0, 0, 10 * dir, -84, 7, '#9AA1AD'); }  // Memo
  else if (k === 'taco') { g.save(); g.translate(2 * dir, 10); g.rotate(0.5 * dir); g.scale(dir * 1.25, 1.25); zapatoF(g, '#3BA9FF'); g.restore(); }  // el otro taco de Toño, en la mano
  else if (k === 'servilletas') { g.save(); g.translate(0, 8); g.rotate(0.12 * dir); rect2(g, -46, -14, 92, 78, '#C4F52B'); rect2(g, -40, -26, 80, 46, '#FFFFFF'); for (let q = 0; q < 3; q++) rect2(g, -40, -16 + q * 11, 80, 3, '#D8D3C6'); g.fillStyle = '#111111'; g.font = '800 14px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.save(); g.scale(dir < 0 ? 1 : 1, 1); g.fillText('SERVILLETAS', 0, 44); g.restore(); g.restore(); }  // paquete de servilletas (20 dic)
  else if (k === 'zapato_dorado') { g.save(); g.translate(2 * dir, -30); g.rotate(-1.5 * dir); g.scale(dir * 1.1, -1.1); zapatoF(g, '#F2B92E'); g.restore(); }  // Brayan: el taco como teléfono (16 dic)
  else if (k === 'tacos_colgados') { g.save(); const m = Math.sin(t * 4) * 0.12; for (const [s1, dy] of [[-1, 96], [1, 122]]) { g.save(); g.rotate(m * s1 + s1 * 0.16); seg(g, 0, 0, 0, dy - 34, 4, '#F4F1EA'); g.translate(-8, dy); g.rotate(0.5 * s1); g.scale(1.25, 1.25); zapatoF(g, '#F2B92E'); g.restore(); } g.restore(); }  // prenda de Don Chuy (16 dic)
  else if (k === 'taza') { g.fillStyle = '#F4F1EA'; g.beginPath(); g.roundRect(-14, -30, 28, 34, 5); g.fill(); }
};
function zapatoF(g, c) {  // taco de futbol de lado: cuello, empeine, punta, agujetas, suela y tachones
  g.fillStyle = c; g.beginPath(); g.moveTo(-34, -34); g.quadraticCurveTo(-20, -28, -6, -34); g.quadraticCurveTo(8, -14, 34, -10); g.quadraticCurveTo(54, -4, 50, 12); g.lineTo(-34, 12); g.quadraticCurveTo(-44, -10, -34, -34); g.fill();
  g.strokeStyle = '#B9801A'; g.lineWidth = 3; g.stroke(); rect2(g, -38, 9, 90, 7, '#2A2A2E'); for (const x of [-32, -12, 14, 34]) { g.fillStyle = '#2A2A2E'; g.fillRect(x, 14, 9, 10); }
  for (let j = 0; j < 3; j++) seg(g, 0 + j * 9, -24 + j * 5, 8 + j * 9, -30 + j * 6, 3.5, '#FFFFFF'); }
function rect2(g, x, y, w, h, c) { g.fillStyle = c; g.beginPath(); g.roundRect(x, y, w, h, 10); g.fill(); }
P2.pelota = function (g, x, y, r) { circ(g, x, y, r, '#F7F5EE'); g.strokeStyle = '#D9452B'; g.lineWidth = 2; g.beginPath(); g.arc(x - r * 1.25, y, r * 0.95, -0.7, 0.7); g.stroke(); g.beginPath(); g.arc(x + r * 1.25, y, r * 0.95, Math.PI - 0.7, Math.PI + 0.7); g.stroke(); };
P2.balon = function (g, x, y, r, t, spin) { g.save(); g.translate(x, y); g.rotate(spin || 0); circ(g, 0, 0, r, '#F7F7F2'); g.fillStyle = '#1A1A1A';
  const p = (cx, cy, s) => { g.beginPath(); for (let k = 0; k < 5; k++) { const a = -1.5708 + k * 1.2566; g.lineTo(cx + Math.cos(a) * s, cy + Math.sin(a) * s); } g.fill(); };
  p(0, 0, r * 0.36); for (let k = 0; k < 5; k++) { const a = -1.5708 + k * 1.2566 + 0.63; p(Math.cos(a) * r * 0.92, Math.sin(a) * r * 0.92, r * 0.3); }
  g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = 2; g.beginPath(); g.arc(0, 0, r, 0, 7); g.stroke(); g.restore(); };
})();
