import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, F} from './tema';
import {Mapa, Pin} from './Mapa';

export type Escena = {
  tipo: string;
  say?: string;
  _ini: number; // s
  _dur: number; // s (duración de la voz de la escena)
  [k: string]: any;
};

export type EP = {e: Escena; t: number; acento: string; urgente?: boolean};

const ANCHO = 1080;
export const ALTO_ESCENARIO = 900;

const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};

// Aparición con resorte a partir de la fracción `at` de la escena.
const useEntrada = (t: number, at: number, durS: number) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const inicio = at * durS * fps;
  return spring({frame: frame - inicio, fps, config: {damping: 18, stiffness: 140}});
};

const Chip: React.FC<{texto: string; color: string; style?: React.CSSProperties}> = ({texto, color, style}) => (
  <div style={{display: 'inline-block', background: color, color: C.blanco, fontFamily: F.titulo, fontSize: 30, letterSpacing: 3,
    padding: '10px 22px', borderRadius: 8, ...style}}>{texto}</div>
);

const Titulo: React.FC<{texto: string; acento: string; size?: number; t: number; dur: number; at?: number}> = ({texto, acento, size = 88, t, dur, at = 0}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  // <em>palabra</em> resalta en el color de acento
  const partes = texto.split(/(<em>.*?<\/em>)/g).filter(Boolean);
  const palabras: {w: string; hl: boolean}[] = [];
  partes.forEach((p) => {
    const hl = p.startsWith('<em>');
    p.replace(/<\/?em>/g, '').split(/\s+/).filter(Boolean).forEach((w) => palabras.push({w, hl}));
  });
  return (
    <div style={{fontFamily: F.titulo, fontSize: size, lineHeight: 1.08, color: C.blanco, textTransform: 'uppercase'}}>
      {palabras.map((p, i) => {
        const s = spring({frame: frame - (at * dur * fps + i * 2.2), fps, config: {damping: 16, stiffness: 160}});
        return (
          <span key={i} style={{display: 'inline-block', marginRight: size * 0.25, color: p.hl ? acento : C.blanco,
            opacity: s, transform: `translateY(${(1 - s) * 40}px)`}}>{p.w}</span>
        );
      })}
    </div>
  );
};

export const Fondo: React.FC<{e: Escena; t: number; acento: string}> = ({e, t, acento}) => {
  const frame = useCurrentFrame();
  if (e.foto?.archivo) {
    const s = interpolate(t, [0, 1], [1.05, 1.15], clamp);
    const [fx, fy] = e.foto.foco || [0.5, 0.5];
    return (
      <AbsoluteFill>
        <Img src={staticFile(e.foto.archivo)} style={{width: '100%', height: '100%', objectFit: 'cover',
          objectPosition: `${fx * 100}% ${fy * 100}%`, transform: `scale(${s})`}} />
        <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(10,26,51,0.25) 0%, rgba(10,26,51,0.85) 100%)'}} />
      </AbsoluteFill>
    );
  }
  return <Mapa ancho={ANCHO} alto={ALTO_ESCENARIO} t={Math.min(1, t + 0.4)} pines={(e.pines || [{lugar: 'juarez', at: 0}]).map((q: any) => ({...q, t: '', sub: ''}))} acento={acento}
    centro={e.centro} zoom={e.zoom || 1.15} zoom2={(e.zoom || 1.15) * 1.08} />;
};

const Credito: React.FC<{foto: any}> = ({foto}) =>
  foto?.archivo ? (
    <div style={{position: 'absolute', right: 20, top: 20, display: 'flex', gap: 10, alignItems: 'center'}}>
      {foto.ilustrativa && <Chip texto="IMAGEN ILUSTRATIVA" color="rgba(10,26,51,0.85)" style={{fontSize: 22, padding: '6px 14px'}} />}
      <div style={{background: 'rgba(10,26,51,0.75)', color: C.gris, fontFamily: F.texto, fontSize: 22, padding: '6px 12px', borderRadius: 6}}>{foto.credito}</div>
    </div>
  ) : null;

