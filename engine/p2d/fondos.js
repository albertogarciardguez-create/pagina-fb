// ============================================================================
// p2d/fondos.js — escenarios reutilizables y utilería (props) para la plantilla "personas"
// Mundo en px: el piso está en y = 1500; el cuadro visible a cámara 1 es 1080×1920 centrado en (540, 960).
// Cada escenario se dibuja más ancho que el cuadro para permitir paneos. Paleta oscura con luz cálida.
// Impulso Real: habitacion, escritorio, sala, cocina, calle, oficina, gimnasio, cafeteria, escuela,
// transporte, empresa, juntas. Señor Fútbol: estadio, cancha_lado, porteria_frente, porteria_atras,
// vestidor, tunel, gradas, prensa, entrenamiento. Todo dibujado en código (original).
// ============================================================================
(function () {
const P2 = window.P2; const { cl, lerp, ease, shade, seg, circ, ell } = P2;
const rnd = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
P2.rnd = rnd;
const rect = (g, x, y, w, h, c, r) => { g.fillStyle = c; g.beginPath(); g.roundRect(x, y, w, h, r || 0); g.fill(); };
P2.rect = rect;
const SUELO = 1500;
const cielo = (g, x, y, w, h, luz, t) => { const gr = g.createLinearGradient(0, y, 0, y + h);
  const P = { noche: ['#0E1630', '#243560'], amanecer: ['#2B2A55', '#FF8A4A'], dia: ['#6FB2E6', '#CFE7F7'], atardecer: ['#3A2350', '#FF7A3A'], tarde: ['#4E7FB0', '#F2C27A'] }[luz] || ['#0E1630', '#243560'];
  gr.addColorStop(0, P[0]); gr.addColorStop(1, P[1]); g.fillStyle = gr; g.fillRect(x, y, w, h);
  if (luz === 'noche') { for (let k = 0; k < 18; k++) circ(g, x + rnd(k) * w, y + rnd(k + 5) * h * 0.6, 1.6, `rgba(255,255,255,${0.4 + 0.4 * Math.sin(t * 2 + k)})`); circ(g, x + w * 0.75, y + h * 0.22, 26, '#F4EFD8'); }
  if (luz === 'amanecer' || luz === 'atardecer') { const s = g.createRadialGradient(x + w * 0.5, y + h, 10, x + w * 0.5, y + h, h * 0.9); s.addColorStop(0, 'rgba(255,210,120,.9)'); s.addColorStop(1, 'rgba(255,140,60,0)'); g.fillStyle = s; g.fillRect(x, y, w, h); } };
P2.cielo = cielo;
const ciudad = (g, x, y, w, h, c, ventanas, seed) => { let xx = x; let k = seed || 0; while (xx < x + w) { const bw = 70 + rnd(k) * 110, bh = h * (0.35 + rnd(k + 9) * 0.65);
  rect(g, xx, y + h - bh, bw, bh + 2, c); if (ventanas) for (let a = 0; a < bw - 20; a += 22) for (let b = 20; b < bh - 20; b += 30) if (rnd(k * 7 + a + b) > 0.55) rect(g, xx + 10 + a, y + h - bh + b, 10, 14, ventanas);
  xx += bw + 6; k++; } };
P2.ciudad = ciudad;
function luzCalida(g, x, y, r, a, c) { const gr = g.createRadialGradient(x, y, 10, x, y, r); gr.addColorStop(0, c || `rgba(255,170,90,${a})`); gr.addColorStop(1, 'rgba(255,140,60,0)'); g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2); }
P2.luzCalida = luzCalida;
function pared(g, c1, c2) { const gr = g.createLinearGradient(0, -600, 0, SUELO); gr.addColorStop(0, c1); gr.addColorStop(1, c2); g.fillStyle = gr; g.fillRect(-1600, -800, 4400, SUELO + 800); }
function piso(g, c, tabla) { const gr = g.createLinearGradient(0, SUELO, 0, SUELO + 900); gr.addColorStop(0, c); gr.addColorStop(1, shade(c, -0.5)); g.fillStyle = gr; g.fillRect(-1600, SUELO, 4400, 1200);
  if (tabla) { g.strokeStyle = 'rgba(0,0,0,.18)'; g.lineWidth = 3; for (let y = SUELO + 40; y < SUELO + 900; y += 60 + (y - SUELO) * 0.3) { g.beginPath(); g.moveTo(-1600, y); g.lineTo(2800, y); g.stroke(); } }
  rect(g, -1600, SUELO - 14, 4400, 14, 'rgba(0,0,0,.25)'); }
function ventana(g, x, y, w, h, luz, t) { rect(g, x - 14, y - 14, w + 28, h + 28, '#1A1512', 6); cielo(g, x, y, w, h, luz, t);
  ciudad(g, x, y + h * 0.45, w, h * 0.55, luz === 'dia' ? '#7C93AE' : '#121A2E', luz === 'dia' ? null : 'rgba(255,200,110,.75)', 3);
  rect(g, x + w / 2 - 6, y, 12, h, '#1A1512'); rect(g, x, y + h * 0.42, w, 10, '#1A1512'); rect(g, x - 24, y + h + 10, w + 48, 18, '#2E2520', 4); }
P2.ventana = ventana;

const F = P2.FONDOS = {};
// ---------- Impulso Real ----------
F.habitacion = (g, t, o) => { pared(g, '#2A2230', '#3A2C28'); piso(g, '#4A362A', true);
  ventana(g, 1180, 430, 360, 470, o.luz || 'noche', t);
  rect(g, 120, 560, 260, 16, '#4A3A30', 4); [['#FF6A3D', 60], ['#E9E3D8', 70], ['#3BA9FF', 55], ['#F2C14E', 64]].forEach(([c, h], k) => rect(g, 140 + k * 34, 560 - h, 28, h, c, 3));
  rect(g, 470, 520, 210, 260, '#1E1A18', 6); rect(g, 484, 534, 182, 232, '#3A4A63', 4); rect(g, 520, 600, 110, 80, '#FF6A3D', 40);  // cuadro
  // cama (de lado) — cabecera a la derecha, junto al buró
  rect(g, 700, 1110, 44, 400, '#5A3E2E', 8); rect(g, -240, 1300, 960, 130, '#6B4A36', 10); rect(g, -230, 1250, 940, 80, '#E9E3D8', 18);
  rect(g, 500, 1205, 190, 72, '#F4F1EA', 30); rect(g, -230, 1300, 30, 210, '#5A3E2E', 6);
  // buró y lámpara
  rect(g, 770, 1300, 200, 200, '#4A3528', 8); rect(g, 782, 1350, 176, 6, 'rgba(0,0,0,.25)'); rect(g, 900, 1180, 20, 120, '#8A6A4A'); g.fillStyle = '#E8C58A'; g.beginPath(); g.moveTo(860, 1190); g.lineTo(960, 1190); g.lineTo(935, 1120); g.lineTo(885, 1120); g.fill();
  if (o.lampara !== false) luzCalida(g, 910, 1180, 520, 0.42);
};
F.escritorio = (g, t, o) => { pared(g, '#231E26', '#33282A'); piso(g, '#3E2E26', true); ventana(g, 1150, 380, 380, 460, o.luz || 'noche', t);
  rect(g, 80, 520, 300, 16, '#4A3A30', 4); [['#E9E3D8', 66], ['#2F6F73', 58], ['#FF6A3D', 70]].forEach(([c, h], k) => rect(g, 100 + k * 34, 520 - h, 28, h, c, 3));
  rect(g, 250, 1240, 900, 34, '#6B4A36', 6); rect(g, 290, 1274, 26, 230, '#4A3528'); rect(g, 1080, 1274, 26, 230, '#4A3528');
  rect(g, 980, 1130, 26, 110, '#2A2A2E'); g.fillStyle = '#2A2A2E'; g.beginPath(); g.moveTo(960, 1140); g.lineTo(1060, 1100); g.lineTo(1050, 1080); g.fill(); luzCalida(g, 1040, 1140, 420, 0.4);
  rect(g, 340, 1190, 60, 50, '#3A6B4A', 12); circ(g, 370, 1170, 34, '#4E8A5E'); };
F.sala = (g, t, o) => { pared(g, '#262028', '#352A28'); piso(g, '#4A3A30', true); ventana(g, -200, 420, 360, 460, o.luz || 'noche', t);
  rect(g, 250, 1220, 760, 200, '#5A4636', 40); rect(g, 230, 1130, 800, 150, '#6B5442', 50); rect(g, 210, 1240, 90, 200, '#6B5442', 30); rect(g, 960, 1240, 90, 200, '#6B5442', 30); rect(g, 280, 1420, 20, 80, '#2A2118'); rect(g, 960, 1420, 20, 80, '#2A2118');
  rect(g, 1260, 1150, 26, 350, '#2A2A2E'); g.fillStyle = '#E8C58A'; g.beginPath(); g.moveTo(1210, 1160); g.lineTo(1340, 1160); g.lineTo(1310, 1070); g.lineTo(1240, 1070); g.fill(); luzCalida(g, 1275, 1140, 560, 0.38); };
F.cocina = (g, t, o) => { pared(g, '#232226', '#2E2A28'); piso(g, '#3A3430', false);
  g.strokeStyle = 'rgba(255,255,255,.04)'; g.lineWidth = 3; for (let y = 760; y < 1180; y += 70) { g.beginPath(); g.moveTo(-600, y); g.lineTo(2200, y); g.stroke(); }
  rect(g, -400, 1180, 1100, 30, '#5A4A40', 4); rect(g, -400, 1210, 1100, 290, '#3E3A38', 4); for (let k = 0; k < 4; k++) { rect(g, -380 + k * 270, 1230, 250, 250, '#46413E', 8); rect(g, -280 + k * 270, 1250, 60, 10, '#8A847C', 4); }
  rect(g, 820, 620, 420, 880, '#D9DCE2', 24); rect(g, 820, 960, 420, 10, '#B9BEC8'); rect(g, 1190, 700, 18, 180, '#9AA1AD', 8); rect(g, 1190, 1020, 18, 220, '#9AA1AD', 8); luzCalida(g, 400, 700, 700, 0.3); };
F.calle = (g, t, o) => { const luz = o.luz || 'amanecer'; cielo(g, -1600, -800, 4400, 1700, luz, t); ciudad(g, -1600, 300, 4400, 700, luz === 'dia' ? '#8A9BB2' : '#2A2440', luz === 'noche' ? 'rgba(255,200,110,.7)' : null, 1);
  ciudad(g, -1600, 520, 4400, 620, luz === 'dia' ? '#6B7C94' : '#1C1830', luz === 'noche' ? 'rgba(255,200,110,.8)' : 'rgba(255,190,120,.35)', 11);
  rect(g, -1600, 1140, 4400, 360, '#3A3436'); rect(g, -1600, 1500, 4400, 700, '#2A2628'); for (let x = -1600; x < 2800; x += 180) rect(g, x, 1500, 6, 700, 'rgba(0,0,0,.25)');
  for (let x = -1400; x < 2800; x += 700) { rect(g, x, 820, 14, 680, '#1A1A1E'); rect(g, x - 40, 820, 60, 14, '#1A1A1E'); if (luz === 'noche') luzCalida(g, x - 20, 840, 300, 0.5); }
  if (luz === 'amanecer') luzCalida(g, 1500, 700, 1600, 0.35, 'rgba(255,170,90,.45)'); };
F.oficina = (g, t, o) => { pared(g, '#22262E', '#2C2C30'); piso(g, '#34343A', false); ventana(g, -100, 380, 1400, 520, o.luz || 'tarde', t);
  for (let k = 0; k < 3; k++) { const x = -300 + k * 700; rect(g, x, 1220, 560, 28, '#4A4E58', 4); rect(g, x + 30, 1248, 18, 252, '#2A2D33'); rect(g, x + 510, 1248, 18, 252, '#2A2D33'); rect(g, x + 180, 1080, 200, 130, '#15171C', 8); rect(g, x + 192, 1092, 176, 106, '#2B3A55', 4); rect(g, x + 270, 1210, 20, 12, '#15171C'); }
  luzCalida(g, 700, 600, 1100, 0.2); };
F.gimnasio = (g, t, o) => { pared(g, '#1E1E22', '#2A2626'); piso(g, '#26262A', false); rect(g, -1600, 1500, 4400, 30, '#3A3A3E');
  rect(g, 200, 500, 900, 520, '#2E3440', 6); rect(g, 214, 514, 872, 492, '#3E4A5E', 4);  // espejo
  rect(g, -200, 1200, 600, 18, '#5A5A60', 4); for (let k = 0; k < 5; k++) { circ(g, -150 + k * 120, 1180, 40 - k * 3, '#18181C'); circ(g, -150 + k * 120, 1180, 14, '#5A5A60'); }
  rect(g, 900, 1330, 400, 40, '#B3261E', 10); rect(g, 960, 1370, 20, 130, '#2A2A2E'); rect(g, 1220, 1370, 20, 130, '#2A2A2E'); luzCalida(g, 600, 400, 900, 0.3); };
F.cafeteria = (g, t, o) => { pared(g, '#2A2220', '#3A2A24'); piso(g, '#4A3A30', true); rect(g, -500, 1100, 900, 40, '#7A5A40', 4); rect(g, -500, 1140, 900, 360, '#4A3528');
  rect(g, -400, 520, 600, 380, '#1A1E1A', 10); ['CAFÉ', 'PAN', 'TÉ'].forEach((s, k) => { g.fillStyle = '#E9E3D8'; g.font = '800 46px MB'; g.textAlign = 'left'; g.fillText(s, -360, 600 + k * 100); });
  for (let k = 0; k < 3; k++) { const x = 650 + k * 420; rect(g, x, 1260, 260, 20, '#6B4A36', 8); rect(g, x + 120, 1280, 20, 220, '#2A2118'); seg(g, x + 130, 0, x + 130, 760, 3, '#111'); g.fillStyle = '#E8A93A'; g.beginPath(); g.moveTo(x + 80, 820); g.lineTo(x + 180, 820); g.lineTo(x + 150, 760); g.lineTo(x + 110, 760); g.fill(); luzCalida(g, x + 130, 830, 360, 0.45); } };
F.escuela = (g, t, o) => { pared(g, '#22282A', '#2E302C'); piso(g, '#3A3430', true); rect(g, 100, 500, 1000, 520, '#5A4636', 10); rect(g, 120, 520, 960, 480, '#1F3A2E', 6);
  g.strokeStyle = 'rgba(255,255,255,.7)'; g.lineWidth = 5; g.beginPath(); g.moveTo(200, 640); g.lineTo(520, 640); g.moveTo(200, 720); g.lineTo(700, 720); g.stroke();
  for (let k = 0; k < 3; k++) { rect(g, -200 + k * 560, 1280, 380, 26, '#8A6A4A', 4); rect(g, -180 + k * 560, 1306, 16, 194, '#3A3A3E'); rect(g, 140 + k * 560, 1306, 16, 194, '#3A3A3E'); } luzCalida(g, 600, 500, 900, 0.25); };
F.transporte = (g, t, o) => { pared(g, '#2A2C32', '#22242A'); for (let k = 0; k < 4; k++) { const x = -600 + k * 600; rect(g, x, 520, 520, 380, '#141820', 20); g.save(); g.beginPath(); g.roundRect(x + 10, 530, 500, 360, 16); g.clip();
    cielo(g, x, 530, 520, 360, o.luz || 'tarde', t); ciudad(g, x - ((t * 600) % 900), 700, 1500, 200, '#2A3040', 'rgba(255,200,110,.6)', k * 5); g.restore(); }
  piso(g, '#3A3C42', false); for (let k = 0; k < 4; k++) rect(g, -500 + k * 600, 1180, 360, 200, '#B3261E', 30); seg(g, 0, 0, 0, 1500, 14, '#C9CED6'); seg(g, 900, 0, 900, 1500, 14, '#C9CED6'); rect(g, -1600, 360, 4400, 14, '#C9CED6'); };
F.empresa = (g, t, o) => { pared(g, '#1E2228', '#2A2C30'); piso(g, '#4A4C52', false); g.save(); g.globalAlpha = 0.25; for (let x = -800; x < 2400; x += 260) rect(g, x, 300, 10, 1200, '#9FB3C8'); g.restore();
  rect(g, 300, 1180, 700, 320, '#E9E3D8', 10); rect(g, 300, 1180, 700, 30, '#FF6A3D', 6); rect(g, 380, 720, 540, 90, '#141820', 8); luzCalida(g, 650, 600, 900, 0.25); };
F.juntas = (g, t, o) => { pared(g, '#202428', '#2A2A2E'); piso(g, '#34363A', false); rect(g, 250, 480, 800, 460, '#101216', 10); rect(g, 270, 500, 760, 420, '#22303F', 6);
  [0.35, 0.55, 0.45, 0.8].forEach((h, k) => rect(g, 380 + k * 150, 880 - h * 300, 90, h * 300, k === 3 ? '#FF6A3D' : '#6E7E92', 6));
  rect(g, -300, 1300, 1900, 40, '#5A4636', 10); rect(g, -260, 1340, 1820, 30, '#3A2C24'); luzCalida(g, 650, 700, 900, 0.3); };

// ---------- Señor Fútbol ----------
function gente(g, x0, y0, w, filas, t, salta, col, seed) { for (let f = 0; f < filas; f++) { const y = y0 + f * 70, sz = 22 + f * 2; for (let x = x0 + (f % 2) * 30; x < x0 + w; x += 58) { const k = (seed || 0) + x * 0.37 + f * 13, b = salta ? Math.max(0, Math.sin(t * 9 + k)) * 14 * salta : Math.sin(t * 2 + k) * 2;
  const c = col && rnd(k) < 0.55 ? col : ['#E9E3D8', '#3B4A63', '#B3261E', '#F2C14E', '#2F6F73', '#121212'][Math.floor(rnd(k + 1) * 6)];
  rect(g, x - sz * 0.8, y - b, sz * 1.6, sz * 1.6, shade(c, -0.25), sz * 0.5); circ(g, x, y - b - sz * 0.6, sz * 0.62, ['#E9B48C', '#C98E64', '#8A5A3C', '#F0C3A0'][Math.floor(rnd(k + 2) * 4)]); } } }
P2.gente = gente;
function estadio(g, t, o, yG) { const gr = g.createLinearGradient(0, -800, 0, yG); gr.addColorStop(0, '#05070D'); gr.addColorStop(1, '#141A26'); g.fillStyle = gr; g.fillRect(-1600, -800, 4400, yG + 800);
  for (const x of [-500, 1600]) { rect(g, x, -400, 300, 120, '#E8EEF8', 10); luzCalida(g, x + 150, -340, 900, 0.5, 'rgba(230,240,255,.35)'); }
  g.save(); g.globalAlpha = 0.85; gente(g, -1600, yG - 560, 4400, 7, t, o.salta || 0, o.colorAfi || '#B5E12F', 3); g.restore();
  rect(g, -1600, yG - 70, 4400, 70, '#121418'); rect(g, -1600, yG - 70, 4400, 10, '#B5E12F'); }
function pasto(g, y, rayas) { const gr = g.createLinearGradient(0, y, 0, y + 1200); gr.addColorStop(0, '#2F7A3A'); gr.addColorStop(1, '#1D5A28'); g.fillStyle = gr; g.fillRect(-1600, y, 4400, 1400);
  if (rayas) { g.fillStyle = 'rgba(255,255,255,.05)'; for (let k = 0; k < 12; k++) g.fillRect(-1600, y + Math.pow(k, 1.6) * 22, 4400, 10 + k * 6); } }
F.estadio = (g, t, o) => { estadio(g, t, o, 1150); pasto(g, 1150, true); };
F.cancha_lado = (g, t, o) => { estadio(g, t, o, 1150); pasto(g, 1150, true); g.strokeStyle = 'rgba(255,255,255,.8)'; g.lineWidth = 8;
  const gx = o.porteriaX || 1700; g.beginPath(); g.moveTo(-1600, 1420); g.lineTo(2800, 1420); g.stroke(); circ(g, o.puntoX || 500, 1500, 10, '#FFFFFF');
  // portería de lado
  seg(g, gx, 1500, gx, 1030, 18, '#F4F4F0'); seg(g, gx, 1040, gx + 260, 1060, 14, '#F4F4F0'); seg(g, gx + 260, 1060, gx + 300, 1480, 8, '#C9CED6');
  g.strokeStyle = 'rgba(255,255,255,.35)'; g.lineWidth = 2; for (let k = 0; k < 14; k++) { g.beginPath(); g.moveTo(gx + k * 20, 1040 + k * 1.5); g.lineTo(gx + k * 22, 1500); g.stroke(); } };
F.porteria_frente = (g, t, o) => { estadio(g, t, o, 1080); pasto(g, 1080, true);
  const x0 = -220, x1 = 1300, top = 700, base = 1440; g.strokeStyle = 'rgba(255,255,255,.22)'; g.lineWidth = 2;
  for (let x = x0; x <= x1; x += 34) { g.beginPath(); g.moveTo(x, top); g.lineTo(x + (x - 540) * 0.08, base - 140); g.stroke(); } for (let y = top; y < base - 140; y += 34) { g.beginPath(); g.moveTo(x0, y); g.lineTo(x1, y); g.stroke(); }
  rect(g, x0 - 28, top - 28, x1 - x0 + 56, 30, '#F4F4F0', 8); rect(g, x0 - 28, top - 28, 30, base - top + 28, '#F4F4F0', 8); rect(g, x1 - 2, top - 28, 30, base - top + 28, '#F4F4F0', 8);
  g.strokeStyle = 'rgba(255,255,255,.85)'; g.lineWidth = 8; g.beginPath(); g.moveTo(-1600, base); g.lineTo(2800, base); g.stroke(); };
F.porteria_atras = (g, t, o) => {  // detrás del portero: la cancha hacia el delantero, en perspectiva
  const gr = g.createLinearGradient(0, -800, 0, 900); gr.addColorStop(0, '#05070D'); gr.addColorStop(1, '#141A26'); g.fillStyle = gr; g.fillRect(-1600, -800, 4400, 1700);
  g.save(); g.globalAlpha = 0.8; gente(g, -1600, 420, 4400, 5, t, o.salta || 0, '#C8102E', 9); g.restore(); rect(g, -1600, 840, 4400, 60, '#121418');
  const gr2 = g.createLinearGradient(0, 900, 0, 2400); gr2.addColorStop(0, '#1D5A28'); gr2.addColorStop(1, '#2F7A3A'); g.fillStyle = gr2; g.fillRect(-1600, 900, 4400, 1600);
  g.fillStyle = 'rgba(255,255,255,.05)'; for (let k = 0; k < 10; k++) g.fillRect(-1600, 900 + Math.pow(k, 1.7) * 18, 4400, 8 + k * 5);
  g.strokeStyle = 'rgba(255,255,255,.8)'; g.lineWidth = 6; g.beginPath(); g.moveTo(-60, 1080); g.lineTo(1140, 1080); g.lineTo(1600, 1700); g.moveTo(-60, 1080); g.lineTo(-520, 1700); g.stroke(); ell(g, 540, 1180, 16, 6, '#FFFFFF');
  g.lineWidth = 10; g.beginPath(); g.moveTo(-1600, 1880); g.lineTo(2800, 1880); g.stroke(); };
F.vestidor = (g, t, o) => { pared(g, '#1E2226', '#262A2E'); piso(g, '#3A3C40', false); for (let k = 0; k < 8; k++) { const x = -500 + k * 260; rect(g, x, 520, 240, 880, '#2E3A48', 8); rect(g, x + 20, 560, 200, 220, '#26303C', 6); rect(g, x + 180, 900, 12, 60, '#9AA1AD', 4);
    if (k % 2) { rect(g, x + 60, 600, 120, 150, '#F4F4F0', 20); g.fillStyle = '#121212'; g.font = '800 60px MB'; g.textAlign = 'center'; g.fillText(String([7, 10, 4, 9][k % 4]), x + 120, 700); } }
  rect(g, -600, 1300, 2400, 50, '#8A6A4A', 6); luzCalida(g, 540, 300, 1000, 0.25); };
F.tunel = (g, t, o) => { g.fillStyle = '#121418'; g.fillRect(-1600, -800, 4400, 3200); const cx = 540, cy = 1000;
  for (let k = 8; k >= 0; k--) { const s = 1 - k * 0.1; rect(g, cx - 700 * s, cy - 900 * s, 1400 * s, 1800 * s, shade('#3A3E44', -0.06 * k), 60 * s); }
  rect(g, cx - 180, cy - 300, 360, 520, '#E8F2FF', 20); luzCalida(g, cx, cy, 1100, 0.6, 'rgba(230,245,255,.5)'); piso(g, '#2A2C30', false); };
F.gradas = (g, t, o) => { g.fillStyle = '#0C0E14'; g.fillRect(-1600, -800, 4400, 3200); gente(g, -1600, 300, 4400, 18, t, o.salta || 0, o.colorAfi || '#B5E12F', 5); if (o.apaga) { g.fillStyle = `rgba(8,10,14,${o.apaga})`; g.fillRect(-1600, -800, 4400, 3200); } };  // apaga 0–1: oscurece a la afición para que resalten los personajes (18 dic)
F.prensa = (g, t, o) => { pared(g, '#1A1C22', '#22242A'); piso(g, '#2A2C30', false); for (let x = -800; x < 2200; x += 160) for (let y = 300; y < 1100; y += 120) { g.fillStyle = 'rgba(181,225,47,.18)'; g.font = '800 30px MB'; g.textAlign = 'center'; g.fillText('SF', x + ((y / 120) % 2) * 80, y); }
  rect(g, -200, 1180, 1500, 40, '#2E3440', 6); rect(g, -200, 1220, 1500, 280, '#22262E'); for (let k = 0; k < 3; k++) { seg(g, 420 + k * 90, 1180, 400 + k * 110, 1090, 6, '#2A2A2E'); circ(g, 400 + k * 110, 1080, 18, '#1A1A1E'); } };
F.entrenamiento = (g, t, o) => { cielo(g, -1600, -800, 4400, 1900, o.luz || 'tarde', t); g.fillStyle = '#1E3A22'; for (let x = -1600; x < 2800; x += 120) { g.beginPath(); g.ellipse(x, 1060, 90, 140, 0, Math.PI, 0); g.fill(); }
  pasto(g, 1080, true); g.strokeStyle = 'rgba(255,255,255,.5)'; g.lineWidth = 3; for (let x = -1600; x < 2800; x += 30) { g.beginPath(); g.moveTo(x, 900); g.lineTo(x, 1080); g.stroke(); }
  for (let k = 0; k < 6; k++) { const x = -100 + k * 260; g.fillStyle = '#FF6A3D'; g.beginPath(); g.moveTo(x - 26, 1440); g.lineTo(x + 26, 1440); g.lineTo(x, 1370); g.fill(); } };

// ---------- Deportivo La Cuota (SF 3.0, 15 dic 2026): cancha de tierra, malla ciclónica y sierra del desierto ----------
F.llano = (g, t, o) => { const luz = o.luz || 'tarde', at = luz === 'atardecer'; cielo(g, -1600, -800, 4400, 1960, luz, t);
  circ(g, o.solX || 860, at ? 900 : 420, 70, at ? '#FFD08A' : '#FFF3CF'); luzCalida(g, o.solX || 860, at ? 900 : 420, 620, 0.5);
  for (let k = 0; k < 4; k++) { const x = -900 + k * 760 + ((t * 7) % 760), y = 250 + rnd(k) * 260; g.save(); g.globalAlpha = 0.5; for (let j = 0; j < 4; j++) ell(g, x + j * 62, y - (j % 2) * 20, 78, 30, '#FFF6E8'); g.restore(); }
  const sierra = (y, h, c, sd) => { g.fillStyle = c; g.beginPath(); g.moveTo(-1600, 1160); for (let k = 0; k <= 22; k++) g.lineTo(-1600 + k * 200, y - h * (0.25 + 0.75 * rnd(k + sd)) * (0.7 + 0.3 * Math.sin(k * 0.9))); g.lineTo(2800, 1160); g.fill(); };
  sierra(1010, 270, at ? '#7A4A5E' : '#9A7F8E', 4); sierra(1080, 190, at ? '#5E3A4A' : '#8A6A62', 31);
  for (let k = 0; k < 15; k++) { const x = -1500 + k * 290 + rnd(k) * 90, h = 70 + rnd(k + 3) * 60, c = ['#D9A66B', '#C97B5A', '#8FB0B8', '#E3CFA4', '#B5655A'][k % 5]; rect(g, x, 1150 - h, 190, h, at ? shade(c, -0.3) : c); rect(g, x + 26, 1150 - h + 24, 34, 34, '#3A3440'); rect(g, x + 120, 1150 - h + 26, 38, h - 26, '#5A4A40'); circ(g, x + 160, 1150 - h - 14, 17, '#2E3036'); }
  // malla ciclónica
  g.strokeStyle = 'rgba(225,230,235,.42)'; g.lineWidth = 2; g.beginPath(); for (let x = -1800; x < 2900; x += 34) { g.moveTo(x, 850); g.lineTo(x + 330, 1180); g.moveTo(x + 330, 850); g.lineTo(x, 1180); } g.stroke();
  for (let x = -1560; x < 2800; x += 320) seg(g, x, 836, x, 1185, 12, '#AEB5BC'); seg(g, -1600, 846, 2800, 846, 9, '#AEB5BC');
  // tierra con pasto sintético gastado
  const gr = g.createLinearGradient(0, 1170, 0, 2100); gr.addColorStop(0, at ? '#B07A4E' : '#CFA06C'); gr.addColorStop(1, at ? '#7A4E30' : '#A87446'); g.fillStyle = gr; g.fillRect(-1600, 1170, 4400, 1500);
  for (let k = 0; k < 26; k++) { const y = 1200 + rnd(k) * 720; ell(g, -1500 + rnd(k + 40) * 4200, y, 120 + rnd(k + 7) * 190, 12 + (y - 1170) * 0.05, k % 3 ? 'rgba(96,128,62,.55)' : 'rgba(122,150,74,.45)'); }
  for (let k = 0; k < 70; k++) ell(g, -1550 + rnd(k + 90) * 4300, 1190 + rnd(k + 130) * 760, 5 + rnd(k) * 7, 3, 'rgba(90,58,34,.4)');
  g.save(); g.globalAlpha = 0.75; g.strokeStyle = '#F4EFE2'; g.lineWidth = 11; g.setLineDash([130, 14, 60, 26]); g.beginPath(); g.moveTo(-1600, 1300); g.lineTo(2800, 1300); g.stroke(); g.setLineDash([]); g.restore();
  if (o.porteriaX !== undefined) { const x = o.porteriaX; g.strokeStyle = 'rgba(255,255,255,.4)'; g.lineWidth = 2; g.beginPath(); for (let k = 0; k < 15; k++) { g.moveTo(x - 190 + k * 27, 905); g.lineTo(x - 180 + k * 26, 1280); } for (let k = 0; k < 13; k++) { g.moveTo(x - 190, 905 + k * 29); g.lineTo(x + 190, 905 + k * 29 + (k === 6 ? 16 : 0)); } g.stroke();
    seg(g, x - 196, 1300, x - 196, 900, 15, '#F4F1E8'); seg(g, x + 196, 1300, x + 196, 900, 15, '#F4F1E8'); seg(g, x - 196, 900, x + 196, 900, 15, '#F4F1E8'); seg(g, x - 196, 1170, x - 196, 1300, 15, '#A8643C'); } };

// baño de casa en la mañana, con la regadera abierta (Toño; 17 dic 2026). o: {agua: false apaga la regadera, vapor: false}
F.bano = (g, t, o) => { g.fillStyle = '#BFE3E0'; g.fillRect(-1600, -800, 4400, 2300); g.strokeStyle = 'rgba(255,255,255,.75)'; g.lineWidth = 5; g.beginPath(); for (let x = -1600; x < 2800; x += 96) { g.moveTo(x, -800); g.lineTo(x, 1500); } for (let y = -800; y < 1500; y += 96) { g.moveTo(-1600, y); g.lineTo(2800, y); } g.stroke();
  rect(g, -1600, 980, 4400, 34, '#4FA7A0'); rect(g, -1600, 1500, 4400, 700, '#8FA9AE'); g.strokeStyle = 'rgba(255,255,255,.35)'; g.lineWidth = 5; g.beginPath(); for (let k = 0; k < 24; k++) { g.moveTo(-1600 + k * 190, 1500); g.lineTo(-2300 + k * 250, 2200); } for (let y = 1580; y < 2200; y += 110) { g.moveTo(-1600, y); g.lineTo(2800, y); } g.stroke();
  // regadera y cortina
  rect(g, 1010, 420, 520, 1080, '#A6D3D0'); seg(g, 1400, 520, 1400, 900, 16, '#8A97A0'); seg(g, 1400, 520, 1230, 520, 16, '#8A97A0'); g.fillStyle = '#6E7A84'; g.beginPath(); g.moveTo(1185, 560); g.lineTo(1275, 560); g.lineTo(1250, 515); g.lineTo(1210, 515); g.fill();
  if (o.agua !== false) { g.strokeStyle = 'rgba(255,255,255,.85)'; g.lineWidth = 5; g.lineCap = 'round'; for (let k = 0; k < 26; k++) { const p = (t * 1.9 + rnd(k)) % 1, x = 1192 + (k % 9) * 10 + (k % 9 - 4) * 12 * p, y = 575 + p * 880; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (k % 9 - 4) * 0.8, y + 44); g.stroke(); } ell(g, 1230, 1480, 190, 20, 'rgba(255,255,255,.6)'); }
  seg(g, 930, 400, 1600, 400, 14, '#8A97A0'); for (let k = 0; k < 5; k++) { const x = 925 + k * 36 + Math.sin(t * 1.3 + k) * 4; g.fillStyle = k % 2 ? '#F2C14E' : '#F6D27A'; g.beginPath(); g.moveTo(x, 404); g.lineTo(x + 40, 404); g.lineTo(x + 46, 1440); g.lineTo(x - 4, 1440); g.fill(); }
  // lavabo y espejo
  rect(g, 60, 470, 330, 430, '#8A97A0', 26); rect(g, 78, 488, 294, 394, '#DDF1F2', 18); g.save(); g.globalAlpha = 0.7; g.strokeStyle = '#FFFFFF'; g.lineWidth = 16; g.beginPath(); g.moveTo(130, 720); g.lineTo(260, 560); g.moveTo(190, 770); g.lineTo(320, 610); g.stroke(); g.restore();
  rect(g, 170, 1150, 110, 350, '#E4ECEC', 10); rect(g, 50, 1070, 350, 100, '#F7FAF9', 40); seg(g, 225, 1070, 225, 1010, 14, '#8A97A0'); seg(g, 225, 1010, 265, 1020, 14, '#8A97A0'); rect(g, 320, 1010, 34, 62, '#FF6A3D', 6); seg(g, 334, 1010, 326, 965, 7, '#3BA9FF'); seg(g, 344, 1010, 356, 972, 7, '#F04E6E');
  if (o.vapor !== false) for (let k = 0; k < 9; k++) { const p = (t * 0.16 + k / 9) % 1; g.save(); g.globalAlpha = 0.3 * Math.sin(Math.PI * p); circ(g, 1180 - k * 70 + Math.sin(t + k) * 40, 1250 - p * 900, 90 + 90 * p, '#FFFFFF'); g.restore(); } };

