import React from 'react';
import {Img, staticFile} from 'remotion';
import {C, Capa, EscenaProps, F, LogoIR, aparece, rango, rnd} from '../lib';
import {Busto} from './Retrato';

const Fondo: React.FC<{f: number; dur: number; tono?: string}> = ({f, dur, tono = '#24190F'}) => (
  <Capa p={0.15} f={f} dur={dur}>
    <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse at 50% 40%, ${tono}, ${C.negro} 72%)`}} />
    <Img src={staticFile('comun/papel.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', opacity: 0.06, mixBlendMode: 'screen'}} />
  </Capa>
);

// ------------------------------------------------ línea del tiempo (vertical)
export const Linea: React.FC<EscenaProps> = ({esc, f, dur, at}) => {
  const hitos: any[] = esc.hitos ?? [];
  const y0 = 430, y1 = 1260;
  const ys = hitos.map((_, i) => y0 + (i / Math.max(1, hitos.length - 1)) * (y1 - y0));
  const activo = hitos.reduce((a, h, i) => (f >= at(h.at) ? i : a), -1);
  const tUlt = hitos.length ? at(hitos[hitos.length - 1].at) : dur;
  const yLinea = y0 + (y1 - y0) * rango(f, at(hitos[0]?.at ?? 0), tUlt);
  return (
    <>
      <Fondo f={f} dur={dur} />
      <Capa p={0.4} f={f} dur={dur}>
        <svg width={1080} height={1920} style={{position: 'absolute'}}>
          <line x1={250} y1={y0 - 40} x2={250} y2={y1 + 40} stroke={C.dorado} strokeOpacity={0.2} strokeWidth={4} />
          <line x1={250} y1={y0} x2={250} y2={yLinea} stroke={C.oro} strokeWidth={5} />
          {hitos.map((h, i) => {
            const t = at(h.at);
            const o = aparece(f, t, 10);
            const on = i === activo;
            return (
              <g key={i} opacity={0.25 + 0.75 * o}>
                <circle cx={250} cy={ys[i]} r={on ? 20 : 14} fill={o > 0.5 ? C.oro : C.negro} stroke={C.oro} strokeWidth={4} />
                {on && <circle cx={250} cy={ys[i]} r={20 + ((f - t) % 30)} fill="none" stroke={C.oro} strokeOpacity={1 - ((f - t) % 30) / 30} strokeWidth={3} />}
                <text x={300} y={ys[i] - 8} fill={on ? C.oro : C.dorado} fontFamily={F.titulo} fontSize={on ? 76 : 60}>{h.anio}</text>
                <text x={302} y={ys[i] + 44} fill={C.crema} fontFamily={F.ui} fontWeight={600} fontSize={28} letterSpacing={4} opacity={0.9}>{h.t}</text>
              </g>
            );
          })}
        </svg>
      </Capa>
    </>
  );
};

// ------------------------------------------------ manuscrito con cita verificada
export const Manuscrito: React.FC<EscenaProps> = ({esc, f, dur, at}) => {
  const lineas: string[] = (esc.cita ?? '').split('\n');
  const total = lineas.join('').length;
  const prog = rango(f, at(0), at(0.9), 0, 1);
  let acum = 0;
  const oOrig = aparece(f, at(0.95), 14);
  const sweep = rango(f, 0, dur, -40, 140);
  const garabatos = React.useMemo(
    () => Array.from({length: 14}).map((_, i) => {
      let d = `M90 ${120 + i * 56}`;
      for (let k = 0; k < 18; k++) d += ` q 12 ${-10 - rnd('g' + i + k) * 14} 24 0 t 18 0`;
      return d;
    }),
    [],
  );
  return (
    <>
      <Fondo f={f} dur={dur} tono="#2A1D12" />
      <Capa p={0.5} f={f} dur={dur} style={{display: 'flex', justifyContent: 'center'}}>
        <div style={{position: 'absolute', top: 340, width: 880, height: 1000, transform: 'rotate(-1.6deg)', boxShadow: '0 40px 90px #000, 0 0 0 1px #0004', overflow: 'hidden'}}>
          <Img src={staticFile('comun/papel.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover'}} />
          <div style={{position: 'absolute', inset: 0, background: 'radial-gradient(ellipse at 50% 45%, transparent 45%, #5A3E26AA 90%, #2A1D12 110%)'}} />
          <svg width={880} height={1000} style={{position: 'absolute', opacity: 0.16}}>
            {garabatos.map((d, i) => <path key={i} d={d} stroke={C.tinta} strokeWidth={2.2} fill="none" />)}
          </svg>
          <div style={{position: 'absolute', top: 360, left: 70, right: 70, textAlign: 'center'}}>
            {lineas.map((l, i) => {
              const ini = acum / total;
              acum += l.length;
              const fin = acum / total;
              const k = Math.max(0, Math.min(1, (prog - ini) / Math.max(0.01, fin - ini)));
              return (
                <div key={i} style={{position: 'relative', fontFamily: F.titulo, fontStyle: 'italic', fontSize: lineas.length > 2 ? 78 : 92, lineHeight: 1.15, color: C.tinta, clipPath: `inset(0 ${(1 - k) * 100}% 0 0)`}}>
                  {i === 0 ? '«' : ''}{l}{i === lineas.length - 1 ? '»' : ''}
                </div>
              );
            })}
            {esc.original && (
              <div style={{marginTop: 46, fontFamily: F.titulo, fontStyle: 'italic', fontSize: 38, color: '#5A3E26', opacity: oOrig}}>{esc.original}</div>
            )}
          </div>
          <div style={{position: 'absolute', bottom: 70, left: 60, right: 60, textAlign: 'center', fontFamily: F.ui, fontWeight: 600, fontSize: 24, letterSpacing: 3, color: '#4A2E1A', opacity: aparece(f, 10, 16)}}>
            {esc.ref}
          </div>
          <div style={{position: 'absolute', inset: 0, background: `linear-gradient(105deg, transparent ${sweep - 20}%, #FFF6D855 ${sweep}%, transparent ${sweep + 20}%)`, mixBlendMode: 'soft-light'}} />
        </div>
      </Capa>
    </>
  );
};