// 1) Titular principal
export const Titular: React.FC<EP> = ({e, t, acento, urgente}) => {
  const s = useEntrada(t, 0, e._dur);
  return (
    <AbsoluteFill>
      <Fondo e={e} t={t} acento={acento} />
      <Credito foto={e.foto} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(10,26,51,0) 30%, rgba(10,26,51,0.92) 78%)'}} />
      <div style={{position: 'absolute', left: 60, right: 60, bottom: 60}}>
        {e.kicker && <Chip texto={e.kicker} color={urgente ? C.rojo : acento} style={{opacity: s, marginBottom: 26}} />}
        <Titulo texto={e.titulo} acento={urgente ? '#FF8A8A' : C.celeste} t={t} dur={e._dur} size={e.size || 92} />
        {e.lugar && (
          <div style={{marginTop: 24, fontFamily: F.semi, fontSize: 34, color: C.gris, opacity: s}}>📍 {e.lugar}</div>
        )}
      </div>
    </AbsoluteFill>
  );
};

// 2) Mapa con pines
export const MapaEscena: React.FC<EP> = ({e, t, acento}) => (
  <AbsoluteFill>
    <Mapa ancho={ANCHO} alto={ALTO_ESCENARIO} t={t} pines={e.pines as Pin[]} centro={e.centro} zoom={e.zoom} zoom2={e.zoom2} acento={acento} zona={e.zona} />
    {e.titulo && (
      <div style={{position: 'absolute', left: 50, top: 40}}>
        <Chip texto={e.titulo} color="rgba(10,26,51,0.9)" style={{border: `3px solid ${acento}`, fontSize: 34}} />
      </div>
    )}
  </AbsoluteFill>
);

// Fondo de panel para escenas de datos
const Panel: React.FC<{children: React.ReactNode; titulo?: string; acento: string; t: number; dur: number}> = ({children, titulo, acento, t, dur}) => {
  const s = useEntrada(t, 0, dur);
  return (
    <AbsoluteFill style={{background: `radial-gradient(120% 80% at 50% 0%, ${C.marino2} 0%, ${C.marino} 70%)`}}>
      <div style={{position: 'absolute', inset: 0, backgroundImage: 'linear-gradient(rgba(140,196,255,0.06) 2px, transparent 2px), linear-gradient(90deg, rgba(140,196,255,0.06) 2px, transparent 2px)', backgroundSize: '60px 60px'}} />
      {titulo && (
        <div style={{position: 'absolute', left: 60, right: 60, top: 50, opacity: s, transform: `translateX(${(1 - s) * -40}px)`}}>
          <div style={{width: 90, height: 10, background: acento, marginBottom: 18}} />
          <div style={{fontFamily: F.titulo, fontSize: 52, color: C.blanco, textTransform: 'uppercase', lineHeight: 1.1}}>{titulo}</div>
        </div>
      )}
      {children}
    </AbsoluteFill>
  );
};

const Contador: React.FC<{v: number; dec?: number; pre?: string; suf?: string; t: number; at: number}> = ({v, dec = 0, pre = '', suf = '', t, at}) => {
  const p = interpolate(t, [at, at + 0.3], [0, 1], clamp);
  const e = 1 - Math.pow(1 - p, 3);
  const n = (v * e).toLocaleString('es-MX', {minimumFractionDigits: dec, maximumFractionDigits: dec});
  return <>{pre}{n}{suf}</>;
};

// 3) Cifras grandes
export const Cifras: React.FC<EP> = ({e, t, acento}) => (
  <Panel titulo={e.titulo} acento={acento} t={t} dur={e._dur}>
    <div style={{position: 'absolute', left: 60, right: 60, top: e.titulo ? 250 : 120, display: 'flex', flexDirection: 'column', gap: 40}}>
      {(e.items || []).map((it: any, i: number) => {
        const at = it.at ?? 0.1 + i * 0.22;
        const s = useEntrada(t, at, e._dur);
        const col = it.color === 'rojo' ? C.rojo : it.color === 'verde' ? C.verde : acento;
        return (
          <div key={i} style={{opacity: s, transform: `translateY(${(1 - s) * 50}px)`, borderLeft: `12px solid ${col}`, paddingLeft: 36}}>
            <div style={{fontFamily: F.titulo, fontSize: it.size || 130, color: C.blanco, lineHeight: 1}}>
              {typeof it.v === 'number' ? <Contador v={it.v} dec={it.dec} pre={it.pre} suf={it.suf} t={t} at={at} /> : it.v}
            </div>
            <div style={{fontFamily: F.semi, fontSize: 38, color: C.gris, marginTop: 8}}>{it.label}</div>
          </div>
        );
      })}
    </div>
  </Panel>
);