// ---------- utilería ----------
const PR = P2.PROPS = {};
PR.alarma = (g, o, t, r) => { const suena = o.suena ? Math.sin(t * 60) * 5 : 0; g.save(); g.translate(suena, 0); circ(g, 0, -60, 58, '#C8352A'); circ(g, 0, -60, 46, '#F4F1EA'); circ(g, -40, -112, 18, '#C8352A'); circ(g, 40, -112, 18, '#C8352A'); rect(g, -40, -10, 14, 16, '#2A2A2E'); rect(g, 26, -10, 14, 16, '#2A2A2E');
  seg(g, 0, -60, 0, -92, 6, '#2A2A2E'); seg(g, 0, -60, 22, -60, 6, '#2A2A2E'); g.restore();
  if (o.suena) { g.strokeStyle = '#FFD86B'; g.lineWidth = 6; g.lineCap = 'round'; for (const s of [-1, 1]) for (let k = 0; k < 3; k++) { const a = (t * 8 + k) % 3; g.globalAlpha = 1 - a / 3; g.beginPath(); g.arc(0, -60, 80 + a * 22, s > 0 ? -0.6 : Math.PI - 0.6, s > 0 ? 0.6 : Math.PI + 0.6); g.stroke(); } g.globalAlpha = 1; } };