// ------------------------------------------------ idea (concepto con figura animada)
const Figura: React.FC<{tipo: string; f: number; dur: number; at: (x: number) => number}> = ({tipo, f, at}) => {
  if (tipo === 'circulo') {
    const giro = f * 1.6;
    const drawn = rango(f, 0, at(0.35));
    const R = 300, cx = 540, cy = 760;
    const circ = 2 * Math.PI * R;
    const a = (giro * Math.PI) / 180 - Math.PI / 2;
    return (
      <svg width={1080} height={1920} style={{position: 'absolute'}}>
        <circle cx={cx} cy={cy} r={R + 60} fill="none" stroke={C.dorado} strokeOpacity={0.15} strokeWidth={2} />
        {Array.from({length: 60}).map((_, i) => {
          const b = (i / 60) * Math.PI * 2;
          const big = i % 5 === 0;
          return <line key={i} x1={cx + Math.cos(b) * (R + 24)} y1={cy + Math.sin(b) * (R + 24)} x2={cx + Math.cos(b) * (R + (big ? 50 : 38))} y2={cy + Math.sin(b) * (R + (big ? 50 : 38))} stroke={C.dorado} strokeOpacity={big ? 0.7 : 0.3} strokeWidth={big ? 3 : 1.5} />;
        })}
        <circle cx={cx} cy={cy} r={R} fill="none" stroke={C.oro} strokeWidth={6} strokeDasharray={circ} strokeDashoffset={circ * (1 - drawn)} transform={`rotate(-90 ${cx} ${cy})`} />
        {Array.from({length: 12}).map((_, i) => {
          const b = a - i * 0.06;
          return <circle key={i} cx={cx + Math.cos(b) * R} cy={cy + Math.sin(b) * R} r={16 - i * 1.1} fill={C.oro} opacity={(1 - i / 12) * drawn} />;
        })}
        <circle cx={cx} cy={cy} r={R * 0.55} fill="none" stroke={C.dorado} strokeOpacity={0.25} strokeWidth={2} strokeDasharray="4 12" transform={`rotate(${-giro * 0.5} ${cx} ${cy})`} />
      </svg>
    );
  }
  if (tipo === 'vacio') {
    const caida = at(0.32);
    const cx = 540;
    const cols = [170, 355, 540, 725, 910];
    const hueco = rango(f, caida, caida + 40);
    return (
      <svg width={1080} height={1920} style={{position: 'absolute', top: -95}}>
        <defs>
          <radialGradient id="vac"><stop offset="0%" stopColor="#000" /><stop offset="70%" stopColor="#000" stopOpacity={0.9} /><stop offset="100%" stopColor="#000" stopOpacity={0} /></radialGradient>
        </defs>
        <path d="M110 470 L540 330 L970 470 Z" fill="none" stroke={C.oro} strokeWidth={5} />
        <rect x={110} y={470} width={860} height={36} fill="none" stroke={C.oro} strokeWidth={5} />
        <rect x={90} y={1130} width={900} height={40} fill="none" stroke={C.oro} strokeWidth={5} />
        {cols.map((x, i) => {
          if (x !== cx) return <rect key={i} x={x - 38} y={506} width={76} height={624} fill="#2A1D12" stroke={C.oro} strokeWidth={4} />;
          return Array.from({length: 6}).map((_, k) => {
            const t = Math.max(0, f - caida - k * 3);
            const y = 506 + k * 104 + 0.35 * t * t;
            const r = t * (rnd('c' + k) - 0.5) * 3;
            return <rect key={k} x={x - 38} y={y} width={76} height={100} fill="#2A1D12" stroke={C.oro} strokeWidth={4} opacity={Math.max(0, 1 - t / 45)} transform={`rotate(${r} ${x} ${y + 50})`} />;
          });
        })}
        <ellipse cx={cx} cy={820} rx={60 + 240 * hueco} ry={60 + 300 * hueco} fill="url(#vac)" opacity={hueco} />
        {Array.from({length: 30}).map((_, i) => {
          const ang = rnd('p' + i) * Math.PI * 2;
          const d = 420 * (1 - ((f * 0.012 + rnd('q' + i)) % 1));
          return <circle key={i} cx={cx + Math.cos(ang) * d} cy={820 + Math.sin(ang) * d * 1.2} r={3} fill={C.oro} opacity={hueco * (d / 420)} />;
        })}
      </svg>
    );
  }
  // escalera
  const n = 7;
  const paso = rango(f, at(0.05), at(0.85), 0, n);
  const sx = (i: number) => 180 + i * 105;
  const sy = (i: number) => 1060 - i * 90;
  const k = Math.min(n - 1, Math.floor(paso));
  const fr = paso - Math.floor(paso);
  const px = sx(k) + 50 + fr * 105;
  const py = sy(k) - Math.sin(fr * Math.PI) * 30 - fr * 90;
  return (
    <svg width={1080} height={1920} style={{position: 'absolute'}}>
      <defs>
        <radialGradient id="cima"><stop offset="0%" stopColor="#FFE9B0" stopOpacity={0.7} /><stop offset="100%" stopColor="#FFE9B0" stopOpacity={0} /></radialGradient>
      </defs>
      <circle cx={900} cy={420} r={340} fill="url(#cima)" opacity={0.5 + 0.5 * paso / n} />
      {Array.from({length: n}).map((_, i) => {
        const o = Math.max(0, Math.min(1, paso - i + 1.2));
        return <rect key={i} x={sx(i)} y={sy(i)} width={105} height={1110 - sy(i)} fill="#2A1D12" stroke={C.oro} strokeWidth={4} opacity={o} transform={`translate(0 ${(1 - o) * 30})`} />;
      })}
      <g transform={`translate(${px} ${py})`} fill={C.negro} stroke={C.oro} strokeWidth={3}>
        <circle cx={0} cy={-120} r={20} />
        <path d="M-18 -98 L18 -98 L22 -40 L12 0 L-12 0 L-22 -40 Z" />
      </g>
    </svg>
  );
};