// 4) Barras horizontales
export const Barras: React.FC<EP> = ({e, t, acento}) => {
  const max = Math.max(...e.items.map((i: any) => Math.abs(i.v)));
  return (
    <Panel titulo={e.titulo} acento={acento} t={t} dur={e._dur}>
      <div style={{position: 'absolute', left: 60, right: 60, top: 260, display: 'flex', flexDirection: 'column', gap: 34}}>
        {e.items.map((it: any, i: number) => {
          const at = it.at ?? 0.1 + i * 0.12;
          const p = interpolate(t, [at, at + 0.25], [0, 1], clamp);
          const col = it.color === 'rojo' ? C.rojo : it.color === 'verde' ? C.verde : it.hl ? acento : 'rgba(47,111,228,0.55)';
          return (
            <div key={i} style={{opacity: p > 0 ? 1 : 0}}>
              <div style={{fontFamily: F.semi, fontSize: 34, color: C.blanco, marginBottom: 10}}>{it.t}</div>
              <div style={{display: 'flex', alignItems: 'center', gap: 20}}>
                <div style={{height: 64, width: `${(Math.abs(it.v) / max) * 75 * (1 - Math.pow(1 - p, 3))}%`, background: col, borderRadius: 8, border: `2px solid ${acento}`}} />
                <div style={{fontFamily: F.titulo, fontSize: 48, color: C.blanco}}>
                  <Contador v={it.v} dec={e.dec ?? 0} pre={e.pre} suf={e.unidad} t={t} at={at} />
                </div>
              </div>
            </div>
          );
        })}
      </div>
      {e.nota && <div style={{position: 'absolute', left: 60, right: 60, bottom: 40, fontFamily: F.texto, fontSize: 28, color: C.gris}}>{e.nota}</div>}
    </Panel>
  );
};

// 5) Gráfica de línea (p. ej., tipo de cambio)
export const Linea: React.FC<EP> = ({e, t, acento}) => {
  const pts = e.puntos as {t: string; v: number}[];
  const vs = pts.map((p) => p.v);
  const mn = Math.min(...vs), mx = Math.max(...vs);
  const pad = (mx - mn) * 0.25 || 1;
  const x0 = 90, x1 = 990, y0 = 760, y1 = 330;
  const X = (i: number) => x0 + ((x1 - x0) * i) / (pts.length - 1);
  const Y = (v: number) => y0 - ((v - (mn - pad)) / (mx + pad - (mn - pad))) * (y0 - y1);
  const d = pts.map((p, i) => `${i ? 'L' : 'M'}${X(i)},${Y(p.v)}`).join(' ');
  const p = interpolate(t, [0.05, 0.6], [0, 1], clamp);
  return (
    <Panel titulo={e.titulo} acento={acento} t={t} dur={e._dur}>
      <svg width={ANCHO} height={ALTO_ESCENARIO} style={{position: 'absolute', inset: 0}}>
        {[0, 1, 2, 3].map((i) => <line key={i} x1={x0} x2={x1} y1={y1 + (i * (y0 - y1)) / 3} y2={y1 + (i * (y0 - y1)) / 3} stroke="rgba(169,182,200,0.2)" strokeWidth={2} />)}
        <path d={d} fill="none" stroke={acento} strokeWidth={10} strokeLinejoin="round" strokeLinecap="round" strokeDasharray={3000} strokeDashoffset={3000 * (1 - p)} />
        {pts.map((q, i) => {
          const vis = p >= i / (pts.length - 1) - 0.001;
          const last = i === pts.length - 1;
          return vis ? (
            <g key={i}>
              <circle cx={X(i)} cy={Y(q.v)} r={last ? 18 : 11} fill={last ? acento : C.blanco} />
              <text x={X(i)} y={y0 + 56} textAnchor="middle" fill={C.gris} fontFamily={F.semi} fontSize={28}>{q.t}</text>
              <text x={X(i)} y={Y(q.v) - 30} textAnchor="middle" fill={C.blanco} fontFamily={F.titulo} fontSize={last ? 44 : 30}>{(e.pre || '') + q.v.toFixed(e.dec ?? 2)}</text>
            </g>
          ) : null;
        })}
      </svg>
      {e.nota && <div style={{position: 'absolute', left: 60, right: 60, bottom: 40, fontFamily: F.texto, fontSize: 28, color: C.gris}}>{e.nota}</div>}
    </Panel>
  );
};