PR.laptop = (g, o, t) => { g.fillStyle = '#2A2C32'; g.beginPath(); g.moveTo(-170, 0); g.lineTo(170, 0); g.lineTo(150, -16); g.lineTo(-150, -16); g.fill(); rect(g, -150, -230, 300, 214, '#1A1C22', 10);
  rect(g, -136, -216, 272, 186, o.on === false ? '#0E1014' : '#1F2A3A', 4); if (o.on !== false) { const gl = g.createRadialGradient(0, -120, 10, 0, -120, 420); gl.addColorStop(0, 'rgba(120,180,255,.22)'); gl.addColorStop(1, 'rgba(120,180,255,0)'); g.fillStyle = gl; g.fillRect(-420, -540, 840, 840);
    if (o.texto) { g.fillStyle = '#FFFFFF'; g.font = '800 26px MB'; g.textAlign = 'center'; g.fillText(o.texto, 0, -160); } rect(g, -100, -120, 200, 12, '#3A4A63', 6); rect(g, -100, -96, 140, 12, '#3A4A63', 6); rect(g, -100, -66, 120, 26, '#FF6A3D', 13); } };
PR.telefono_mesa = (g, o, t) => { rect(g, -40, -14, 80, 14, '#18191D', 4); if (o.boca_arriba) { rect(g, -34, -12, 68, 8, '#7FC4FF', 2); } };
PR.calendario = (g, o, t, r, ctx) => { const MES = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC'];
  let m = o.mes || 0; if (o.de !== undefined) { const p = cl((t - ctx.t0) / Math.max(0.01, ctx.t1 - ctx.t0), 0, 1); m = Math.floor(lerp(o.de, o.a + 0.999, Math.pow(p, o.curva || 1))); }
  rect(g, -150, -360, 300, 360, '#F4F1EA', 12); rect(g, -150, -360, 300, 90, '#D9452B', 12); rect(g, -150, -290, 300, 20, '#D9452B');
  circ(g, -80, -360, 10, '#2A2A2E'); circ(g, 80, -360, 10, '#2A2A2E'); g.fillStyle = '#FFFFFF'; g.font = '800 50px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(MES[cl(m, 0, 11)], 0, -312);
  g.fillStyle = 'rgba(0,0,0,.25)'; for (let a = 0; a < 5; a++) for (let b = 0; b < 4; b++) { const d = a + b * 5; rect(g, -122 + a * 50, -250 + b * 58, 40, 46, d < (o.tachados || 0) ? 'rgba(217,69,43,.6)' : 'rgba(0,0,0,.06)', 4); }
  // hoja que se arranca al cambiar de mes
  if (o.de !== undefined) { const p = cl((t - ctx.t0) / Math.max(0.01, ctx.t1 - ctx.t0), 0, 1), x = lerp(o.de, o.a + 0.999, Math.pow(p, o.curva || 1)), f = x - Math.floor(x);
    if (f < 0.22 && m > o.de) { const q = f / 0.22; g.save(); g.translate(-150, -360); g.rotate(-q * 1.6); g.translate(q * -60, q * 420); g.globalAlpha = 1 - q; rect(g, 0, 0, 300, 360, '#F4F1EA', 12); rect(g, 0, 0, 300, 90, '#D9452B', 12); g.restore(); } } };
PR.lista = (g, o, t, r, ctx) => { const it = o.items || [], h = 120 + it.length * 92; g.save(); g.rotate(o.rot || -0.03); rect(g, -200, -h, 400, h, '#FFF6D8', 6); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(-60, -h - 14, 120, 26);
  g.fillStyle = '#2A2A2E'; g.font = '800 40px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.titulo || 'METAS', 0, -h + 60);
  it.forEach((s, k) => { const y = -h + 140 + k * 92; g.strokeStyle = '#2A2A2E'; g.lineWidth = 5; g.strokeRect(-165, y - 24, 46, 46); g.fillStyle = '#2A2A2E'; g.font = '700 36px MS'; g.textAlign = 'left'; g.fillText(s, -100, y);
    const ck = (o.checks || []).find(c => c.i === k); if (ck && t > ctx.at(ck)) { const p = ease((t - ctx.at(ck)) / 0.35); g.strokeStyle = '#2BB673'; g.lineWidth = 10; g.lineCap = 'round'; g.beginPath(); g.moveTo(-158, y); g.lineTo(-158 + 16 * Math.min(1, p * 2), y + 16 * Math.min(1, p * 2)); if (p > 0.5) g.lineTo(-142 + 40 * (p - 0.5) * 2, y + 16 - 46 * (p - 0.5) * 2); g.stroke(); } });
  g.restore(); };
PR.notif = (g, o, t, r) => { const p = ease(r / 0.35); if (r < 0) return; g.save(); g.globalAlpha = Math.min(1, p) * (o.fade ? cl(1 - (r - 1.2) / 0.4, 0, 1) : 1); g.translate(0, -r * 40); g.scale(p, p);
  rect(g, -120, -44, 240, 88, '#F4F1EA', 22); circ(g, -78, 0, 26, o.col || '#FF3B5C'); g.fillStyle = '#2A2A2E'; g.font = '800 30px MB'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(o.t || '+99', -40, 2);
  g.fillStyle = '#FFFFFF'; g.font = '800 28px MB'; g.textAlign = 'center'; g.fillText(o.ic || '♥', -78, 2); g.restore(); };
PR.reloj = (g, o, t, r) => { circ(g, 0, 0, 90, '#2A2A2E'); circ(g, 0, 0, 78, '#F4F1EA'); for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6; circ(g, Math.cos(a) * 62, Math.sin(a) * 62, 4, '#2A2A2E'); }
  const v = (o.vel || 0.2) * t + (o.hora || 0); seg(g, 0, 0, Math.cos(v / 12 * 6.283 - 1.57) * 40, Math.sin(v / 12 * 6.283 - 1.57) * 40, 9, '#2A2A2E'); seg(g, 0, 0, Math.cos(v * 6.283 - 1.57) * 60, Math.sin(v * 6.283 - 1.57) * 60, 5, '#D9452B'); circ(g, 0, 0, 7, '#2A2A2E'); };
PR.tenis = (g, o) => { for (const s of [-1, 1]) { g.save(); g.translate(s * 50, 0); rect(g, -40, -36, 84, 36, '#E8E4DC', 16); rect(g, -40, -8, 90, 10, '#FF6A3D', 5); g.restore(); } };
PR.puerta = (g, o, t) => { rect(g, -150, -560, 300, 560, '#1A1512', 6); const a = o.abierta ? ease(o.abierta) : 0; if (a > 0) { const gl = g.createLinearGradient(0, -560, 0, 0); gl.addColorStop(0, '#FFD08A'); gl.addColorStop(1, '#FF8A3D'); g.fillStyle = gl; g.fillRect(-140, -550, 280, 550); luzCalida(g, 0, -280, 700, 0.5 * a); }
  g.fillStyle = '#6B4A36'; g.beginPath(); g.moveTo(-140, -550); g.lineTo(-140 + 280 * (1 - a * 0.8), -550 - a * 30); g.lineTo(-140 + 280 * (1 - a * 0.8), a * 30); g.lineTo(-140, 0); g.fill(); };
PR.balon = (g, o, t, r) => { P2.balon(g, 0, -(o.radio || 24), o.radio || 24, t, 0); };
PR.taza = (g, o) => { rect(g, -26, -60, 52, 60, '#F4F1EA', 8); g.strokeStyle = '#F4F1EA'; g.lineWidth = 8; g.beginPath(); g.arc(30, -32, 14, -1.4, 1.4); g.stroke(); };
PR.pelota = (g, o) => { P2.pelota(g, 0, -(o.radio || 14), o.radio || 14); };  // pelota de béisbol
PR.monticulo = (g, o) => { const w = o.w || 520; ell(g, 0, 0, w / 2, 46, '#9A6B45'); ell(g, 0, -8, w / 2 - 30, 30, '#B07B50'); rect(g, -42, -22, 84, 12, '#F4F1EA', 3); };  // montículo del lanzador
PR.texto = (g, o) => { g.fillStyle = o.col || '#FFFFFF'; g.font = `800 ${o.size || 60}px MB`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.t || '', 0, 0); };
PR.silla = (g, o) => { const d = o.dir || 1, h = o.alto || 190; rect(g, -70, -h, 140, 22, '#2A2D35', 6); rect(g, -8, -h + 22, 16, h - 32, '#1A1A1E'); seg(g, -60, -10, 60, -10, 10, '#1A1A1E'); rect(g, -d * 80 - 12, -h - 230, 24, 250, '#2A2D35', 8); };
PR.cobija = (g, o) => { rect(g, 0, -(o.h || 110), o.w || 480, o.h || 110, o.c || '#3B4A63', 40); rect(g, 0, -(o.h || 110), o.w || 480, 26, shade(o.c || '#3B4A63', 0.15), 20); g.fillStyle = 'rgba(0,0,0,.15)'; for (let k = 1; k < 4; k++) g.fillRect(k * (o.w || 480) / 4, -(o.h || 110) + 30, 4, (o.h || 110) - 40); };
PR.nota = (g, o, t, r, ctx) => { const caida = o.caeEn ? Math.max(0, t - ctx.at(o.caeEn)) : o.cae ? Math.max(0, r - o.cae) : 0; g.save(); g.translate(0, caida * caida * 900); g.rotate((o.rot || 0) + caida * 2.5); g.globalAlpha = o.apagada ? 0.45 : 1; rect(g, -70, -70, 140, 140, o.c || '#FFD45A', 4); g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(-30, -78, 60, 18);
  g.fillStyle = '#2A2A2E'; g.font = `800 ${o.size || 30}px MB`; g.textAlign = 'center'; g.textBaseline = 'middle'; (o.t || '').split('\n').forEach((l, k, A) => g.fillText(l, 0, (k - (A.length - 1) / 2) * 34)); g.restore(); };
