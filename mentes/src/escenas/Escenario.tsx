import React from 'react';
import {C, Capa, EscenaProps, F, aparece, rango, rnd} from '../lib';

// Escenarios históricos genéricos en capas (fondo / medio / frente) con parallax.
// Son recreaciones artísticas: la etiqueta de aviso queda siempre en pantalla.

const Rayos: React.FC<{xs: number[]; y0: number; f: number; col?: string}> = ({xs, y0, f, col = C.oro}) => (
  <g style={{mixBlendMode: 'screen'}}>
    {xs.map((x, i) => {
      const o = 0.16 + 0.06 * Math.sin(f / 30 + i);
      return <polygon key={i} points={`${x - 40},${y0} ${x + 40},${y0} ${x + 330},1500 ${x - 90},1500`} fill={col} opacity={o} />;
    })}
  </g>
);

const Humo: React.FC<{f: number; n?: number; y?: number; col?: string; sem?: string}> = ({f, n = 7, y = 900, col = '#5A4634', sem = 'h'}) => (
  <g filter="url(#blurH)">
    {Array.from({length: n}).map((_, i) => {
      const x = ((rnd(sem + i) * 1400 + f * (0.6 + rnd(sem + 'v' + i))) % 1500) - 200;
      const r = 140 + rnd(sem + 'r' + i) * 160;
      return <ellipse key={i} cx={x} cy={y - rnd(sem + 'y' + i) * 350} rx={r * 1.6} ry={r} fill={col} opacity={0.22} />;
    })}
  </g>
);

const Brasas: React.FC<{f: number; n?: number; col?: string}> = ({f, n = 26, col = '#FFB25A'}) => (
  <g>
    {Array.from({length: n}).map((_, i) => {
      const vel = 1.2 + rnd('bv' + i) * 2.2;
      const y = 1500 - ((f * vel + rnd('by' + i) * 1500) % 1500);
      const x = rnd('bx' + i) * 1080 + Math.sin((f + i * 20) / 18) * 20;
      return <circle key={i} cx={x} cy={y} r={2 + rnd('br' + i) * 3} fill={col} opacity={0.5 + 0.5 * Math.sin(f / 5 + i)} />;
    })}
  </g>
);

const montes = (sem: string, base: number, alto: number, n: number) => {
  let d = `M-100 1500 L-100 ${base}`;
  for (let i = 0; i <= n; i++) {
    const x = -100 + (i / n) * 1300;
    const y = base - (i % 2 === 0 ? alto * (0.5 + rnd(sem + i) * 0.5) : alto * rnd(sem + 'b' + i) * 0.35);
    d += ` L${x} ${y}`;
  }
  return d + ' L1200 1500 Z';
};

const Defs = () => (
  <defs>
    <filter id="blurH" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40" /></filter>
    <filter id="blurS" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14" /></filter>
    <linearGradient id="vent" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#FFE7B0" /><stop offset="100%" stopColor="#C9A34E" /></linearGradient>
  </defs>
);

type Capas = {fondo: React.ReactNode; medio: React.ReactNode; frente: React.ReactNode; cielo: string};