// 6) Fotografía con crédito (y etiqueta si es ilustrativa)
export const Foto: React.FC<EP> = ({e, t, acento}) => (
  <AbsoluteFill>
    <Fondo e={e} t={t} acento={acento} />
    <Credito foto={e.foto} />
    {e.titulo && (
      <div style={{position: 'absolute', left: 60, right: 60, bottom: 50}}>
        <Titulo texto={e.titulo} acento={C.celeste} t={t} dur={e._dur} size={64} />
      </div>
    )}
  </AbsoluteFill>
);

// 7) Puntos clave
export const Puntos: React.FC<EP> = ({e, t, acento}) => (
  <Panel titulo={e.titulo} acento={acento} t={t} dur={e._dur}>
    <div style={{position: 'absolute', left: 60, right: 60, top: e.titulo ? 250 : 100, display: 'flex', flexDirection: 'column', gap: 30}}>
      {(e.items || []).map((it: any, i: number) => {
        const at = it.at ?? 0.08 + i * (0.8 / Math.max(1, e.items.length));
        const s = useEntrada(t, at, e._dur);
        const col = it.color === 'rojo' ? C.rojo : acento;
        return (
          <div key={i} style={{display: 'flex', gap: 30, alignItems: 'center', opacity: s, transform: `translateX(${(1 - s) * 80}px)`,
            background: 'rgba(19,48,92,0.75)', borderRadius: 14, padding: '26px 30px', borderLeft: `10px solid ${col}`}}>
            <div style={{minWidth: 84, height: 84, borderRadius: 42, background: col, color: C.blanco, fontFamily: F.titulo, fontSize: it.icono ? 44 : 42,
              display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{it.icono || i + 1}</div>
            <div>
              <div style={{fontFamily: F.titulo, fontSize: 44, color: C.blanco, lineHeight: 1.12}}>{it.t}</div>
              {it.sub && <div style={{fontFamily: F.texto, fontSize: 32, color: C.gris, marginTop: 8, lineHeight: 1.25}}>{it.sub}</div>}
            </div>
          </div>
        );
      })}
    </div>
  </Panel>
);

// 8) Cita textual
export const Cita: React.FC<EP> = ({e, t, acento}) => {
  const s = useEntrada(t, 0.05, e._dur);
  const s2 = useEntrada(t, 0.35, e._dur);
  return (
    <Panel acento={acento} t={t} dur={e._dur}>
      <div style={{position: 'absolute', left: 70, right: 70, top: 110}}>
        <div style={{fontFamily: F.titulo, fontSize: 260, color: acento, lineHeight: 0.8, opacity: s, height: 150}}>“</div>
        <div style={{fontFamily: F.semi, fontSize: e.size || 62, color: C.blanco, lineHeight: 1.22, opacity: s, transform: `translateY(${(1 - s) * 30}px)`}}>{e.q}</div>
        <div style={{marginTop: 46, opacity: s2, display: 'flex', alignItems: 'center', gap: 22}}>
          <div style={{width: 10, height: 96, background: acento}} />
          <div>
            <div style={{fontFamily: F.titulo, fontSize: 40, color: C.blanco}}>{e.autor}</div>
            <div style={{fontFamily: F.texto, fontSize: 30, color: C.gris, marginTop: 4}}>{e.cargo}</div>
          </div>
        </div>
      </div>
    </Panel>
  );
};

// 9) Línea de tiempo (antecedentes)
export const LineaTiempo: React.FC<EP> = ({e, t, acento}) => {
  const n = e.items.length;
  const alto = interpolate(t, [0.02, 0.9], [0, 1], clamp);
  return (
    <Panel titulo={e.titulo} acento={acento} t={t} dur={e._dur}>
      <div style={{position: 'absolute', left: 110, top: 270, bottom: 70, width: 8, background: 'rgba(169,182,200,0.25)'}}>
        <div style={{width: 8, height: `${alto * 100}%`, background: acento}} />
      </div>
      <div style={{position: 'absolute', left: 80, right: 60, top: 260, display: 'flex', flexDirection: 'column', gap: 46}}>
        {e.items.map((it: any, i: number) => {
          const at = it.at ?? 0.08 + i * (0.8 / n);
          const s = useEntrada(t, at, e._dur);
          const col = it.color === 'rojo' ? C.rojo : acento;
          return (
            <div key={i} style={{display: 'flex', gap: 40, opacity: s, transform: `translateY(${(1 - s) * 30}px)`}}>
              <div style={{minWidth: 68, height: 68, borderRadius: 34, background: C.marino, border: `8px solid ${col}`}} />
              <div>
                <div style={{fontFamily: F.titulo, fontSize: 38, color: col === C.rojo ? '#FF8A8A' : C.celeste}}>{it.fecha}</div>
                <div style={{fontFamily: F.semi, fontSize: 40, color: C.blanco, lineHeight: 1.2, marginTop: 6}}>{it.t}</div>
              </div>
            </div>
          );
        })}
      </div>
    </Panel>
  );
};

// 10) Clima
const ICONOS: Record<string, string> = {sol: '☀️', luna: '🌙', nube: '☁️', sol_nube: '⛅', luna_nube: '☁️', lluvia: '🌧️', nieve: '❄️', viento: '💨', tormenta: '⛈️'};
export const Clima: React.FC<EP> = ({e, t, acento}) => {
  const s = useEntrada(t, 0, e._dur);
  return (
    <AbsoluteFill style={{background: e.cielo === 'noche' ? 'linear-gradient(180deg,#0B1533,#1E2A5A)' : 'linear-gradient(180deg,#1F4E8C 0%,#4C86C6 55%,#E8A87C 100%)'}}>
      <div style={{position: 'absolute', top: 60, width: '100%', textAlign: 'center', opacity: s}}>
        <div style={{fontFamily: F.semi, fontSize: 40, color: C.blanco}}>{e.ciudad}</div>
        <div style={{fontFamily: F.titulo, fontSize: 210, color: C.blanco, lineHeight: 1}}>
          <Contador v={e.temp} t={t} at={0.05} suf="°" />
        </div>
        <div style={{fontFamily: F.semi, fontSize: 40, color: C.blanco}}>{e.estado}</div>
        <div style={{fontFamily: F.titulo, fontSize: 44, color: C.blanco, marginTop: 10}}>Máx. {e.max}° · Mín. {e.min}°</div>
      </div>
      {e.horas && (
        <div style={{position: 'absolute', left: 50, right: 50, top: 500, display: 'flex', justifyContent: 'space-between', background: 'rgba(10,26,51,0.35)', borderRadius: 24, padding: '24px 20px'}}>
          {e.horas.map((h: any, i: number) => {
            const si = useEntrada(t, 0.3 + i * 0.07, e._dur);
            return (
              <div key={i} style={{textAlign: 'center', opacity: si, width: 140}}>
                <div style={{fontFamily: F.semi, fontSize: 30, color: C.blanco}}>{h.h}</div>
                <div style={{fontSize: 60, margin: '8px 0'}}>{ICONOS[h.icono] || '☁️'}</div>
                <div style={{fontFamily: F.titulo, fontSize: 40, color: C.blanco}}>{h.temp}°</div>
              </div>
            );
          })}
        </div>
      )}
      {e.alerta && (
        <div style={{position: 'absolute', left: 50, right: 50, bottom: 28, background: 'rgba(220,38,38,0.9)', borderRadius: 18, padding: '20px 26px', opacity: useEntrada(t, 0.55, e._dur)}}>
          <div style={{fontFamily: F.titulo, fontSize: 36, color: C.blanco}}>⚠ {e.alerta.titulo}</div>
          <div style={{fontFamily: F.texto, fontSize: 30, color: C.blanco, marginTop: 4}}>{e.alerta.t}</div>
        </div>
      )}
    </AbsoluteFill>
  );
};

// 11) Puentes internacionales (tiempos de espera)
export const Puentes: React.FC<EP> = ({e, t, acento}) => (
  <Panel titulo={e.titulo} acento={acento} t={t} dur={e._dur}>
    <div style={{position: 'absolute', left: 50, right: 50, top: 240}}>
      <div style={{display: 'flex', fontFamily: F.semi, fontSize: 26, color: C.gris, padding: '0 20px 12px'}}>
        <div style={{flex: 2.2}}>PUENTE</div>
        {(e.columnas || ['GENERAL', 'SENTRI', 'PEATONAL']).map((c: string) => <div key={c} style={{flex: 1, textAlign: 'right'}}>{c}</div>)}
      </div>
      {e.filas.map((f: any, i: number) => {
        const s = useEntrada(t, 0.1 + i * 0.12, e._dur);
        return (
          <div key={i} style={{display: 'flex', alignItems: 'center', background: 'rgba(19,48,92,0.8)', borderRadius: 12, padding: '22px 20px', marginBottom: 14,
            opacity: s, transform: `translateX(${(1 - s) * 60}px)`, borderLeft: `8px solid ${acento}`}}>
            <div style={{flex: 2.2, fontFamily: F.titulo, fontSize: 34, color: C.blanco}}>{f.puente}</div>
            {f.valores.map((v: string, j: number) => <div key={j} style={{flex: 1, textAlign: 'right', fontFamily: F.titulo, fontSize: 40, color: C.blanco}}>{v}</div>)}
          </div>
        );
      })}
      {e.hora && <div style={{fontFamily: F.texto, fontSize: 28, color: C.gris, marginTop: 10}}>{e.hora}</div>}
    </div>
  </Panel>
);

// 12) Cierre de marca
export const Cierre: React.FC<EP> = ({e, t}) => {
  const s = useEntrada(t, 0, e._dur);
  const s2 = useEntrada(t, 0.25, e._dur);
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: `radial-gradient(90% 60% at 50% 40%, ${C.marino2}, ${C.marino})`, alignItems: 'center', justifyContent: 'center'}}>
      <div style={{textAlign: 'center', transform: `scale(${0.85 + 0.15 * s})`, opacity: s}}>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 22}}>
          <div style={{width: 46, height: 46, borderRadius: 23, background: C.naranja, boxShadow: `0 0 ${30 + 10 * Math.sin(frame / 6)}px ${C.naranja}`}} />
          <div style={{fontFamily: F.titulo, fontSize: 84, color: C.blanco, letterSpacing: 2}}>IMPULSO</div>
        </div>
        <div style={{fontFamily: F.titulo, fontSize: 84, color: C.blanco, letterSpacing: 2, marginTop: -6}}>FRONTERIZO</div>
        <div style={{width: 520, height: 8, background: `linear-gradient(90deg, ${C.azul}, ${C.blanco}, ${C.rojo})`, margin: '26px auto'}} />
        <div style={{fontFamily: F.semi, fontSize: 38, color: C.gris, opacity: s2}}>Dos países. Una frontera.</div>
        <div style={{fontFamily: F.semi, fontSize: 38, color: C.gris, opacity: s2}}>Toda la información.</div>
        <div style={{marginTop: 50, opacity: s2}}>
          <Chip texto="SÍGUENOS EN FACEBOOK" color={C.azul} style={{fontSize: 34, padding: '16px 30px'}} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const ESCENAS: Record<string, React.FC<EP>> = {
  titular: Titular,
  mapa: MapaEscena,
  cifras: Cifras,
  barras: Barras,
  linea: Linea,
  foto: Foto,
  puntos: Puntos,
  cita: Cita,
  linea_tiempo: LineaTiempo,
  clima: Clima,
  puentes: Puentes,
  cierre: Cierre,
};