PR.mesa_centro = (g, o) => { const h = o.alto || 130; rect(g, -(o.w || 420) / 2, -h, o.w || 420, 30, '#6B4A36', 8); rect(g, -(o.w || 420) / 2 + 20, -h + 30, (o.w || 420) - 40, h - 30, '#4A3528', 6); };
PR.mesa = (g, o) => { rect(g, -(o.w || 600) / 2, -(o.alto || 260), o.w || 600, 30, '#6B4A36', 6); rect(g, -(o.w || 600) / 2 + 30, -(o.alto || 260) + 30, 22, (o.alto || 260) - 30, '#4A3528'); rect(g, (o.w || 600) / 2 - 52, -(o.alto || 260) + 30, 22, (o.alto || 260) - 30, '#4A3528'); };

PR.gota = (g, o, t, r) => { const y = ((r * 0.6) % 1) * 60; g.save(); g.globalAlpha = 1 - ((r * 0.6) % 1); g.fillStyle = '#BFE6FF'; g.beginPath(); g.moveTo(0, y - 22); g.quadraticCurveTo(14, y, 0, y + 8); g.quadraticCurveTo(-14, y, 0, y - 22); g.fill(); g.restore(); };
PR.estela = (g, o, t, r) => { g.save(); g.globalAlpha = 0.5; g.strokeStyle = '#FFFFFF'; g.lineWidth = 6; g.lineCap = 'round'; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(30 + k * 12, -20 + k * 14); g.lineTo(120 + k * 26, -20 + k * 14); g.stroke(); } g.restore(); };
PR.cono = (g) => { g.fillStyle = '#FF6A3D'; g.beginPath(); g.moveTo(-26, 0); g.lineTo(26, 0); g.lineTo(0, -70); g.fill(); };

// ---------- más escenarios (historias de IR de otras épocas y del campo) ----------
F.pueblo = (g, t, o) => { cielo(g, -1600, -800, 4400, 1900, o.luz || 'atardecer', t);
  g.fillStyle = '#7A5A3C'; for (let x = -1600; x < 2800; x += 420) { g.beginPath(); g.ellipse(x, 1120, 380, 160, 0, Math.PI, 0); g.fill(); }
  for (let k = 0; k < 7; k++) { const x = -700 + k * 420, h = 220 + P2.rnd(k) * 160; rect(g, x, 1100 - h, 300, h + 40, ['#C9A27A', '#B88E66', '#D6B48C'][k % 3], 6); rect(g, x + 110, 1060 - 10, 70, 90, '#5A3E2E', 30); rect(g, x + 30, 1100 - h + 40, 50, 50, '#3A2A20', 4); }
  for (const x of [-300, 900, 1900]) { seg(g, x, 1500, x + 30, 900, 28, '#6B4A2E'); for (let k = 0; k < 6; k++) { g.save(); g.translate(x + 30, 900); g.rotate(-1.2 + k * 0.48); ell(g, 90, 0, 100, 22, '#3E6B3A'); g.restore(); } }
  const gr = g.createLinearGradient(0, 1100, 0, 2400); gr.addColorStop(0, '#C9A27A'); gr.addColorStop(1, '#7A5A3C'); g.fillStyle = gr; g.fillRect(-1600, 1100, 4400, 1300); luzCalida(g, 540, 700, 1300, 0.3); };
F.campo = (g, t, o) => { cielo(g, -1600, -800, 4400, 1900, o.luz || 'tarde', t); g.fillStyle = '#4E6B3A'; for (let x = -1600; x < 2800; x += 520) { g.beginPath(); g.ellipse(x, 1120, 480, 220, 0, Math.PI, 0); g.fill(); }
  const gr = g.createLinearGradient(0, 1100, 0, 2400); gr.addColorStop(0, '#6E8A3E'); gr.addColorStop(1, '#3E5A2A'); g.fillStyle = gr; g.fillRect(-1600, 1100, 4400, 1300);
  g.strokeStyle = 'rgba(255,255,255,.08)'; g.lineWidth = 4; for (let y = 1180; y < 2400; y += 70) { g.beginPath(); g.moveTo(-1600, y); g.lineTo(2800, y); g.stroke(); } };

// ---------- utilería para noticias y explicaciones ----------
// volado (Kevin, 18 dic 2026): moneda genérica dibujada. o: {radio, cara: 'sol'|'aguila' (cómo queda), vuelo: {s, at}, dur, n: medias vueltas, doble: true (dos soles)}
PR.moneda = (g, o, t, r, ctx) => { const R = o.radio || 60, t0 = o.vuelo ? ctx.at(o.vuelo) : t - 99, q = cl((t - t0) / (o.dur || 1), 0, 1), n = o.n || 8, a = (1 - q) * n * Math.PI, c = t < t0 ? 1 : Math.cos(a), sol = o.doble || (c >= 0) === ((o.cara || 'sol') === 'sol');
  g.save(); g.scale(1, Math.max(0.06, Math.abs(c))); circ(g, 0, 0, R, '#8A6A1E'); circ(g, 0, 0, R * 0.95, '#E9B93C'); circ(g, 0, 0, R * 0.8, '#F7D873'); g.strokeStyle = '#B98A22'; g.lineWidth = R * 0.05; g.beginPath(); g.arc(0, 0, R * 0.8, 0, 7); g.stroke();
  const os = '#8A5E12'; if (sol) { for (let k = 0; k < 12; k++) { const b = k * Math.PI / 6; g.fillStyle = os; g.beginPath(); g.moveTo(Math.cos(b - 0.13) * R * 0.42, Math.sin(b - 0.13) * R * 0.42); g.lineTo(Math.cos(b) * R * 0.7, Math.sin(b) * R * 0.7); g.lineTo(Math.cos(b + 0.13) * R * 0.42, Math.sin(b + 0.13) * R * 0.42); g.fill(); } circ(g, 0, 0, R * 0.38, os); circ(g, 0, 0, R * 0.33, '#F7C93E');
    circ(g, -R * 0.12, -R * 0.06, R * 0.045, os); circ(g, R * 0.12, -R * 0.06, R * 0.045, os); g.strokeStyle = os; g.lineWidth = R * 0.045; g.lineCap = 'round'; g.beginPath(); g.arc(0, R * 0.02, R * 0.16, 0.35, 2.8); g.stroke(); }
  else { g.fillStyle = os; g.beginPath(); g.moveTo(0, -R * 0.42); g.quadraticCurveTo(R * 0.5, -R * 0.55, R * 0.66, -R * 0.08); g.quadraticCurveTo(R * 0.36, -R * 0.1, R * 0.16, R * 0.2); g.lineTo(R * 0.12, R * 0.56); g.lineTo(-R * 0.12, R * 0.56); g.lineTo(-R * 0.16, R * 0.2); g.quadraticCurveTo(-R * 0.36, -R * 0.1, -R * 0.66, -R * 0.08); g.quadraticCurveTo(-R * 0.5, -R * 0.55, 0, -R * 0.42); g.fill(); }
  g.save(); g.globalAlpha = 0.45; g.rotate(-0.6); ell(g, 0, -R * 0.62, R * 0.4, R * 0.08, '#FFFFFF'); g.restore(); g.restore(); };