const ESC: Record<string, (f: number, dur: number) => Capas> = {
  aula: (f) => ({
    cielo: 'linear-gradient(#2A1D12, #120C08)',
    fondo: (
      <>
        {[230, 540, 850].map((x, i) => (
          <g key={i}>
            <path d={`M${x - 90} 900 L${x - 90} 470 Q${x} 360 ${x + 90} 470 L${x + 90} 900 Z`} fill="url(#vent)" opacity={0.85} />
            <path d={`M${x} 380 L${x} 900 M${x - 90} 640 L${x + 90} 640`} stroke="#2A1D12" strokeWidth={10} />
          </g>
        ))}
        <Rayos xs={[230, 540, 850]} y0={900} f={f} />
      </>
    ),
    medio: (
      <>
        <rect x={0} y={1040} width={1080} height={460} fill="#1A120B" />
        <rect x={300} y={960} width={480} height={190} fill="#1F2A22" stroke="#5A4634" strokeWidth={10} />
        <text x={540} y={1075} textAnchor="middle" fill="#E8E2D0" opacity={0.75} fontFamily={F.titulo} fontSize={66} fontStyle="italic" letterSpacing={6}>ΦΙΛΟΛΟΓΙΑ</text>
        <text x={540} y={1125} textAnchor="middle" fill="#E8E2D0" opacity={0.45} fontFamily={F.titulo} fontSize={30} fontStyle="italic">Ὅμηρος · Αἰσχύλος · Πλάτων</text>
      </>
    ),
    frente: (
      <>
        {[0, 1, 2].map((k) => (
          <rect key={k} x={-60 + k * 30} y={1240 + k * 90} width={1200} height={60} rx={10} fill="#0C0806" opacity={0.95} />
        ))}
        <path d="M820 1500 L850 1150 L1010 1150 L1040 1500 Z" fill="#070504" />
        <rect x={830} y={1130} width={200} height={30} fill="#0E0906" />
      </>
    ),
  }),
  guerra: (f) => ({
    cielo: 'linear-gradient(#3A1C12 0%, #1C0E09 45%, #0A0605 100%)',
    fondo: (
      <>
        <ellipse cx={300} cy={1010} rx={420} ry={90} fill="#C4582A" opacity={0.35 + 0.1 * Math.sin(f / 7)} filter="url(#blurS)" />
        <ellipse cx={860} cy={1030} rx={300} ry={70} fill="#C4582A" opacity={0.28 + 0.08 * Math.sin(f / 5)} filter="url(#blurS)" />
        <Humo f={f} y={900} col="#4A3A2C" sem="g" />
        <path d={montes('gm', 1040, 90, 10)} fill="#140B07" />
      </>
    ),
    medio: (
      <>
        {[[180, 1130, 1], [470, 1100, 1.25], [800, 1140, 0.95]].map(([x, y, s], i) => (
          <g key={i} transform={`translate(${x} ${y}) scale(${s})`}>
            <path d="M-150 120 L0 -110 L150 120 Z" fill="#0F0906" />
            <path d="M-40 120 L0 30 L40 120 Z" fill={i === 1 ? '#E89A4A' : '#2A1A10'} opacity={i === 1 ? 0.7 + 0.2 * Math.sin(f / 4) : 1} />
            <line x1={0} y1={-110} x2={0} y2={-150} stroke="#0F0906" strokeWidth={6} />
          </g>
        ))}
      </>
    ),
    frente: (
      <>
        <rect x={0} y={1260} width={1080} height={300} fill="#070403" />
        <g transform="translate(120 1250)" stroke="#070403" strokeWidth={14} fill="none">
          <circle r={110} />
          {Array.from({length: 8}).map((_, i) => <line key={i} x1={0} y1={0} x2={Math.cos((i * Math.PI) / 4) * 110} y2={Math.sin((i * Math.PI) / 4) * 110} />)}
        </g>
        <Brasas f={f} />
      </>
    ),
  }),
  alpes: (f) => ({
    cielo: 'linear-gradient(#D8B878 0%, #8A6A43 30%, #2A1D12 62%, #0A0806 100%)',
    fondo: (
      <>
        <circle cx={760} cy={560} r={90} fill="#FFF0C8" opacity={0.75} filter="url(#blurS)" />
        <path d={montes('a1', 860, 330, 9)} fill="#6E5638" opacity={0.75} />
        <path d={montes('a2', 960, 280, 12)} fill="#4A3826" />
      </>
    ),
    medio: (
      <>
        <path d={montes('a3', 1060, 200, 8)} fill="#2A1E13" />
        <rect x={0} y={1060} width={1080} height={160} fill="#3A2C1C" opacity={0.9} />
        <rect x={0} y={1060} width={1080} height={160} fill="#FFE2A0" opacity={0.08 + 0.03 * Math.sin(f / 10)} />
      </>
    ),
    frente: (
      <>
        <path d="M-50 1500 L-50 1230 Q300 1180 540 1240 Q800 1290 1130 1210 L1130 1500 Z" fill="#0C0806" />
        <g transform={`translate(${rango(f, 0, 300, 380, 470)} 1205)`} fill="#050302">
          <circle cx={0} cy={-62} r={11} />
          <path d="M-10 -50 L10 -50 L14 -10 L6 30 L-6 30 L-14 -10 Z" />
          <line x1={16} y1={-30} x2={30} y2={28} stroke="#050302" strokeWidth={4} />
        </g>
      </>
    ),
  }),
  ciudad: (f) => ({
    cielo: 'linear-gradient(#4A2E1A 0%, #22150D 40%, #0A0705 100%)',
    fondo: (
      <>
        <path d="M-20 1000 L60 1000 L60 760 L140 760 L140 700 L180 640 L220 700 L220 1000 L360 1000 L360 820 L470 820 L470 540 L500 470 L530 540 L530 1000 L700 1000 L700 780 L820 780 L820 1000 L1100 1000 L1100 1500 L-20 1500 Z" fill="#160E09" />
        <Humo f={f} n={5} y={760} col="#6A4A30" sem="c" />
      </>
    ),
    medio: (
      <>
        <rect x={0} y={880} width={1080} height={70} fill="#1C120B" />
        {Array.from({length: 6}).map((_, i) => (
          <path key={i} d={`M${i * 190 - 30} 1300 L${i * 190 - 30} 1040 Q${i * 190 + 60} 930 ${i * 190 + 150} 1040 L${i * 190 + 150} 1300 Z`} fill="#E0A458" opacity={0.18 + 0.05 * Math.sin(f / 9 + i)} />
        ))}
        <rect x={0} y={950} width={1080} height={350} fill="url(#arcos)" opacity={0} />
      </>
    ),
    frente: (
      <>
        {Array.from({length: 7}).map((_, i) => (
          <rect key={i} x={i * 190 - 70} y={940} width={44} height={560} fill="#080504" />
        ))}
        <rect x={-20} y={910} width={1120} height={50} fill="#080504" />
        {[150, 720].map((x, i) => (
          <g key={i}>
            <circle cx={x} cy={1120} r={60} fill="#FFC57A" opacity={0.25 + 0.08 * Math.sin(f / 6 + i)} filter="url(#blurS)" />
            <circle cx={x} cy={1120} r={10} fill="#FFE2A8" />
          </g>
        ))}
        <rect x={0} y={1300} width={1080} height={260} fill="#060403" />
      </>
    ),
  }),
  estudio: (f) => ({
    cielo: 'linear-gradient(#1E150E, #0A0705)',
    fondo: (
      <>
        <rect x={640} y={420} width={300} height={420} fill="#2B3A4A" opacity={0.5} />
        <path d="M790 420 L790 840 M640 630 L940 630" stroke="#120C08" strokeWidth={12} />
        {Array.from({length: 5}).map((_, r) => (
          <g key={r}>
            <rect x={60} y={440 + r * 150} width={480} height={14} fill="#2A1D12" />
            {Array.from({length: 11}).map((_, k) => (
              <rect key={k} x={70 + k * 42} y={440 + r * 150 - 100 - rnd(`l${r}${k}`) * 30} width={34} height={100 + rnd(`l${r}${k}`) * 30} fill={['#4A2E1A', '#3A2A19', '#5A3E26', '#2A1D12'][k % 4]} />
            ))}
          </g>
        ))}
      </>
    ),
    medio: (
      <>
        <rect x={0} y={1120} width={1080} height={60} fill="#2A1A0F" />
        <rect x={0} y={1180} width={1080} height={400} fill="#120B07" />
        <circle cx={760} cy={1000} r={170 + 10 * Math.sin(f / 3)} fill="#FFB860" opacity={0.2} filter="url(#blurS)" />
        <rect x={748} y={1010} width={24} height={110} fill="#E8DCC0" />
        <path d={`M760 ${1010 - 44 - 4 * Math.sin(f / 2)} Q${776 + 3 * Math.sin(f / 3)} 990 760 1010 Q744 990 760 ${1010 - 44 - 4 * Math.sin(f / 2)} Z`} fill="#FFD27A" />
      </>
    ),
    frente: (
      <>
        <rect x={200} y={1060} width={360} height={60} fill="#D8C8A6" transform="rotate(-4 380 1090)" />
        <rect x={230} y={1020} width={300} height={44} fill="#4A2E1A" transform="rotate(3 380 1040)" />
      </>
    ),
  }),
};

