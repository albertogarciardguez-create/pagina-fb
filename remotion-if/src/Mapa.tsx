import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, F} from './tema';

// Mapa de referencia de la región Juárez–El Paso dibujado en código (no a escala fina).
// Coordenadas reales aproximadas (lat, lon). Río Bravo / Rio Grande y la línea internacional al oeste.
const RIO: [number, number][] = [
  [31.87, -106.566], [31.83, -106.552], [31.803, -106.538], [31.784, -106.528], [31.772, -106.51],
  [31.758, -106.493], [31.749, -106.486], [31.752, -106.47], [31.762, -106.452], [31.755, -106.435],
  [31.738, -106.41], [31.715, -106.383], [31.692, -106.36], [31.673, -106.337], [31.65, -106.305],
  [31.625, -106.275], [31.59, -106.24], [31.55, -106.2],
];
const LINEA_OESTE: [number, number][] = [[31.784, -106.95], [31.784, -106.528]];

// Lugares conocidos (uso libre en `pines` con su nombre o con lat/lon propios).
export const LUGARES: Record<string, {lat: number; lon: number; t: string}> = {
  juarez: {lat: 31.69, lon: -106.42, t: 'Ciudad Juárez'},
  elpaso: {lat: 31.776, lon: -106.46, t: 'El Paso'},
  pdn: {lat: 31.7488, lon: -106.4873, t: 'Paso del Norte'},
  lerdo: {lat: 31.7518, lon: -106.4795, t: 'Lerdo–Stanton'},
  bota: {lat: 31.7642, lon: -106.4513, t: 'Córdova–Américas'},
  zaragoza: {lat: 31.6725, lon: -106.3365, t: 'Zaragoza–Ysleta'},
  sanjeronimo: {lat: 31.7835, lon: -106.6782, t: 'San Jerónimo–Santa Teresa'},
  aeropuerto_elp: {lat: 31.807, lon: -106.378, t: 'Aeropuerto de El Paso'},
  aeropuerto_cjs: {lat: 31.636, lon: -106.429, t: 'Aeropuerto de Juárez'},
};

export type Pin = {lugar?: string; lat?: number; lon?: number; t?: string; sub?: string; at?: number; color?: string; lado?: 'izq' | 'der'; dy?: number};

type Props = {
  ancho: number;
  alto: number;
  t: number; // avance de la escena 0–1
  pines?: Pin[];
  centro?: [number, number]; // lat, lon
  zoom?: number; // 1 = vista regional
  zoom2?: number; // zoom al final de la escena
  acento: string;
  zona?: {lat: number; lon: number; r: number; t?: string; at?: number}; // círculo que late
};