// pizarrón del Profe Tacho (18 dic 2026): media cancha de fútbol 7 vista desde arriba, portería arriba. Coordenadas en % del pizarrón.
// o: {w, h, jug: [{id, x, y, c, t}], balon: [x, y], pasos: [{s, at, dur, pos: {id: [x, y]}, balon: [x, y], flecha: [[x, y], [x, y]], col, pase: true (punteada)}]}
PR.pizarron = (g, o, t, r, ctx) => { const w = o.w || 840, h = o.h || 700, X = x => -w / 2 + 30 + (w - 60) * x / 100, Y = y => -h / 2 + 30 + (h - 60) * y / 100;
  rect(g, -w / 2 - 22, -h / 2 - 22, w + 44, h + 44, '#7A5230', 14); rect(g, -w / 2, -h / 2, w, h, '#1F4A36', 4); g.save(); g.globalAlpha = 0.1; for (let k = 0; k < 9; k++) ell(g, -w / 2 + 60 + rnd(k) * (w - 120), -h / 2 + 50 + rnd(k + 4) * (h - 100), 130, 22, '#FFFFFF', -0.3); g.restore();
  g.strokeStyle = 'rgba(240,245,238,.85)'; g.lineWidth = 6; g.strokeRect(X(0), Y(0), X(100) - X(0), Y(100) - Y(0)); g.strokeRect(X(24), Y(0), X(76) - X(24), Y(34) - Y(0)); rect(g, X(39), Y(0) - 20, X(61) - X(39), 18, '#F4F1E8', 3); g.beginPath(); g.arc(X(50), Y(100), 96, Math.PI, 0); g.stroke(); circ(g, X(50), Y(25), 7, '#F4F1E8');
  const pos = {}; let b = (o.balon || [50, 50]).slice(); (o.jug || []).forEach(j => { pos[j.id] = [j.x, j.y]; });
  for (const p of (o.pasos || [])) { const t0 = ctx.at(p); if (t < t0) break; const q = ease((t - t0) / (p.dur || 0.6)); for (const id in (p.pos || {})) pos[id] = [lerp(pos[id][0], p.pos[id][0], q), lerp(pos[id][1], p.pos[id][1], q)]; if (p.balon) b = [lerp(b[0], p.balon[0], q), lerp(b[1], p.balon[1], q)];
    if (p.flecha) { const [a, c] = p.flecha, x0 = X(a[0]), y0 = Y(a[1]), x1 = lerp(x0, X(c[0]), q), y1 = lerp(y0, Y(c[1]), q), an = Math.atan2(Y(c[1]) - y0, X(c[0]) - x0); g.strokeStyle = g.fillStyle = p.col || '#C4F52B'; g.lineWidth = 10; g.lineCap = 'round'; if (p.pase) g.setLineDash([20, 20]); g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); g.setLineDash([]); g.beginPath(); g.moveTo(x1 + Math.cos(an) * 26, y1 + Math.sin(an) * 26); g.lineTo(x1 + Math.cos(an + 2.3) * 24, y1 + Math.sin(an + 2.3) * 24); g.lineTo(x1 + Math.cos(an - 2.3) * 24, y1 + Math.sin(an - 2.3) * 24); g.fill(); } }
  (o.jug || []).forEach(j => { const [x, y] = pos[j.id]; circ(g, X(x), Y(y), 35, '#10241A'); circ(g, X(x), Y(y), 30, j.c || '#C8202B'); if (j.t) { g.fillStyle = j.ct || '#FFFFFF'; g.font = '800 28px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(j.t, X(x), Y(y) + 2); } });
  circ(g, X(b[0]) , Y(b[1]), 26, '#10241A'); circ(g, X(b[0]), Y(b[1]), 22, '#FFFFFF'); circ(g, X(b[0]), Y(b[1]), 8, '#111111'); };
PR.marcador = (g, o, t) => { const w = o.w || 620; rect(g, -w / 2, -170, w, 170, 'rgba(12,12,14,.92)', 22); g.strokeStyle = o.col || '#B5E12F'; g.lineWidth = 4; g.beginPath(); g.roundRect(-w / 2, -170, w, 170, 22); g.stroke();
  const eq = (x, n, c) => { rect(g, x - 120, -140, 240, 50, c || '#3B4A63', 12); g.fillStyle = '#FFFFFF'; g.font = '800 30px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(n || '', x, -114); };
  eq(-w / 4 - 20, o.local, o.cl); eq(w / 4 + 20, o.visita, o.cv); g.fillStyle = '#FFFFFF'; g.font = '800 72px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(`${o.gl ?? 0}  -  ${o.gv ?? 0}`, 0, -48);
  if (o.min) { g.fillStyle = o.col || '#B5E12F'; g.font = '800 26px MB'; g.fillText(o.min, 0, -150); } };
PR.pantalla = (g, o, t, r) => { const f = o.filas || [], w = o.w || 640, h = 110 + f.length * 70; rect(g, -w / 2, -h, w, h, '#0E1218', 18); g.strokeStyle = o.col || '#FF6A3D'; g.lineWidth = 5; g.beginPath(); g.roundRect(-w / 2, -h, w, h, 18); g.stroke();
  g.fillStyle = o.col || '#FF6A3D'; g.font = '800 34px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.titulo || '', 0, -h + 50);
  f.forEach((fila, k) => { const p = cl((r - 0.15 - k * 0.18) / 0.25, 0, 1); if (p <= 0) return; g.save(); g.globalAlpha = p; const y = -h + 110 + k * 70; if (o.marca === k) rect(g, -w / 2 + 14, y - 30, w - 28, 60, 'rgba(255,255,255,.12)', 10);
    g.fillStyle = '#FFFFFF'; g.font = '700 32px MS'; g.textAlign = 'left'; g.fillText(fila[0], -w / 2 + 34, y); g.textAlign = 'right'; g.font = '800 34px MB'; g.fillStyle = o.marca === k ? (o.col || '#FF6A3D') : '#FFFFFF'; g.fillText(String(fila[1] ?? ''), w / 2 - 34, y); g.restore(); }); };
PR.cartel = (g, o) => { g.font = `800 ${o.size || 44}px MB`; const w = g.measureText(o.t || '').width + 60, h = (o.size || 44) * 1.8; g.save(); g.rotate(o.rot || 0); rect(g, -w / 2, -h, w, h, o.c || '#F4F1EA', 10);
  g.fillStyle = o.tc || '#2A2A2E'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.t || '', 0, -h / 2 + 2); g.restore(); };
PR.guitarra = (g) => { g.save(); g.rotate(-0.5); ell(g, 0, 0, 70, 90, '#B5652E'); ell(g, 0, -60, 54, 60, '#B5652E'); circ(g, 0, -20, 22, '#2A1A10'); rect(g, -10, -260, 20, 200, '#5A3A20', 4); rect(g, -16, -290, 32, 40, '#3A2418', 6); g.restore(); };
PR.trofeo = (g) => { g.fillStyle = '#F2C14E'; g.beginPath(); g.moveTo(-70, -260); g.lineTo(70, -260); g.quadraticCurveTo(66, -150, 0, -130); g.quadraticCurveTo(-66, -150, -70, -260); g.fill(); rect(g, -14, -132, 28, 70, '#E0AE3A'); rect(g, -60, -64, 120, 64, '#3A2A1E', 8); };
F.comedor = (g, t, o) => { pared(g, '#2A2224', '#3A2C28'); piso(g, '#4A3A30', true); ventana(g, -260, 420, 360, 460, o.luz || 'noche', t);
  rect(g, 1180, 560, 220, 280, '#1E1A18', 6); rect(g, 1194, 574, 192, 252, '#5A4A3A', 4); circ(g, 1290, 680, 50, '#C9A27A'); rect(g, 1240, 730, 100, 90, '#7A2335', 30);  // retrato
  seg(g, 560, 0, 560, 760, 4, '#111'); g.fillStyle = '#E8A93A'; g.beginPath(); g.moveTo(480, 860); g.lineTo(640, 860); g.lineTo(600, 760); g.lineTo(520, 760); g.fill();
  if (o.lampara !== false) luzCalida(g, 560, 880, 900, 0.45); };
F.espacio = (g, t) => { const gr = g.createLinearGradient(0, -800, 0, 2600); gr.addColorStop(0, '#05060E'); gr.addColorStop(1, '#151A33'); g.fillStyle = gr; g.fillRect(-1600, -800, 4400, 3400);
  for (let k = 0; k < 260; k++) circ(g, -1600 + rnd(k) * 4400, -800 + rnd(k + 9) * 3400, 1 + rnd(k + 3) * 2.2, `rgba(255,255,255,${0.3 + 0.5 * Math.abs(Math.sin(t * 1.5 + k))})`); };
// --- Agregados 10 dic 2026 (agente IR): tierra (corte con túnel y viajero), hoyo, plato, regalo, foquitos ---
PR.tierra = (g, o, t, r) => { const R = o.radio || 420, k = R / 6371;
  const gl = g.createRadialGradient(0, 0, 10, 0, 0, R * 1.35); gl.addColorStop(0, 'rgba(255,170,80,.35)'); gl.addColorStop(1, 'rgba(255,140,60,0)'); g.fillStyle = gl; g.fillRect(-R * 1.4, -R * 1.4, R * 2.8, R * 2.8);
  circ(g, 0, 0, R, '#2F6FB0'); for (let a = 0; a < 6; a++) { g.strokeStyle = '#4E8A5E'; g.lineWidth = 16; g.beginPath(); g.arc(0, 0, R - 8, a * 1.05 + 0.2, a * 1.05 + 0.2 + 0.25 + P2.rnd(a) * 0.4); g.stroke(); }
  circ(g, 0, 0, R - 16, '#7A4A2E'); circ(g, 0, 0, R - 30, '#C8562A'); circ(g, 0, 0, 3485 * k, '#F08A2E');
  const gc = g.createRadialGradient(0, 0, 5, 0, 0, 1220 * k * 1.6); gc.addColorStop(0, '#FFF6D0'); gc.addColorStop(0.6, '#FFD45A'); gc.addColorStop(1, '#F08A2E'); g.fillStyle = gc; g.beginPath(); g.arc(0, 0, 1220 * k * 1.6, 0, 7); g.fill();
  circ(g, 0, 0, 1220 * k, `rgba(255,250,220,${0.75 + 0.2 * Math.sin(t * 3)})`);
  if (o.tunel !== false) { rect(g, -13, -R - 6, 26, R * 2 + 12, '#0B0A0E', 6); g.strokeStyle = 'rgba(255,230,180,.35)'; g.lineWidth = 2; g.strokeRect(-13, -R - 6, 26, R * 2 + 12); }
  if (o.etiquetas) { g.font = '800 30px MB'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.font = '800 40px MB'; [['MANTO', (R - 30 + 3485 * k) / 2], ['NÚCLEO', 1220 * k * 1.6 + 40]].forEach(([s, d]) => { g.lineWidth = 6; g.strokeStyle = 'rgba(20,10,5,.8)'; g.strokeText(s, 30, -d); g.fillStyle = '#FFFFFF'; g.fillText(s, 30, -d); }); }
  const v = o.viajero; if (v) { const t0 = v.t0 || 0, per = v.per || 3; let y = -R - 34;
    if (r > t0) { let u = (r - t0) / per; if (v.vueltas) u = Math.min(u, v.vueltas); y = -(R + 34) * Math.cos(Math.PI * u); }
    for (let k2 = 1; k2 < 6 && r > t0; k2++) { const u2 = Math.max(0, (r - t0 - k2 * 0.05) / per), y2 = -(R + 34) * Math.cos(Math.PI * (v.vueltas ? Math.min(u2, v.vueltas) : u2)); circ(g, 0, y2, 12 - k2 * 1.6, `rgba(255,210,120,${0.5 - k2 * 0.08})`); }
    circ(g, 0, y - 18, 12, '#E9B48C'); rect(g, -10, y - 6, 20, 30, v.c || '#3B6FD8', 8); }
};
PR.hoyo = (g, o) => { const w = o.w || 300, h = o.h || 70; ell(g, 0, 0, w / 2 + 30, h / 2 + 12, '#5A3E2E'); ell(g, 0, 0, w / 2, h / 2, '#050406');
  const gr = g.createRadialGradient(0, 0, 4, 0, 0, w / 2); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(1, 'rgba(40,28,20,.6)'); g.fillStyle = gr; g.beginPath(); g.ellipse(0, 0, w / 2, h / 2, 0, 0, 7); g.fill();
  if (o.tierra !== false) { ell(g, w / 2 + 70, -10, 70, 34, '#6B4A2E'); ell(g, w / 2 + 60, -24, 46, 22, '#7A5A3A'); } };
PR.plato = (g, o) => { ell(g, 0, -8, 62, 16, '#F4F1EA'); ell(g, 0, -10, 42, 10, '#DDD6C8'); if (o.comida !== false) { ell(g, -8, -16, 22, 9, o.comida || '#B5553F'); ell(g, 14, -14, 14, 7, '#E8C58A'); } };
PR.regalo = (g, o) => { const c = o.c || '#D9452B'; rect(g, -55, -90, 110, 90, c, 6); rect(g, -62, -104, 124, 22, shade(c, 0.1), 5); rect(g, -9, -104, 18, 104, '#F2C14E'); ell(g, -22, -112, 22, 12, '#F2C14E', -0.4); ell(g, 22, -112, 22, 12, '#F2C14E', 0.4); circ(g, 0, -108, 9, '#E0AE3A'); };
PR.foquitos = (g, o, t) => { const w = o.w || 1200, n = Math.floor(w / 70), cols = ['#FF4B4B', '#FFD45A', '#3BA9FF', '#7FD6A8', '#FF9A3D'];
  g.strokeStyle = '#1A1A1E'; g.lineWidth = 3; g.beginPath(); for (let k = 0; k <= n; k++) { const x = k * w / n, y = Math.sin(Math.PI * ((k % 4) / 4)) * (o.caida || 36); k ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke();
  for (let k = 0; k < n; k++) { const x = (k + 0.5) * w / n, y = Math.sin(Math.PI * (((k + 0.5) % 4) / 4)) * (o.caida || 36) + 16, on = o.apagados ? 0.25 : (0.55 + 0.45 * Math.sin(t * 3 + k * 1.7)); const c = cols[k % 5];
    luzCalida(g, x, y, 46, 0, `rgba(255,220,150,${0.35 * on})`); g.globalAlpha = 0.35 + 0.65 * on; ell(g, x, y, 9, 13, c); g.globalAlpha = 1; } };

// --- Agregados 11 dic 2026 (agente IR): piñata de 7 picos, monoplaza, maleta y fondo pista ---
PR.pinata = (g, o, t, r, ctx) => { const L = o.cuerda || 700, cols = ['#FF4B6E', '#FFD45A', '#3BA9FF', '#7FD6A8', '#FF9A3D', '#B57BFF', '#FF6A3D'];
  let ang = Math.sin(t * 1.7) * (o.mece ?? 0.08);
  (o.golpes || []).forEach(c => { const d = t - ctx.at(c); if (d > 0) ang += 0.32 * Math.exp(-2.5 * d) * Math.sin(d * 9); });
  const tr = o.rompe ? t - ctx.at(o.rompe) : -1, piso = o.piso || 620;
  g.save(); g.translate(0, -L); g.rotate(ang); seg(g, 0, -1400, 0, L - 80, 5, '#C9B48A'); g.translate(0, L);
  const R = 92, picos = k => -Math.PI / 2 + (k + 0.5) * 2 * Math.PI / 7;
  const cono = (k, c) => { g.save(); g.rotate(picos(k) + Math.PI / 2); g.fillStyle = c; g.beginPath(); g.moveTo(-36, -R + 12); g.lineTo(36, -R + 12); g.lineTo(0, -R - 150); g.closePath(); g.fill();
    g.fillStyle = 'rgba(255,255,255,.18)'; g.beginPath(); g.moveTo(0, -R + 12); g.lineTo(36, -R + 12); g.lineTo(0, -R - 150); g.fill();
    for (let j = 0; j < 4; j++) { const sw = Math.sin(t * 6 + k + j) * 8; seg(g, -6 + j * 4, -R - 148, -12 + j * 8 + sw, -R - 210 + j * 6, 7, cols[(k + j + 2) % 7]); } g.restore(); };
  if (tr < 0) { for (let k = 0; k < 7; k++) cono(k, cols[k]); circ(g, 0, 0, R, '#C8562A'); circ(g, 0, 0, R - 10, '#E9A04A');
    for (let j = 0; j < 6; j++) { g.strokeStyle = cols[j]; g.lineWidth = 9; g.beginPath(); g.arc(0, 0, R - 22 - j * 10, j, j + 2.2); g.stroke(); }
  } else { // se rompe: picos que salen volando y dulces que caen
    for (let k = 0; k < 7; k++) { const a = picos(k), v = 520 + P2.rnd(k) * 260, x = Math.cos(a) * v * tr, y = Math.sin(a) * v * tr + 900 * tr * tr; if (y > piso + 300) continue; g.save(); g.translate(x, Math.min(y, piso)); g.rotate(tr * (3 + k)); g.globalAlpha = cl(1 - (tr - 1.2) / 0.6, 0, 1); cono(k, cols[k]); g.restore(); }
    for (const sd of [-1, 1]) { g.save(); g.translate(sd * 260 * tr, Math.min(700 * tr * tr, piso)); g.rotate(sd * tr * 2); g.fillStyle = '#C8562A'; g.beginPath(); g.arc(0, 0, R, sd > 0 ? -1.57 : 1.57, sd > 0 ? 1.57 : 4.71); g.fill(); g.restore(); }
    for (let k = 0; k < 46; k++) { const a = -Math.PI * P2.rnd(k * 3.1), v = 200 + P2.rnd(k + 7) * 520, x = Math.cos(a) * v * tr * 0.8, y = Math.min(Math.sin(a) * v * tr + 1300 * tr * tr, piso - 10 + P2.rnd(k) * 20);
      g.save(); g.translate(x, y); g.rotate(k + tr * 4 * (y < piso - 12 ? 1 : 0)); const c = cols[k % 7]; if (k % 3) { rect(g, -14, -8, 28, 16, c, 6); seg(g, -22, 0, -12, 0, 5, shade(c, -0.2)); seg(g, 12, 0, 22, 0, 5, shade(c, -0.2)); } else circ(g, 0, 0, 13, k % 2 ? '#FFB13D' : '#C9E26B'); g.restore(); } }
  g.restore();
  const et = o.etiquetas; if (et && tr < 0) { const t0 = ctx.at(o.etqDe || { r: 0 }); et.forEach((s, k) => { const p = cl((t - t0 - k * (o.etqDt || 0.4)) / 0.25, 0, 1); if (p <= 0) return; const a = picos(k) + ang, d = R + 230;
    g.save(); g.globalAlpha = p; g.translate(Math.cos(a) * d, Math.sin(a) * d + (Math.sin(a) > 0.5 ? 40 : 0)); g.scale(0.7 + 0.3 * p, 0.7 + 0.3 * p); g.font = '800 46px MB'; const w = g.measureText(s).width + 36; rect(g, -w / 2, -34, w, 68, 'rgba(14,14,18,.9)', 14);
    g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, 0, 2); g.restore(); }); } };
PR.monoplaza = (g, o, t, r) => { const c = o.c || '#3B6FD8', c2 = o.c2 || '#F4F1EA', d = o.vel || 0;
  if (d) { g.save(); g.globalAlpha = 0.45; for (let k = 0; k < 5; k++) seg(g, -260 - k * 30 - ((t * 900 + k * 70) % 160), -40 - k * 14, -460 - k * 40, -40 - k * 14, 5, '#FFFFFF'); g.restore(); }
  g.fillStyle = c; g.beginPath(); g.moveTo(-230, -30); g.lineTo(-150, -58); g.lineTo(20, -62); g.lineTo(60, -96); g.lineTo(110, -96); g.lineTo(130, -60); g.lineTo(230, -44); g.lineTo(250, -26); g.lineTo(-230, -18); g.fill();
  rect(g, 196, -40, 70, 14, c2, 4); rect(g, -250, -104, 26, 76, '#1A1A1E', 4); rect(g, -270, -112, 80, 18, c, 4);   // alerón delantero y trasero
  circ(g, 85, -100, 22, o.casco || '#F2C14E'); rect(g, 60, -112, 40, 10, '#1A1A1E', 4); seg(g, 40, -98, 120, -104, 6, '#2A2A2E');  // casco y halo
  rect(g, -120, -54, 120, 14, c2, 6); if (o.num) { g.fillStyle = '#FFFFFF'; g.font = '800 34px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.num, -30, -42); }
  for (const x of [-170, 170]) { g.save(); g.translate(x, -30); circ(g, 0, 0, 34, '#141418'); circ(g, 0, 0, 16, '#5A5A60'); g.rotate(t * (d ? 30 : 0)); seg(g, -14, 0, 14, 0, 4, '#8A8A90'); g.restore(); } };
PR.maleta = (g, o) => { const c = o.c || '#3B4A63'; rect(g, -70, -170, 140, 170, c, 16); rect(g, -70, -120, 140, 10, shade(c, -0.25)); g.strokeStyle = '#1A1A1E'; g.lineWidth = 10; g.beginPath(); g.roundRect(-30, -205, 60, 40, 12); g.stroke(); circ(g, -45, 0, 10, '#1A1A1E'); circ(g, 45, 0, 10, '#1A1A1E'); };
F.pista = (g, t, o) => { cielo(g, -1600, -800, 4400, 1600, o.luz || 'noche', t);
  rect(g, -1600, 520, 4400, 480, '#151821'); gente(g, -1600, 580, 4400, 6, t, o.salta || 0, null, 3); rect(g, -1600, 990, 4400, 30, '#2A2D35');
  for (let x = -1400; x < 2800; x += 760) { rect(g, x, 160, 16, 400, '#2A2D35'); rect(g, x - 60, 130, 136, 46, '#3A3D45', 6); luzCalida(g, x + 8, 160, 520, 0.4, 'rgba(255,240,210,.35)'); }
  rect(g, -1600, 1020, 4400, 160, '#3E4048'); for (let x = -1600; x < 2800; x += 300) rect(g, x, 1060, 180, 60, 'rgba(255,255,255,.07)', 6);  // muro
  const sc = ((t * (o.vel || 0)) % 120); for (let x = -1600 - sc; x < 2800; x += 120) { rect(g, x, 1180, 60, 26, '#D9452B'); rect(g, x + 60, 1180, 60, 26, '#F4F1EA'); }
  const gr = g.createLinearGradient(0, 1206, 0, 2400); gr.addColorStop(0, '#3A3A40'); gr.addColorStop(1, '#1E1E22'); g.fillStyle = gr; g.fillRect(-1600, 1206, 4400, 1300);
  const sl = ((t * (o.vel || 0)) % 300); for (let x = -1600 - sl; x < 2800; x += 300) rect(g, x, 1640, 150, 12, 'rgba(255,255,255,.35)', 4);
  for (let x = -1600 - sc; x < 2800; x += 120) { rect(g, x, 1860, 60, 26, '#D9452B'); rect(g, x + 60, 1860, 60, 26, '#F4F1EA'); } };

// --- Agregados 12 dic 2026 (agente IR): cerro (Tepeyac: piedras, nopales y matorral), rosas, tilma (con imagen que aparece) y resplandor ---
F.cerro = (g, t, o) => { cielo(g, -1600, -800, 4400, 1900, o.luz || 'amanecer', t);
  g.fillStyle = '#8A6A48'; for (let x = -1600; x < 2800; x += 560) { g.beginPath(); g.ellipse(x + 200, 1140, 520, 200, 0, Math.PI, 0); g.fill(); }
  g.fillStyle = '#9C7A52'; g.beginPath(); g.moveTo(-900, 1180); g.quadraticCurveTo(540, 380, 2000, 1180); g.fill();
  const gr = g.createLinearGradient(0, 1100, 0, 2400); gr.addColorStop(0, '#A8845A'); gr.addColorStop(1, '#5E4630'); g.fillStyle = gr; g.fillRect(-1600, 1100, 4400, 1300);
  for (let k = 0; k < 14; k++) { const x = -800 + k * 230 + rnd(k) * 80, y = 1150 + rnd(k + 3) * 40; ell(g, x, y, 40 + rnd(k) * 40, 22 + rnd(k + 1) * 14, k % 2 ? '#6E5A48' : '#7E6A56'); }
  const nopal = (x, y, s) => { g.save(); g.translate(x, y); g.scale(s, s); g.fillStyle = '#4E7A3E'; [[0, -60, 34, 60, 0], [-38, -150, 26, 48, -0.4], [36, -140, 28, 50, 0.35], [0, -200, 22, 40, 0.1]].forEach(([a, b, w, h, r]) => { g.beginPath(); g.ellipse(a, b, w, h, r, 0, 7); g.fill(); });
    g.fillStyle = 'rgba(255,255,255,.35)'; for (let k = 0; k < 10; k++) circ(g, -40 + rnd(k + x) * 80, -220 + rnd(k + 2) * 200, 2.2, 'rgba(255,255,230,.5)'); g.restore(); };
  for (const [x, s] of [[-420, 1.1], [180, 0.8], [1060, 1.0], [1500, 1.2], [2100, 0.9]]) nopal(x, 1500, s);
  for (let k = 0; k < 22; k++) { const x = -900 + k * 170 + rnd(k + 9) * 60; for (let j = 0; j < 5; j++) seg(g, x, 1500, x - 30 + j * 15, 1440 - rnd(k + j) * 40, 4, '#6B5A34'); }
  luzCalida(g, 540, 700, 1200, 0.25); };
PR.rosas = (g, o, t, r, ctx) => { const n = o.n || 9, w = o.w || 360, t0 = o.brota ? ctx.at(o.brota) : -99;
  for (let k = 0; k < n; k++) { const x = -w / 2 + (k + 0.5) * w / n + (rnd(k) - 0.5) * 24, h = 70 + rnd(k + 4) * 90, p = ease(cl((t - t0 - k * 0.12) / 0.5, 0, 1)); if (p <= 0) continue;
    g.save(); g.translate(x, 0); g.scale(p, p); seg(g, 0, 0, (rnd(k) - 0.5) * 20, -h, 6, '#3E6B3A'); ell(g, 10, -h * 0.5, 18, 8, '#4E8A44', 0.5); ell(g, -10, -h * 0.35, 16, 7, '#4E8A44', -0.5);
    g.translate((rnd(k) - 0.5) * 20, -h); circ(g, 0, 0, 26, '#B8142E'); circ(g, 0, -2, 19, '#D42A44'); g.strokeStyle = '#8A0E22'; g.lineWidth = 3.5; g.beginPath(); g.arc(0, -2, 11, 0.3, 4.8); g.stroke(); g.beginPath(); g.arc(2, -3, 5, 1, 5.5); g.stroke(); g.restore(); } };
PR.resplandor = (g, o, t) => { const R = o.radio || 360; luzCalida(g, 0, 0, R * 2.2, 0.9, 'rgba(255,225,150,.75)'); g.save(); g.rotate(t * 0.15); for (let k = 0; k < 24; k++) { g.rotate(Math.PI / 12); g.fillStyle = `rgba(255,214,120,${0.18 + 0.12 * Math.sin(t * 2 + k)})`; g.beginPath(); g.moveTo(-14, 0); g.lineTo(14, 0); g.lineTo(0, -R * (0.8 + 0.3 * rnd(k))); g.fill(); } g.restore(); circ(g, 0, 0, R * 0.22, 'rgba(255,245,215,.9)'); };
PR.tilma = (g, o, t, r, ctx) => { const W = 420, H = 640; const ta = o.abre ? t - ctx.at(o.abre) : -1, ti = o.imagen ? t - ctx.at(o.imagen) : -1;
  // tela de ayate (fibra de maguey) con la costura al centro
  rect(g, -W / 2, -H, W, H, '#D9C7A2', 14); g.strokeStyle = 'rgba(120,95,60,.16)'; g.lineWidth = 2; for (let y = -H + 10; y < 0; y += 9) { g.beginPath(); g.moveTo(-W / 2 + 6, y); g.lineTo(W / 2 - 6, y + 3); g.stroke(); }
  seg(g, 0, -H + 6, 0, -6, 3, 'rgba(110,85,55,.45)'); g.strokeStyle = '#B9A47C'; g.lineWidth = 6; g.beginPath(); g.roundRect(-W / 2, -H, W, H, 14); g.stroke();
  if (ti > 0) { const p = cl(ti / 1.6, 0, 1); g.save(); g.globalAlpha = p; g.translate(0, -H / 2 + 10);
    for (let k = 0; k < 40; k++) { const a = k / 40 * Math.PI * 2; seg(g, Math.cos(a) * 120, Math.sin(a) * 200, Math.cos(a) * 170, Math.sin(a) * 262, 5, '#E7B53C'); }
    g.fillStyle = 'rgba(242,193,78,.55)'; g.beginPath(); g.ellipse(0, 0, 135, 225, 0, 0, 7); g.fill();
    g.fillStyle = '#D98A8A'; g.beginPath(); g.moveTo(-34, -120); g.lineTo(34, -120); g.lineTo(58, 170); g.lineTo(-58, 170); g.fill();  // túnica
    g.fillStyle = '#2F7F78'; g.beginPath(); g.moveTo(0, -178); g.quadraticCurveTo(-72, -120, -78, 180); g.lineTo(-40, 180); g.quadraticCurveTo(-36, -60, 0, -140); g.quadraticCurveTo(36, -60, 40, 180); g.lineTo(78, 180); g.quadraticCurveTo(72, -120, 0, -178); g.fill();  // manto
    for (let k = 0; k < 12; k++) { const sx = (k % 2 ? 1 : -1) * (48 + rnd(k) * 20), sy = -120 + k * 24; circ(g, sx, sy, 3.5, '#F2D27A'); }
    ell(g, -4, -136, 20, 25, '#C48A66', -0.2); rect(g, -10, -40, 20, 40, '#E9C9A8', 8);  // rostro y manos juntas
    g.fillStyle = '#2A2A30'; g.beginPath(); g.ellipse(0, 196, 70, 22, 0, 0, Math.PI); g.fill(); g.restore();
    if (ti < 1.2) { g.save(); g.globalAlpha = 1 - ti / 1.2; luzCalida(g, 0, -H / 2, 600, 0.9, 'rgba(255,240,200,.9)'); g.restore(); } }
  if (ta > 0) for (let k = 0; k < 16; k++) { const x = -150 + rnd(k) * 300 + (rnd(k + 2) - 0.5) * 120 * ta, y = Math.min(-H * 0.5 + 700 * ta * ta + rnd(k + 5) * 80, (o.piso || 120) - rnd(k) * 20);
    g.save(); g.translate(x, y); g.rotate(ta * (2 + rnd(k) * 3)); circ(g, 0, 0, 22, '#B8142E'); circ(g, 0, -2, 15, '#D42A44'); ell(g, 18, 8, 14, 6, '#4E8A44', 0.4); g.restore(); } };

// --- Agregados 13 dic 2026 (agente IR): bosque (cordillera azul con pinos; tormenta y lluvia), trinchera (frente de 1914: lodo, nieve, alambre),
//     rayo, nube, torre (de vigía, con fuego), sacos (muro de costales), arbolito (con velas), cruz ---
const pino = (g, x, y, h, c) => { rect(g, x - 8, y - h * 0.2, 16, h * 0.2, '#3A2A1E'); g.fillStyle = c; for (let k = 0; k < 3; k++) { const yy = y - h * 0.2 - k * h * 0.24, w = h * (0.34 - k * 0.08); g.beginPath(); g.moveTo(x - w, yy); g.lineTo(x + w, yy); g.lineTo(x, yy - h * 0.42); g.fill(); } };
const lluvia = (g, t, n, ang) => { g.strokeStyle = 'rgba(200,215,240,.35)'; g.lineWidth = 3; g.beginPath(); for (let k = 0; k < (n || 160); k++) { const x = -1600 + rnd(k) * 4400, y = ((rnd(k + 3) * 2600 + t * 1700) % 2600) - 800; g.moveTo(x, y); g.lineTo(x - (ang || 18), y + 60); } g.stroke(); };
const nieve = (g, t, n) => { for (let k = 0; k < (n || 140); k++) { const x = -1600 + rnd(k) * 4400 + Math.sin(t * 0.8 + k) * 30, y = ((rnd(k + 7) * 2600 + t * 90) % 2600) - 800; circ(g, x, y, 2.5 + rnd(k + 1) * 3, 'rgba(255,255,255,.75)'); } };
P2.pino = pino;
F.bosque = (g, t, o) => { const tor = o.luz === 'tormenta';
  cielo(g, -1600, -800, 4400, 1900, tor ? 'noche' : (o.luz || 'tarde'), t);
  if (tor) { g.fillStyle = 'rgba(30,34,48,.85)'; g.fillRect(-1600, -800, 4400, 1900); const f = Math.max(0, Math.sin(t * 1.3) * Math.sin(t * 7.1) - 0.85) * 3; if (f > 0) { g.fillStyle = `rgba(210,220,255,${f * 0.35})`; g.fillRect(-1600, -800, 4400, 1900); } }
  [['#3E5E8A', 860, 300, 0], ['#2F4C70', 960, 240, 5], ['#243C58', 1060, 200, 9]].forEach(([c, y, h, sd]) => { g.fillStyle = tor ? shade(c, -0.45) : c; g.beginPath(); g.moveTo(-1600, 1200); for (let x = -1600; x <= 2800; x += 200) g.lineTo(x, y - h * (0.4 + 0.6 * rnd(x * 0.01 + sd))); g.lineTo(2800, 1200); g.fill(); });
  const gr = g.createLinearGradient(0, 1100, 0, 2400); gr.addColorStop(0, tor ? '#2E3E28' : '#5A7A3E'); gr.addColorStop(1, '#22301C'); g.fillStyle = gr; g.fillRect(-1600, 1100, 4400, 1300);
  for (let k = 0; k < 16; k++) { const x = -1500 + k * 290 + rnd(k + 2) * 90; if (x > 120 && x < 960 && o.claro !== false) continue; pino(g, x, 1150 + rnd(k) * 60, 300 + rnd(k + 4) * 200, tor ? '#1E3324' : '#2E5A36'); }
  if (o.lluvia || tor) lluvia(g, t, 180); if (!tor) luzCalida(g, 540, 700, 1200, 0.18); };
F.trinchera = (g, t, o) => { cielo(g, -1600, -800, 4400, 1900, o.luz || 'noche', t); if (o.luz !== 'dia') { g.fillStyle = 'rgba(40,44,56,.35)'; g.fillRect(-1600, -800, 4400, 1900); }
  for (let k = 0; k < 9; k++) { const x = -1400 + k * 520 + rnd(k) * 120, h = 180 + rnd(k + 2) * 180; seg(g, x, 1130, x + 8, 1130 - h, 16, '#2A221C'); seg(g, x + 4, 1130 - h * 0.6, x + 50, 1130 - h * 0.8, 8, '#2A221C'); }  // árboles rotos
  g.fillStyle = '#4A3E34'; g.beginPath(); g.moveTo(-1600, 1140); for (let x = -1600; x <= 2800; x += 90) g.lineTo(x, 1110 - rnd(x * 0.03) * 34); g.lineTo(2800, 1180); g.lineTo(-1600, 1180); g.fill();  // parapeto de enfrente
  for (let x = -1600; x < 2800; x += 70) ell(g, x, 1112 - rnd(x * 0.03) * 30, 34, 14, '#6A5E4C');
  const gr = g.createLinearGradient(0, 1150, 0, 2400); gr.addColorStop(0, '#5A4A3A'); gr.addColorStop(1, '#2A2018'); g.fillStyle = gr; g.fillRect(-1600, 1150, 4400, 1300);
  for (let k = 0; k < 18; k++) ell(g, -1500 + rnd(k + 5) * 4200, 1200 + rnd(k) * 260, 60 + rnd(k + 1) * 90, 12 + rnd(k + 2) * 12, 'rgba(30,22,16,.55)');  // charcos y cráteres
  if (o.nieve !== false) { for (let k = 0; k < 26; k++) ell(g, -1500 + rnd(k + 11) * 4300, 1170 + rnd(k + 4) * 300, 50 + rnd(k) * 120, 8 + rnd(k + 3) * 8, 'rgba(236,240,246,.8)'); }
  if (o.alambre !== false) { for (let x = -1400; x < 2700; x += 330) { seg(g, x, 1290, x + 6, 1200, 6, '#2A221C'); } g.strokeStyle = 'rgba(40,34,30,.9)'; g.lineWidth = 2.5; for (const yy of [1220, 1250]) { g.beginPath(); for (let x = -1400; x < 2700; x += 20) g.lineTo(x, yy + Math.sin(x * 0.07) * 8); g.stroke(); } }
  if (o.nieve !== false) nieve(g, t, 120); };
PR.nube = (g, o, t) => { const w = o.w || 600, c = o.c || '#2A2E3C'; for (let k = 0; k < 7; k++) ell(g, -w / 2 + k * w / 6, -40 * Math.sin(k / 6 * Math.PI) - 10, w * 0.17, 70 + 30 * Math.sin(k / 6 * Math.PI), k % 2 ? c : shade(c, 0.08)); rect(g, -w / 2, -20, w, 60, shade(c, -0.1), 30); };
PR.rayo = (g, o, t, r, ctx) => { const L = o.alto || 1100; (o.golpes || []).forEach((c, j) => { const d = t - ctx.at(c); if (d < 0 || d > 0.55) return; const on = d < 0.08 || (d > 0.16 && d < 0.3) ? 1 : 0.35, a = on * (1 - d / 0.55);
    luzCalida(g, 0, -L * 0.3, 900, 0, `rgba(210,225,255,${0.45 * a})`); g.save(); g.globalAlpha = a; g.lineJoin = 'round'; g.lineCap = 'round';
    const pts = []; for (let k = 0; k <= 9; k++) pts.push([(k && k < 9 ? (rnd(k + j * 13) - 0.5) * 150 : 0), -L + L * k / 9]);
    for (const [w, c] of [[30, 'rgba(160,190,255,.45)'], [12, '#E8F0FF'], [4, '#FFFFFF']]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); pts.forEach(([x, y], k) => k ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); }
    g.strokeStyle = '#E8F0FF'; g.lineWidth = 4; g.beginPath(); g.moveTo(pts[3][0], pts[3][1]); g.lineTo(pts[3][0] + 120, pts[3][1] + 140); g.lineTo(pts[3][0] + 90, pts[3][1] + 260); g.stroke(); g.restore(); }); };
PR.torre = (g, o, t) => { const h = o.h || 620; for (const s of [-1, 1]) seg(g, s * 110, 0, s * 70, -h, 14, '#4A3A2A'); for (let y = -80; y > -h; y -= 140) { seg(g, -105 + (-y / h) * 35, y, 105 - (-y / h) * 35, y - 120, 6, '#5A4630'); seg(g, 105 - (-y / h) * 35, y, -105 + (-y / h) * 35, y - 120, 6, '#5A4630'); }
  rect(g, -130, -h - 160, 260, 170, '#6B5236', 6); rect(g, -100, -h - 130, 200, 70, '#F2C27A', 4); g.fillStyle = '#3A2A1E'; g.beginPath(); g.moveTo(-160, -h - 150); g.lineTo(0, -h - 250); g.lineTo(160, -h - 150); g.fill();
  if (o.fuego) for (let k = 0; k < 9; k++) { const x = -120 + k * 30, f = 60 + 40 * Math.sin(t * 9 + k * 1.7); g.fillStyle = k % 2 ? '#FF8A2E' : '#FFD45A'; g.beginPath(); g.moveTo(x - 22, -h - 150); g.quadraticCurveTo(x, -h - 150 - f * 1.6, x + 22, -h - 150); g.fill(); } };
PR.sacos = (g, o) => { const w = o.w || 900, n = o.filas || 3; for (let f = 0; f < n; f++) for (let x = -w / 2 + (f % 2) * 40; x < w / 2; x += 82) { const y = -f * 46 - 24; ell(g, x + 40, y, 44, 26, f % 2 ? '#8A7A5C' : '#9A8A6A'); g.strokeStyle = 'rgba(40,30,20,.35)'; g.lineWidth = 3; g.beginPath(); g.ellipse(x + 40, y, 44, 26, 0, 0, 7); g.stroke(); } };
PR.arbolito = (g, o, t) => { const h = o.h || 220; rect(g, -10, -24, 20, 24, '#4A3220'); g.fillStyle = '#2E5A36'; for (let k = 0; k < 3; k++) { const y = -24 - k * h * 0.27, w = h * (0.36 - k * 0.09); g.beginPath(); g.moveTo(-w, y); g.lineTo(w, y); g.lineTo(0, y - h * 0.44); g.fill(); }
  if (o.velas !== false) for (let k = 0; k < 7; k++) { const y = -40 - (k % 3) * h * 0.25 - 20, x = (k % 2 ? 1 : -1) * (h * (0.26 - (k % 3) * 0.07)) * (0.5 + 0.5 * rnd(k)); rect(g, x - 3, y - 14, 6, 14, '#F4EFD8', 2); const fl = 0.8 + 0.2 * Math.sin(t * 13 + k * 2.3);
    luzCalida(g, x, y - 20, 50, 0, `rgba(255,200,110,${0.5 * fl})`); ell(g, x, y - 22, 4.5, 9 * fl, '#FFD45A'); } };
PR.cruz = (g, o) => { const c = o.c || '#5A4630'; rect(g, -9, -150, 18, 150, c, 3); rect(g, -48, -118, 96, 16, c, 3); ell(g, 0, 0, 60, 14, 'rgba(30,22,16,.6)'); };
// Mascota de IR como personaje (13 dic 2026, Impulso Real 2.0): el carnero con bufanda naranja del cierre, de pie en el piso.
//   {"k": "carnero", "x", "y": 1500, "s_": 0.8, "lupa": true (investigador), "senala": [x, y] (flecha corta hacia ese punto, relativa al prop)}
PR.carnero = (g, o, t) => { if (!window.carnero) return; window.carnero(0, -250, 1, t, g);
  if (o.lupa) { g.save(); g.translate(165, -250 + Math.sin(t * 2.4) * 5); g.rotate(-0.5); g.strokeStyle = '#2A2A2E'; g.lineWidth = 16; g.beginPath(); g.moveTo(0, 40); g.lineTo(0, 150); g.stroke();
    g.lineWidth = 12; g.strokeStyle = '#E8552B'; g.beginPath(); g.arc(0, -20, 60, 0, 7); g.stroke(); g.fillStyle = 'rgba(200,230,255,.35)'; g.fill(); g.restore(); }
  if (o.senala) { const [ax, ay] = o.senala; g.strokeStyle = '#E8552B'; g.lineWidth = 10; g.lineCap = 'round'; const k = 0.5 + 0.1 * Math.sin(t * 6); g.beginPath(); g.moveTo(140, -200); g.lineTo(140 + (ax - 140) * k, -200 + (ay + 200) * k); g.stroke(); } };
// --- Agregados 15 dic 2026 (agente IR 3.0): bunker (centro de alerta de los 80: concreto, tuberías, lámpara, consolas; `alerta` = luz roja que gira),
//     muro_radar (pantalla gigante con mapa abstracto; `alerta` {s, at}, `misiles` [tiempos], `texto`), consola (tubo de rayos), telefono_disco (rojo, `descolgado`),
//     satelite, orbe (borde de la Tierra con nubes, `destello` {s, at}), sol, lampara_giro ---
F.bunker = (g, t, o) => { pared(g, '#1B2322', '#2A332F'); piso(g, '#2C3230', false);
  for (let x = -1600; x < 2800; x += 420) { rect(g, x, -800, 6, 2300, 'rgba(0,0,0,.28)'); for (let y = -600; y < 1450; y += 260) { circ(g, x + 40, y, 7, 'rgba(0,0,0,.3)'); circ(g, x + 380, y, 7, 'rgba(0,0,0,.3)'); } }
  for (const [y, c, h] of [[250, '#3E4A44', 34], [310, '#5A4636', 22]]) { rect(g, -1600, y, 4400, h, c); rect(g, -1600, y, 4400, 6, 'rgba(255,255,255,.08)'); for (let x = -1500; x < 2800; x += 300) rect(g, x, y - 8, 26, h + 16, shade(c, -0.25), 4); }
  rect(g, -1600, 1380, 4400, 120, '#202826'); rect(g, -1600, 1372, 4400, 10, '#C9A227');
  for (const x of [-420, 1500]) { rect(g, x - 150, 1120, 300, 380, '#39443F', 10); rect(g, x - 120, 1150, 240, 150, '#0C1512', 10); for (let k = 0; k < 8; k++) circ(g, x - 105 + k * 30, 1340, 8, (Math.sin(t * (2 + k * 0.4) + k) > 0.2) ? ['#FF5A3C', '#F2C14E', '#7FD6A8'][k % 3] : '#26302C'); }
  if (o.alerta) { const a = 0.5 + 0.5 * Math.sin(t * 5.2); g.fillStyle = `rgba(190,20,14,${0.16 + 0.22 * a})`; g.fillRect(-1600, -800, 4400, 3400); luzCalida(g, 540 + Math.cos(t * 5.2) * 900, 500, 900, 0, `rgba(255,50,30,${0.32 * a})`); }
  else luzCalida(g, 540, 420, 1100, 0.2, 'rgba(190,220,190,.16)'); };
const CONT = [[-300, -70, 120, 62], [-250, 60, 52, 88], [-20, -80, 64, 40], [10, 40, 66, 90], [140, -74, 190, 66], [230, 20, 70, 44], [300, 96, 50, 30]];
PR.muro_radar = (g, o, t, r, ctx) => { const w = o.w || 820, h = o.h || 440, al = o.alerta ? t >= ctx.at(o.alerta) : false, col = al ? '#FF4A32' : '#7FD6A8';
  rect(g, -w / 2 - 22, -h / 2 - 22, w + 44, h + 44, '#10161400', 18); rect(g, -w / 2 - 22, -h / 2 - 22, w + 44, h + 44, '#151B19', 18); rect(g, -w / 2, -h / 2, w, h, al ? '#3A0A08' : '#08130F', 8);
  g.save(); g.beginPath(); g.rect(-w / 2, -h / 2, w, h); g.clip(); g.strokeStyle = al ? 'rgba(255,90,60,.2)' : 'rgba(127,214,168,.16)'; g.lineWidth = 2; for (let x = -w / 2; x <= w / 2; x += 68) { g.beginPath(); g.moveTo(x, -h / 2); g.lineTo(x, h / 2); g.stroke(); } for (let y = -h / 2; y <= h / 2; y += 55) { g.beginPath(); g.moveTo(-w / 2, y); g.lineTo(w / 2, y); g.stroke(); }
  const E = w / 820; g.globalAlpha = 0.5; CONT.forEach(([x, y, a, b], k) => { ell(g, x * E, y * E, a * 0.62 * E, b * 0.62 * E, col, 0.1 * (k % 3)); }); g.globalAlpha = 1;
  if (!al) { const bx = -w / 2 + ((t * 160) % w); const gr = g.createLinearGradient(bx - 120, 0, bx, 0); gr.addColorStop(0, 'rgba(127,214,168,0)'); gr.addColorStop(1, 'rgba(127,214,168,.35)'); g.fillStyle = gr; g.fillRect(bx - 120, -h / 2, 120, h); }
  (o.misiles || []).forEach((c, k) => { const d = t - ctx.at(c); if (d < 0) return; const p = cl(d / 3.2, 0, 0.82), x0 = (-300 + k * 26) * E, y0 = (-66 + k * 13) * E, x1 = (150 + k * 34) * E, y1 = (-80 + k * 16) * E, cy = (-200 - k * 8) * E;
    g.strokeStyle = '#FFD45A'; g.lineWidth = 6; g.setLineDash([16, 10]); g.beginPath(); for (let j = 0; j <= 30; j++) { const q = p * j / 30, X = (1 - q) * (1 - q) * x0 + 2 * (1 - q) * q * (x0 + x1) / 2 + q * q * x1, Y = (1 - q) * (1 - q) * y0 + 2 * (1 - q) * q * cy + q * q * y1; j ? g.lineTo(X, Y) : g.moveTo(X, Y); if (j === 30) { g.stroke(); g.setLineDash([]); circ(g, X, Y, 11, '#FFFFFF'); circ(g, X, Y, 22 + 8 * Math.sin(t * 10 + k), 'rgba(255,212,90,.3)'); } } });
  const tx = al ? (o.texto || 'LANZAMIENTO') : (o.calma || 'SIN NOVEDAD'); const on = !al || Math.sin(t * 9) > -0.4; if (on) { const z = al ? 78 * E : 34 * E; g.font = `800 ${z}px MB`; g.textAlign = 'center'; g.textBaseline = 'middle'; const ty = al ? h / 2 - 72 * E : h / 2 - 36 * E; if (al) { rect(g, -g.measureText(tx).width / 2 - 24, ty - z * 0.62, g.measureText(tx).width + 48, z * 1.24, 'rgba(20,0,0,.72)', 8); } g.fillStyle = al ? '#FF6A50' : col; g.fillText(tx, 0, ty + 3); }
  g.restore(); luzCalida(g, 0, 0, w * 0.8, 0, al ? `rgba(255,60,40,${0.2 + 0.1 * Math.sin(t * 9)})` : 'rgba(127,214,168,.12)'); };
PR.consola = (g, o, t) => { const w = o.w || 640, al = o.alerta; g.fillStyle = '#4A5650'; g.beginPath(); g.moveTo(-w / 2, 0); g.lineTo(w / 2, 0); g.lineTo(w / 2, -210); g.lineTo(w / 2 - 34, -262); g.lineTo(-w / 2 + 34, -262); g.lineTo(-w / 2, -210); g.fill();
  rect(g, -w / 2, -214, w, 12, '#6A7A72'); rect(g, -w / 2 + 26, -170, w - 52, 146, '#37423D', 8);
  for (let k = 0; k < 12; k++) rect(g, -w / 2 + 60 + k * (w - 130) / 12, -250, 28, 18, Math.sin(t * 3 + k * 1.9) > 0 ? (al ? '#FF5A3C' : ['#F2C14E', '#7FD6A8'][k % 2]) : '#2A332F', 4);
  if (o.monitor !== false) { const x = o.mx || 0; rect(g, x - 120, -440, 240, 190, '#39443F', 16); rect(g, x - 100, -424, 200, 150, al ? '#4A0E0A' : '#0B1F17', 14); g.strokeStyle = al ? '#FF5A3C' : '#7FD6A8'; g.lineWidth = 4; g.beginPath(); for (let k = 0; k <= 40; k++) { const X = x - 92 + k * 4.6, Y = -350 + Math.sin(k * 0.5 + t * 6) * (al ? 34 : 12) * Math.sin(k * 0.13); k ? g.lineTo(X, Y) : g.moveTo(X, Y); } g.stroke(); } };
PR.telefono_disco = (g, o, t, r, ctx) => { const c = o.c || '#C8281E', des = o.descolgado ? t >= ctx.at(o.descolgado) : false, v = o.suena && !des ? Math.sin(t * 60) * 3 : 0; g.save(); g.translate(v, 0);
  g.fillStyle = c; g.beginPath(); g.moveTo(-84, 0); g.lineTo(84, 0); g.quadraticCurveTo(80, -60, 44, -86); g.lineTo(-44, -86); g.quadraticCurveTo(-80, -60, -84, 0); g.fill(); circ(g, 0, -40, 32, '#F4F1EA'); circ(g, 0, -40, 14, c); for (let k = 0; k < 9; k++) circ(g, Math.cos(k * 0.62 - 2.4) * 23, -40 + Math.sin(k * 0.62 - 2.4) * 23, 4, '#3A2A26');
  if (!des) { rect(g, -92, -118, 184, 28, shade(c, -0.12), 14); rect(g, -96, -118, 46, 44, shade(c, -0.12), 14); rect(g, 50, -118, 46, 44, shade(c, -0.12), 14); } g.restore(); };
PR.satelite = (g, o, t) => { g.save(); g.rotate(-0.28 + Math.sin(t * 0.8) * 0.04); for (const s of [-1, 1]) { rect(g, s > 0 ? 60 : -290, -46, 230, 92, '#2F5FA8', 4); g.strokeStyle = '#9FC0EE'; g.lineWidth = 3; for (let k = 1; k < 5; k++) { const x = (s > 0 ? 60 : -290) + k * 46; g.beginPath(); g.moveTo(x, -46); g.lineTo(x, 46); g.stroke(); } seg(g, s * 40, 0, s * 62, 0, 10, '#8A939F'); }
  rect(g, -46, -80, 92, 160, '#C9CED6', 10); rect(g, -46, -80, 92, 26, '#E8B04A', 8); circ(g, 0, 92, 34, '#2A2E36'); circ(g, 0, 98, 20, '#7FC4FF'); circ(g, -6, 92, 7, '#FFFFFF'); seg(g, 0, -80, 0, -140, 6, '#8A939F'); circ(g, 0, -144, 9, Math.sin(t * 6) > 0 ? '#FF5A3C' : '#5A2A22'); g.restore(); };
PR.sol = (g, o, t) => { const R = o.radio || 130; luzCalida(g, 0, 0, R * 5, 0, 'rgba(255,220,130,.55)'); for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6 + t * 0.12; seg(g, Math.cos(a) * R * 1.25, Math.sin(a) * R * 1.25, Math.cos(a) * R * (1.55 + 0.1 * Math.sin(t * 3 + k)), Math.sin(a) * R * (1.55 + 0.1 * Math.sin(t * 3 + k)), 10, 'rgba(255,214,110,.8)'); } circ(g, 0, 0, R, '#FFD45A'); circ(g, 0, 0, R * 0.8, '#FFEFB0'); };
PR.orbe = (g, o, t, r, ctx) => { const R = o.radio || 1500; luzCalida(g, 0, R, R * 1.2, 0, 'rgba(110,180,255,.35)'); circ(g, 0, R, R + 16, 'rgba(140,200,255,.35)'); circ(g, 0, R, R, '#1F5C96');
  g.save(); g.beginPath(); g.arc(0, R, R, 0, 7); g.clip(); ell(g, -420, 330, 420, 130, '#3F7A54', 0.1); ell(g, 560, 420, 340, 150, '#4E8A5E', -0.15);
  for (let k = 0; k < 16; k++) { const x = -900 + k * 120 + Math.sin(t * 0.3 + k) * 10, y = 70 + rnd(k) * 260 + (x * x) / (2 * R); for (let j = 0; j < 4; j++) ell(g, x + j * 40, y - (j % 2) * 16, 62, 24, 'rgba(255,255,255,.82)'); }
  g.restore(); if (o.destello) { const d = t - ctx.at(o.destello); if (d > 0) { const p = cl(d / 0.5, 0, 1), q = p * (0.85 + 0.15 * Math.sin(t * 8)); luzCalida(g, o.dx || 0, o.dy || 160, 420 * q, 0, 'rgba(255,245,200,.95)'); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; seg(g, o.dx || 0, o.dy || 160, (o.dx || 0) + Math.cos(a) * (k % 2 ? 130 : 240) * q, (o.dy || 160) + Math.sin(a) * (k % 2 ? 130 : 240) * q, 9, 'rgba(255,250,225,.95)'); } circ(g, o.dx || 0, o.dy || 160, 34 * q, '#FFFFFF'); } } };