export const Escenario: React.FC<EscenaProps> = ({esc, f, dur, at}) => {
  const e = (ESC[esc.fondo] ?? ESC.estudio)(f, dur);
  const rot = esc.rotulo;
  const tR = rot ? at(rot.at ?? 0.15) : 0;
  const oR = rot ? aparece(f, tR, 16) : 0;
  const temblor = esc.fondo === 'ciudad' ? Math.max(0, 1 - Math.abs(f - 10) / 14) * 10 : 0;
  return (
    <div style={{position: 'absolute', inset: 0, transform: `translate(${Math.sin(f * 2.3) * temblor}px, ${Math.cos(f * 2.9) * temblor}px)`}}>
      <div style={{position: 'absolute', inset: 0, background: e.cielo}} />
      <Capa p={0.15} f={f} dur={dur}><svg width={1080} height={1920} style={{position: 'absolute'}}><Defs />{e.fondo}</svg></Capa>
      <Capa p={0.45} f={f} dur={dur}><svg width={1080} height={1920} style={{position: 'absolute'}}><Defs />{e.medio}</svg></Capa>
      <Capa p={1} f={f} dur={dur}><svg width={1080} height={1920} style={{position: 'absolute'}}><Defs />{e.frente}</svg></Capa>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 700, background: `linear-gradient(to bottom, transparent, ${C.negro}E0 60%, ${C.negro})`}} />
      {rot && (
        <>
        <div style={{position: 'absolute', top: 420, left: 0, right: 0, height: 560, background: 'radial-gradient(ellipse at 50% 50%, #0A0806E6 0%, #0A080699 45%, transparent 70%)', opacity: oR}} />
        <div style={{position: 'absolute', top: 470, left: 0, right: 0, textAlign: 'center', opacity: oR, transform: `scale(${1.15 - 0.15 * oR})`}}>
          <div style={{fontFamily: F.titulo, fontSize: 250, color: C.oro, lineHeight: 1, textShadow: '0 10px 50px #000, 0 0 60px #000'}}>{rot.t}</div>
          <div style={{fontFamily: F.ui, fontWeight: 600, fontSize: 36, letterSpacing: 12, color: C.crema, marginTop: 10, textShadow: '0 4px 20px #000'}}>{rot.sub}</div>
        </div>
        </>
      )}
    </div>
  );
};