export const Mapa: React.FC<Props> = ({ancho, alto, t, pines = [], centro = [31.72, -106.45], zoom = 1, zoom2, acento, zona}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const z = zoom2 ? interpolate(t, [0, 1], [zoom, zoom2], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : zoom;
  // px por grado (a zoom 1 la vista cubre ~0.62° de longitud)
  const k = (ancho / 0.62) * z;
  const kLat = k * 1.17; // corrección de latitud (~cos 31.7°)
  const P = (lat: number, lon: number): [number, number] => [ancho / 2 + (lon - centro[1]) * k, alto / 2 - (lat - centro[0]) * kLat];
  const path = (pts: [number, number][]) => pts.map((p, i) => `${i ? 'L' : 'M'}${P(p[0], p[1]).join(',')}`).join(' ');
  // polígono del lado de EUA: arriba de la línea y del río
  const frontera = [...LINEA_OESTE, ...RIO.slice(3)];
  const eua = path(frontera) + ` L${ancho + 400},-400 L-400,-400 Z`;
  const dibujo = interpolate(t, [0, 0.35], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const L = 4000;

  return (
    <svg width={ancho} height={alto} style={{position: 'absolute', inset: 0}}>
      <defs>
        <pattern id="rejilla" width="60" height="60" patternUnits="userSpaceOnUse">
          <path d="M60 0H0V60" fill="none" stroke="rgba(140,196,255,0.08)" strokeWidth="2" />
        </pattern>
        <radialGradient id="vig" cx="50%" cy="45%" r="70%">
          <stop offset="60%" stopColor="rgba(10,26,51,0)" />
          <stop offset="100%" stopColor="rgba(10,26,51,0.9)" />
        </radialGradient>
      </defs>
      <rect width={ancho} height={alto} fill="#0E2444" />
      <path d={eua} fill="#143056" />
      <rect width={ancho} height={alto} fill="url(#rejilla)" />
      {/* manchas urbanas aproximadas */}
      <ellipse cx={P(31.69, -106.43)[0]} cy={P(31.69, -106.43)[1]} rx={0.11 * k} ry={0.07 * kLat} fill="rgba(140,196,255,0.10)" />
      <ellipse cx={P(31.80, -106.42)[0]} cy={P(31.80, -106.42)[1]} rx={0.13 * k} ry={0.06 * kLat} fill="rgba(140,196,255,0.10)" />
      {/* línea internacional y río */}
      <path d={path(LINEA_OESTE)} stroke="rgba(245,247,250,0.55)" strokeWidth={4} strokeDasharray="14 12" fill="none" />
      <path d={path(RIO)} stroke="#4FA3FF" strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round"
        strokeDasharray={L} strokeDashoffset={L * (1 - dibujo)} />
      <text x={P(31.86, -106.36)[0]} y={P(31.86, -106.36)[1]} fill="rgba(245,247,250,0.55)" fontFamily={F.semi} fontSize={34} letterSpacing={8}>EUA · TEXAS</text>
      <text x={P(31.6, -106.62)[0]} y={P(31.6, -106.62)[1]} fill="rgba(245,247,250,0.55)" fontFamily={F.semi} fontSize={34} letterSpacing={8}>MÉXICO · CHIHUAHUA</text>
      <text x={P(31.705, -106.3)[0]} y={P(31.705, -106.3)[1]} fill="#7DB8FF" fontFamily={F.texto} fontSize={26} fontStyle="italic" transform={`rotate(38 ${P(31.705, -106.3).join(' ')})`}>Río Bravo</text>
      {zona && (() => {
        const a = zona.at ?? 0;
        const s = spring({frame: frame - a * 0, fps, config: {damping: 200}});
        const vis = t >= a ? 1 : 0;
        const [x, y] = P(zona.lat, zona.lon);
        const pulso = 1 + 0.08 * Math.sin(frame / 6);
        return (
          <g opacity={vis}>
            <circle cx={x} cy={y} r={zona.r * k * pulso * s} fill={acento} opacity={0.18} />
            <circle cx={x} cy={y} r={zona.r * k * pulso * s} fill="none" stroke={acento} strokeWidth={5} />
          </g>
        );
      })()}
      {pines.map((p, i) => {
        const lg = p.lugar ? LUGARES[p.lugar] : undefined;
        const lat = p.lat ?? lg?.lat ?? 0;
        const lon = p.lon ?? lg?.lon ?? 0;
        const txt = p.t ?? lg?.t ?? '';
        const a = p.at ?? 0.15 + i * 0.12;
        if (t < a) return null;
        const [x, y] = P(lat, lon);
        const col = p.color === 'rojo' ? C.rojo : acento;
        const w = Math.max(txt.length, (p.sub || '').length * 0.8) * 24 + 48;
        const izq = p.lado === 'izq' || (p.lado !== 'der' && x + 30 + w > ancho - 10);
        return (
          <g key={i}>
            <circle cx={x} cy={y} r={34 + 10 * Math.sin(frame / 5 + i)} fill={col} opacity={0.22} />
            <circle cx={x} cy={y} r={16} fill={col} stroke={C.blanco} strokeWidth={5} />
            {txt && <g transform={`translate(${izq ? x - 30 - w : x + 30}, ${y - 44 + (p.dy || 0)})`}>
              <rect width={w} height={p.sub ? 100 : 62} rx={10} fill="rgba(10,26,51,0.92)" stroke={col} strokeWidth={3} />
              <text x={24} y={42} fill={C.blanco} fontFamily={F.titulo} fontSize={34}>{txt}</text>
              {p.sub && <text x={24} y={82} fill={C.gris} fontFamily={F.texto} fontSize={26}>{p.sub}</text>}
            </g>}
          </g>
        );
      })}
      <rect width={ancho} height={alto} fill="url(#vig)" />
      <text x={ancho - 24} y={alto - 22} textAnchor="end" fill="rgba(245,247,250,0.5)" fontFamily={F.texto} fontSize={22}>Mapa de referencia · no a escala</text>
    </svg>
  );
};