PR.reloj_digital = (g, o, t) => { rect(g, -175, -120, 350, 120, '#141917', 14); rect(g, -163, -108, 326, 96, '#1E0806', 8); g.fillStyle = '#FF5A3C'; g.font = '800 76px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.t || '00:15', 0, -56); };

// Deportivo La Cuota (15 dic 2026)
PR.polvo = (g, o, t, r) => { const R = o.radio || 170, d = o.dur || 1.3; if (r > d) return; for (let k = 0; k < 14; k++) { const a = Math.PI * (1 + k / 13), p = ease(r / d * 1.3), q = 0.5 + rnd(k) * 0.6; g.save(); g.globalAlpha = 0.72 * (1 - cl(r / d, 0, 1)); circ(g, Math.cos(a) * R * p * q * 1.5, Math.sin(a) * R * p * q * 0.55 - 10, 24 + 44 * p * q, k % 2 ? '#DDB98A' : '#C99C68'); g.restore(); } };
PR.rodadora = (g, o, t) => { const R = o.radio || 62; g.translate(0, -R - Math.abs(Math.sin(t * 5)) * 34); g.rotate(t * 6); g.lineWidth = 4; g.lineCap = 'round'; for (let k = 0; k < 22; k++) { g.strokeStyle = k % 3 ? '#9A7240' : '#6E4E28'; g.beginPath(); g.ellipse(0, 0, R * (0.45 + 0.55 * rnd(k)), R * (0.3 + 0.6 * rnd(k + 8)), k * 0.6, rnd(k) * 3, rnd(k) * 3 + 3.6); g.stroke(); } };
PR.asador = (g, o, t) => { for (const x of [-120, 120]) seg(g, x, -150, x * 1.15, 0, 13, '#2A2A2E'); g.fillStyle = '#2E3036'; g.beginPath(); g.moveTo(-170, -210); g.lineTo(170, -210); g.quadraticCurveTo(150, -110, 0, -110); g.quadraticCurveTo(-150, -110, -170, -210); g.fill();
  for (let k = 0; k < 11; k++) { const h = 20 + 16 * Math.abs(Math.sin(t * 8 + k * 1.7)); g.fillStyle = k % 2 ? '#FF8A2E' : '#FFC04A'; g.beginPath(); g.moveTo(-150 + k * 29, -208); g.quadraticCurveTo(-138 + k * 29, -208 - h * 1.6, -126 + k * 29, -208); g.fill(); }
  rect(g, -178, -222, 356, 10, '#8A939F', 4); [['#8A3B22', -110], ['#9A4426', -10], ['#7A331E', 96]].forEach(([c, x], k) => { ell(g, x, -234, 48, 16, c); ell(g, x - 6, -239, 34, 8, shade(c, 0.18)); });
  for (let k = 0; k < 7; k++) { const p = ((t * 0.35 + k / 7) % 1); g.save(); g.globalAlpha = 0.2 * (1 - p); circ(g, Math.sin(t * 1.4 + k * 2) * 34 * p - 20 + k * 6 + 60 * p, -250 - p * 360, 18 + 40 * p, '#F3EEE4'); g.restore(); } luzCalida(g, 0, -220, 300, 0.45); };
PR.hielera = (g, o) => { rect(g, -105, -120, 210, 120, o.c || '#D2342B', 14); rect(g, -112, -146, 224, 36, '#F4F1EA', 12); rect(g, -40, -84, 80, 14, 'rgba(0,0,0,.22)', 7); };
PR.mesa_plegable = (g, o) => { const w = o.w || 420; rect(g, -w / 2, -170, w, 16, '#E9E3D8', 5); seg(g, -w / 2 + 30, -156, -w / 2 + 70, 0, 9, '#8A939F'); seg(g, w / 2 - 30, -156, w / 2 - 70, 0, 9, '#8A939F'); rect(g, -w / 2 + 40, -206, 70, 36, '#3E7A4A', 10); ell(g, -w / 2 + 75, -206, 35, 9, '#7FC24A'); rect(g, w / 2 - 120, -202, 70, 32, '#B3261E', 10); ell(g, w / 2 - 85, -202, 35, 9, '#E8523A'); ell(g, 0, -176, 62, 10, '#FFFFFF'); };
// --- Agregados 19 dic 2026 (agente SF): tendedero de camisetas, conferencia de prensa en el llano ---
// tendedero {items: [{t, anio, c, c2, rayas, s, at}], paso, techo}: camisetas lisas (sin escudos) colgadas de izquierda a derecha desde x; tapadas con "?" hasta {s, at}. El mecate cae en el y del prop.
const playera = (g, c, c2, rayas) => { const f = () => { g.beginPath(); g.moveTo(-38, 0); g.lineTo(-78, 14); g.lineTo(-130, 78); g.lineTo(-92, 112); g.lineTo(-76, 92); g.lineTo(-76, 236); g.lineTo(76, 236); g.lineTo(76, 92); g.lineTo(92, 112); g.lineTo(130, 78); g.lineTo(78, 14); g.lineTo(38, 0); g.quadraticCurveTo(0, 38, -38, 0); g.closePath(); };
  f(); g.fillStyle = c; g.fill(); g.save(); g.clip(); if (rayas) for (let x = -120; x < 130; x += 48) { g.fillStyle = c2; g.fillRect(x, -10, 24, 260); } else { g.fillStyle = c2; g.fillRect(-76, 218, 152, 20); g.fillRect(-140, 60, 30, 60); g.fillRect(110, 60, 30, 60); }
  g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(34, 0, 110, 250); g.restore(); f(); g.strokeStyle = 'rgba(20,20,24,.75)'; g.lineWidth = 5; g.lineJoin = 'round'; g.stroke(); };
PR.tendedero = (g, o, t, r, ctx) => { const it = o.items || [], d = o.paso || 290, L = (it.length - 1) * d, y0 = x => 34 * Math.sin(Math.PI * cl((x + 240) / (L + 480), 0, 1));
  for (const x of [-240, L + 240]) { seg(g, x, -14, x, 780, 20, '#8A5E3C'); seg(g, x - 60, 6, x + 60, 6, 14, '#8A5E3C'); }
  g.strokeStyle = '#F4F1E8'; g.lineWidth = 6; g.beginPath(); for (let k = 0; k <= 40; k++) { const x = -240 + (L + 480) * k / 40; k ? g.lineTo(x, y0(x)) : g.moveTo(x, y0(x)); } g.stroke();
  it.forEach((c, k) => { const x = k * d, t0 = c.ya ? -9 : ctx.at(c), q = cl((t - t0) / 0.32, 0, 1), on = q > 0.5, w = Math.abs(Math.cos(q * Math.PI)) || 0.02, mece = 0.05 * Math.sin(t * 2.1 + k * 0.9) + (t > t0 ? 0.16 * Math.exp(-3 * (t - t0)) * Math.sin((t - t0) * 14) : 0);
    g.save(); g.translate(x, y0(x)); g.rotate(mece); g.save(); g.scale(Math.max(0.04, w), 1); if (on) playera(g, c.c, c.c2, c.rayas); else playera(g, '#F4F1EA', '#D8D3C6');
    g.textAlign = 'center'; g.textBaseline = 'middle'; if (!on) { g.fillStyle = '#2A2A2E'; g.font = '800 130px MB'; g.fillText('?', 0, 140); } g.restore();
    if (on && q >= 1) { g.font = '800 34px MB'; const tw = g.measureText(c.t).width + 34; rect(g, -tw / 2, 250, tw, 54, '#121214', 10); g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(c.t, 0, 278);
      if (c.anio) { rect(g, -62, 100, 124, 56, 'rgba(18,18,20,.88)', 8); g.fillStyle = '#C4F52B'; g.font = '800 42px MB'; g.fillText(c.anio, 0, 130); } }
    for (const m of [-34, 34]) rect(g, m - 7, -20, 14, 40, '#E0AE3A', 4); g.restore(); }); };
// lona de patrocinadores de barrio (inventados) para la conferencia. o: {w, h, t: [textos]}
PR.lona = (g, o, t) => { const w = o.w || 900, h = o.h || 470, T = o.t || []; for (const x of [-w / 2, w / 2]) seg(g, x, -h - 30, x, 0, 16, '#8A939F'); rect(g, -w / 2, -h - 16, w, h - 60, '#F2F1EB', 6); g.save(); g.beginPath(); g.rect(-w / 2, -h - 16, w, h - 60); g.clip(); g.globalAlpha = 0.5;
  for (let f = 0; f < 4; f++) for (let k = -1; k < 4; k++) { const s = T[(k + f + 8) % T.length]; g.fillStyle = (k + f) % 2 ? '#C8202B' : '#2A2A2E'; g.font = '800 27px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, -w / 2 + 130 + k * 300 + (f % 2) * 150, -h + 40 + f * 102); } g.restore(); };
// mesa de conferencia con mantel, celulares grabando y un cucharón de micrófono. o: {w}
PR.mesa_prensa = (g, o) => { const w = o.w || 620; rect(g, -w / 2, -230, w, 236, '#7C1119', 8); rect(g, -w / 2 - 14, -246, w + 28, 26, '#A5161F', 8); g.fillStyle = 'rgba(0,0,0,.14)'; for (let k = 1; k < 7; k++) g.fillRect(-w / 2 + k * w / 7, -216, 8, 222);
  rect(g, -150, -168, 300, 92, '#F2F1EB', 8); g.fillStyle = '#111111'; g.font = '800 30px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('DEPORTIVO', 0, -138); g.fillText('LA CUOTA', 0, -104);
  for (const [x, a] of [[-w / 2 + 70, -0.16], [w / 2 - 70, 0.14]]) { g.save(); g.translate(x, -246); g.rotate(a); rect(g, -22, -74, 44, 78, '#18191D', 7); rect(g, -17, -68, 34, 62, '#2A3A4A', 3); circ(g, 0, -56, 6, '#E3262E'); g.restore(); }
  seg(g, 0, -246, 0, -300, 9, '#8A939F'); seg(g, 0, -300, 26, -332, 9, '#B9C2CC'); ell(g, 32, -344, 26, 20, '#B9C2CC', 0.5); ell(g, 30, -349, 18, 12, '#7F8994', 0.5); };
// marcador de gis. o: {a: [nombre, goles], b: [nombre, goles]}
PR.gis = (g, o) => { rect(g, -270, -400, 540, 330, '#7A5230', 10); rect(g, -250, -380, 500, 290, '#1F3A30', 4); for (const x of [-190, 190]) seg(g, x, -70, x * 1.12, 0, 14, '#7A5230'); g.save(); g.globalAlpha = 0.12; ell(g, -60, -300, 160, 26, '#FFF', -0.2); ell(g, 90, -170, 140, 22, '#FFF', -0.2); g.restore();
  g.textAlign = 'center'; g.textBaseline = 'middle'; [[o.a, -125], [o.b, 125]].forEach(([q, x]) => { if (!q) return; g.fillStyle = '#EDEFE8'; g.font = '800 38px MB'; g.fillText(q[0], x, -332); g.font = '800 170px MB'; g.fillStyle = x > 0 ? '#FFD45A' : '#FFFFFF'; g.fillText(q[1], x, -200); }); seg(g, 0, -350, 0, -120, 5, 'rgba(237,239,232,.6)'); };
// --- Agregado 20 dic 2026 (agente SF): once en cancha completa ---
// once_cancha {w, h, jug: [{t (apellido), x, y (% de la cancha, portería propia abajo), c, c2, rayas, s, at | ya, hl: {s, at}}]}: camisetas lisas que entran una por una; antes de entrar se ve un «?». Centro del prop = centro de la cancha.
PR.once_cancha = (g, o, t, r, ctx) => { const w = o.w || 940, h = o.h || 940, X = x => -w / 2 + w * x / 100, Y = y => -h / 2 + h * y / 100;
  rect(g, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, '#F4F1E8', 26); for (let k = 0; k < 8; k++) { g.fillStyle = k % 2 ? '#1F6B41' : '#237A4A'; g.fillRect(-w / 2, -h / 2 + k * h / 8, w, h / 8 + 1); }
  g.strokeStyle = 'rgba(244,241,232,.5)'; g.lineWidth = 5; g.strokeRect(X(24), Y(82), w * 0.52, h * 0.18); g.strokeRect(X(24), Y(0), w * 0.52, h * 0.16); g.beginPath(); g.moveTo(X(0), Y(49)); g.lineTo(X(100), Y(49)); g.stroke(); g.beginPath(); g.arc(X(50), Y(49), 92, 0, 7); g.stroke();
  (o.jug || []).forEach((j, k) => { const t0 = j.ya ? -9 : ctx.at(j), q = cl((t - t0) / 0.3, 0, 1), on = t >= t0, th = j.hl ? ctx.at(j.hl) : 1e9, lat = t > th ? 1 + 0.1 * Math.abs(Math.sin((t - th) * 5)) : 1;
    g.save(); g.translate(X(j.x), Y(j.y)); if (!on) { circ(g, 0, 0, 44, 'rgba(12,30,20,.55)'); g.fillStyle = 'rgba(244,241,232,.8)'; g.font = '800 46px MB'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('?', 0, 3); g.restore(); return; }
    const z = (1.5 - 0.5 * ease(q)) * lat; g.scale(z, z); if (t > th) circ(g, 0, -4, 96, 'rgba(196,245,43,.4)'); g.save(); g.scale(0.56, 0.56); g.translate(0, -122); playera(g, j.c, j.c2, j.rayas); g.restore();
    let s = 31; g.font = `800 ${s}px MB`; while (g.measureText(j.t).width > (o.anchoT || 206) && s > 20) { s--; g.font = `800 ${s}px MB`; } const tw = g.measureText(j.t).width + 22; rect(g, -tw / 2, 60, tw, 46, t > th ? '#C4F52B' : '#121214', 9); g.fillStyle = t > th ? '#121214' : '#FFFFFF'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(j.t, 0, 84); g.restore(); }); };
})();