export const Idea: React.FC<EscenaProps> = ({esc, f, dur, at}) => {
  const tC = at(esc.conceptoAt ?? 0.62);
  const o = aparece(f, tC, 18);
  return (
    <>
      <Fondo f={f} dur={dur} tono={esc.figura === 'vacio' ? '#1A120B' : '#2A1D12'} />
      <Capa p={0.5} f={f} dur={dur}>
        <Figura tipo={esc.figura} f={f} dur={dur} at={at} />
      </Capa>
      <div style={{position: 'absolute', top: esc.figura === 'circulo' ? 705 : 1150, left: 0, right: 0, textAlign: 'center', opacity: o, transform: `scale(${1.2 - 0.2 * o})`}}>
        <div style={{fontFamily: F.titulo, fontSize: esc.concepto?.length > 10 ? 104 : 124, letterSpacing: 10, color: C.oro, textShadow: '0 6px 40px #000, 0 0 20px #000'}}>{esc.concepto}</div>
      </div>
      <div style={{position: 'absolute', top: esc.figura === 'circulo' ? 1130 : 1290, left: 60, right: 60, textAlign: 'center', opacity: aparece(f, tC + 8, 16), fontFamily: F.ui, fontWeight: 500, fontSize: 25, letterSpacing: 5, color: C.crema}}>
        {esc.sub}
      </div>
    </>
  );
};

