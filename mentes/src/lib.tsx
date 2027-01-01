import React from 'react';
import {continueRender, delayRender, Easing, interpolate, random, staticFile} from 'remotion';

// ---------- identidad visual de la serie (igual en todos los episodios)
export const C = {
  negro: '#0A0806',
  carbon: '#14100C',
  tierra: '#3B2A1B',
  sepia: '#8A6A43',
  dorado: '#C9A34E',
  oro: '#E6C77C',
  crema: '#EFE3C8',
  tinta: '#2A1D12',
  naranja: '#FF6A3D', // acento de Impulso Real (solo logo y detalles)
};
export const F = {
  titulo: "'Cardo', 'Crimson Text', serif",
  texto: "'Crimson Text', 'Cardo', serif",
  ui: "'Montserrat', sans-serif",
};
export const W = 1080;
export const H = 1920;

export type Palabra = {w: string; s: number; e: number};
export type Linea = {
  i: number; acto: number; tipo: string; fondo?: string;
  t0: number; dur: number; voz: number; vdur: number; words: Palabra[];
};
export type Escena = Record<string, any> & {tipo: string; say: string; acto: number};
export type Episodio = Record<string, any> & {id: string; escenas: Escena[]};
export type Props = {ep: Episodio; linea: {fps: number; total: number; frames: number; escenas: Linea[]}};

export type EscenaProps = {
  esc: Escena; lin: Linea; ep: Episodio;
  f: number;      // cuadro local (0 = inicio de la escena)
  fps: number;
  dur: number;    // cuadros de la escena
  at: (x: number) => number; // fracción de la voz -> cuadro local
};

// ---------- fuentes locales
let fuentesListas = false;
export const useFuentes = () => {
  const [h] = React.useState(() => (fuentesListas ? null : delayRender('fuentes')));
  React.useEffect(() => {
    if (h === null) return;
    const lista: [string, string, FontFaceDescriptors][] = [
      ['Cardo', 'Cardo-Regular.ttf', {weight: '400'}],
      ['Cardo', 'Cardo-Italic.ttf', {style: 'italic'}],
      ['Cardo', 'Cardo-Bold.ttf', {weight: '700'}],
      ['Crimson Text', 'CrimsonText-SemiBold.ttf', {weight: '600'}],
      ['Crimson Text', 'CrimsonText-SemiBoldItalic.ttf', {weight: '600', style: 'italic'}],
      ['Crimson Text', 'CrimsonText-Italic.ttf', {weight: '400', style: 'italic'}],
      ['Montserrat', 'Montserrat.ttf', {weight: '100 900'}],
    ];
    Promise.all(
      lista.map(([fam, file, d]) => {
        const ff = new FontFace(fam, `url(${staticFile('fuentes/' + file)})`, d);
        return ff.load().then((x) => document.fonts.add(x));
      }),
    ).then(() => {
      fuentesListas = true;
      continueRender(h);
    });
  }, [h]);
};

// ---------- utilidades de animación
export const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const ease = Easing.bezier(0.33, 0, 0.2, 1);
export const rango = (f: number, a: number, b: number, o0 = 0, o1 = 1, e = ease) =>
  interpolate(f, [a, b], [o0, o1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: e});
export const aparece = (f: number, a: number, d = 14) => rango(f, a, a + d);
export const rnd = (s: string | number) => random(String(s));
export const norm = (s: string) =>
  s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9ñ]/g, '');

// capa con parallax: profundidad 0 = fondo lejano, 1 = primer plano
export const Capa: React.FC<{p: number; f: number; dur: number; dx?: number; dy?: number; children: React.ReactNode; style?: React.CSSProperties}> = ({p, f, dur, dx = 1, dy = 0.3, children, style}) => {
  const t = f / Math.max(1, dur);
  const x = (t - 0.5) * 70 * p * dx;
  const y = (t - 0.5) * 50 * p * dy;
  const s = 1 + 0.06 * p * t;
  return (
    <div style={{position: 'absolute', inset: 0, transform: `translate(${x}px, ${y}px) scale(${s})`, ...style}}>
      {children}
    </div>
  );
};

// chip pequeño (fecha y lugar)
export const Kicker: React.FC<{t: string; f: number}> = ({t, f}) => {
  const o = aparece(f, 6, 16);
  return (
    <div style={{position: 'absolute', top: 252, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: o, transform: `translateY(${(1 - o) * 14}px)`}}>
      <div style={{fontFamily: F.ui, fontWeight: 600, fontSize: 30, letterSpacing: 7, color: C.oro, padding: '12px 30px', border: `1.5px solid ${C.dorado}88`, background: '#0A0806B0'}}>
        {t}
      </div>
    </div>
  );
};

// sello que distingue hecho / interpretación / cita
export const Sello: React.FC<{t: string; f: number}> = ({t, f}) => {
  const o = aparece(f, 12, 12);
  const interp = /INTERPRET/.test(t);
  const col = interp ? '#D9A066' : C.dorado;
  return (
    <div style={{position: 'absolute', top: 178, right: 56, opacity: o * 0.92}}>
      <div style={{fontFamily: F.ui, fontWeight: 700, fontSize: 21, letterSpacing: 4, color: col, border: `1.5px ${interp ? 'dashed' : 'solid'} ${col}`, padding: '8px 14px', background: '#0A0806C8'}}>
        {interp ? '◆ ' : '● '}{t}
      </div>
    </div>
  );
};

// logo de Impulso Real (dial) en la paleta de la serie
export const LogoIR: React.FC<{size: number; f: number; brillo?: number}> = ({size, f, brillo = 1}) => {
  const ticks = Array.from({length: 60});
  const giro = rango(f, 0, 50, -90, 0);
  return (
    <svg width={size} height={size} viewBox="0 0 200 200">
      <defs>
        <radialGradient id="gl" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor={C.naranja} stopOpacity={0.35 * brillo} />
          <stop offset="100%" stopColor={C.naranja} stopOpacity={0} />
        </radialGradient>
      </defs>
      <g transform={`rotate(${giro} 100 100)`}>
        {ticks.map((_, i) => {
          const a = (i / 60) * Math.PI * 2;
          const big = i % 5 === 0;
          const r1 = big ? 78 : 82;
          return (
            <line key={i} x1={100 + Math.sin(a) * r1} y1={100 - Math.cos(a) * r1} x2={100 + Math.sin(a) * 88} y2={100 - Math.cos(a) * 88}
              stroke={big ? C.oro : C.dorado} strokeOpacity={big ? 0.95 : 0.45} strokeWidth={big ? 2.2 : 1.2} />
          );
        })}
      </g>
      <circle cx={100} cy={100} r={56} fill="none" stroke={C.dorado} strokeOpacity={0.7} strokeWidth={3} />
      <circle cx={100} cy={100} r={32} fill="url(#gl)" />
      <path d="M100 128 L100 72 M78 96 L100 72 L122 96" stroke={C.naranja} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      <circle cx={100} cy={128} r={5} fill={C.crema} />
    </svg>
  );
};

export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