// ------------------------------------------------ archivo: dos columnas (contraste)
export const Archivo: React.FC<EscenaProps> = ({esc, f, dur, at}) => {
  const L = esc.izq ?? {}, R = esc.der ?? {};
  const oL = aparece(f, at(0.02), 16);
  const oR = aparece(f, at(R.at ?? 0.55), 16);
  const Panel = ({p, o, lado}: {p: any; o: number; lado: number}) => (
    <div style={{position: 'absolute', top: 470, width: 470, left: lado ? 565 : 45, height: 760, opacity: o, transform: `translateY(${(1 - o) * 30}px)`, border: `1.5px solid ${C.dorado}66`, background: '#0A0806C0', padding: '46px 30px', boxSizing: 'border-box', textAlign: 'center'}}>
      <div style={{fontFamily: F.titulo, fontSize: 68, color: lado ? C.oro : C.crema, lineHeight: 1}}>{p.t}</div>
      <div style={{fontFamily: F.ui, fontWeight: 600, fontSize: 19, letterSpacing: 3, color: C.dorado, marginTop: 16}}>{p.sub}</div>
      <div style={{height: 2, background: `${C.dorado}55`, margin: '34px 40px'}} />
      {(p.items ?? []).map((t: string, i: number) => (
        <div key={i} style={{fontFamily: F.texto, fontWeight: 600, fontSize: 40, color: C.crema, lineHeight: 1.25, marginBottom: 8}}>{t}</div>
      ))}
    </div>
  );
  return (
    <>
      <Fondo f={f} dur={dur} tono="#1E150E" />
      <Capa p={0.2} f={f} dur={dur}>
        <svg width={1080} height={1920} style={{position: 'absolute', opacity: 0.35}}>
          {Array.from({length: 6}).map((_, r) => (
            <g key={r}>
              <rect x={0} y={420 + r * 160} width={1080} height={10} fill="#2A1D12" />
              {Array.from({length: 24}).map((_, k) => (
                <rect key={k} x={k * 46 + 4} y={420 + r * 160 - 110} width={38} height={110} fill={['#3A2A19', '#2A1D12', '#4A3826'][(k + r) % 3]} />
              ))}
            </g>
          ))}
        </svg>
      </Capa>
      <Capa p={0.45} f={f} dur={dur}>
        <Panel p={L} o={oL} lado={0} />
        <Panel p={R} o={oR} lado={1} />
      </Capa>
    </>
  );
};

// ------------------------------------------------ legado: ramas que salen del retrato
export const Legado: React.FC<EscenaProps> = ({esc, ep, f, dur, at}) => {
  const ramas: string[] = esc.ramas ?? [];
  const cx = 540, cy = 640;
  return (
    <>
      <Fondo f={f} dur={dur} />
      <Capa p={0.35} f={f} dur={dur}>
        <svg width={1080} height={1920} style={{position: 'absolute'}}>
          {ramas.map((_, i) => {
            const x = 180 + (i / Math.max(1, ramas.length - 1)) * 720;
            const y = 1130 + (i % 2) * 90;
            const k = rango(f, at(0.1 + i * 0.18), at(0.3 + i * 0.18));
            const len = 700;
            return (
              <g key={i}>
                <path d={`M${cx} ${cy + 230} C ${cx} ${cy + 380}, ${x} ${y - 250}, ${x} ${y - 40}`} fill="none" stroke={C.oro} strokeWidth={4} strokeDasharray={len} strokeDashoffset={len * (1 - k)} />
                <circle cx={x} cy={y - 40} r={12 * k} fill={C.oro} />
              </g>
            );
          })}
          <circle cx={cx} cy={cy} r={236} fill="#1A120B" stroke={C.oro} strokeWidth={5} />
        </svg>
        <div style={{position: 'absolute', left: cx - 230, top: cy - 230, width: 460, height: 460, borderRadius: '50%', overflow: 'hidden'}}>
          <div style={{position: 'absolute', left: -50, top: -95, width: 560, height: 778}}>
            <Busto r={ep.filosofo?.rasgos ?? {}} luz={0.5} id="leg" />
          </div>
        </div>
        {ramas.map((t, i) => {
          const x = 180 + (i / Math.max(1, ramas.length - 1)) * 720;
          const y = 1130 + (i % 2) * 90;
          const o = aparece(f, at(0.3 + i * 0.18) - 4, 12);
          return (
            <div key={i} style={{position: 'absolute', left: x - 200, width: 400, top: y - 10, textAlign: 'center', opacity: o, fontFamily: F.ui, fontWeight: 700, fontSize: 28, letterSpacing: 4, color: C.crema, textShadow: '0 3px 12px #000'}}>
              {t}
            </div>
          );
        })}
      </Capa>
    </>
  );
};

// ------------------------------------------------ cierre: la pregunta + marca
export const Cierre: React.FC<EscenaProps> = ({esc, ep, f, dur, at, lin, fps}) => {
  const lineas: string[] = (esc.pregunta ?? '').split('\n');
  const lead: string[] = (esc.lead ?? '').split('\n').filter(Boolean);
  const tFin = (lin.voz + lin.vdur) * fps;
  const oMarca = aparece(f, tFin - 6, 18);
  return (
    <>
      <Fondo f={f} dur={dur} tono="#2A1D12" />
      <div style={{position: 'absolute', top: 250, left: 0, right: 0, display: 'flex', justifyContent: 'center', opacity: aparece(f, 0, 20)}}>
        <LogoIR size={250} f={f} />
      </div>
      <div style={{position: 'absolute', top: 560, left: 50, right: 50, textAlign: 'center'}}>
        {lead.map((l, i) => (
          <div key={i} style={{fontFamily: F.ui, fontWeight: 600, fontSize: 32, letterSpacing: 8, color: C.dorado, opacity: aparece(f, at(0.02 + i * 0.16), 12), marginBottom: 8}}>{l}</div>
        ))}
        <div style={{height: 40}} />
        {lineas.map((l, i) => {
          const o = aparece(f, at(0.42 + i * 0.17), 14);
          return (
            <div key={i} style={{fontFamily: F.titulo, fontSize: 92, lineHeight: 1.12, color: i === lineas.length - 1 ? C.oro : C.crema, opacity: o, transform: `translateY(${(1 - o) * 18}px)`}}>{l}</div>
          );
        })}
      </div>
      <div style={{position: 'absolute', top: 1290, left: 0, right: 0, textAlign: 'center', opacity: oMarca}}>
        <div style={{fontFamily: F.ui, fontWeight: 600, fontSize: 24, letterSpacing: 8, color: C.dorado}}>{esc.firma ?? ep.serie}</div>
        <div style={{fontFamily: F.ui, fontWeight: 800, fontSize: 58, letterSpacing: 12, color: C.crema, marginTop: 18}}>IMPULSO REAL</div>
        <div style={{display: 'inline-block', marginTop: 30, fontFamily: F.ui, fontWeight: 700, fontSize: 30, letterSpacing: 6, color: C.negro, background: C.oro, padding: '16px 46px', transform: `scale(${1 + 0.04 * Math.sin(f / 6)})`}}>SEGUIR +</div>
      </div>
    </>
  );
};
