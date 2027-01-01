import React from 'react';
import {C, Capa, EscenaProps, F, aparece, rango} from '../lib';

export type Rasgos = {
  pelo?: 'atras' | 'corto' | 'calvo' | 'largo' | 'rizado' | 'mono';
  bigote?: 'grande' | 'fino' | false;
  barba?: 'larga' | 'corta' | 'rizada' | false;
  ropa?: 'levita' | 'toga' | 'tunica' | 'hanfu' | 'peluca';
  gafas?: boolean;
};

// Busto grabado en claroscuro (recreación genérica; los rasgos salen del JSON)
export const Busto: React.FC<{r: Rasgos; luz?: number; id?: string}> = ({r, luz = 0.5, id = 'b'}) => {
  const pelo = r.pelo ?? 'corto';
  const ropa = r.ropa ?? 'levita';
  const ant = ropa === 'toga' || ropa === 'tunica';
  return (
    <svg viewBox="0 0 1080 1500" width="100%" height="100%" style={{overflow: 'visible'}}>
      <defs>
        <pattern id={`${id}h`} width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
          <line x1="0" y1="0" x2="0" y2="9" stroke="#000" strokeWidth="3.2" strokeOpacity="0.55" />
        </pattern>
        <pattern id={`${id}h2`} width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(-42)">
          <line x1="0" y1="0" x2="0" y2="12" stroke="#000" strokeWidth="2.4" strokeOpacity="0.4" />
        </pattern>
        <linearGradient id={`${id}piel`} x1="0" y1="0" x2="1" y2="0.25">
          <stop offset={`${Math.max(0, luz - 0.4) * 100}%`} stopColor="#B88A56" />
          <stop offset={`${luz * 100}%`} stopColor="#5E4028" />
          <stop offset={`${Math.min(100, (luz + 0.2) * 100)}%`} stopColor="#150E08" />
          <stop offset="100%" stopColor="#0A0705" />
        </linearGradient>
        <linearGradient id={`${id}ropa`} x1="0" y1="0" x2="1" y2="0.3">
          <stop offset="0%" stopColor={ant ? '#8E7B5E' : '#4A3A2A'} />
          <stop offset="45%" stopColor={ant ? '#4E4030' : '#1C140D'} />
          <stop offset="100%" stopColor="#0A0705" />
        </linearGradient>
        <linearGradient id={`${id}pelo`} x1="0" y1="0" x2="1" y2="0.4">
          <stop offset="0%" stopColor="#6B4F33" />
          <stop offset="55%" stopColor="#24180F" />
          <stop offset="100%" stopColor="#0B0806" />
        </linearGradient>
        <radialGradient id={`${id}ojo`}>
          <stop offset="0%" stopColor="#0A0604" stopOpacity="0.85" />
          <stop offset="55%" stopColor="#1A100A" stopOpacity="0.55" />
          <stop offset="100%" stopColor="#1A100A" stopOpacity="0" />
        </radialGradient>
        <filter id={`${id}rim`} x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation="7" />
        </filter>
        <clipPath id={`${id}clip`}>
          <path d={cuerpo(ant)} />
          <ellipse cx="540" cy="700" rx="172" ry="222" />
          <rect x="470" y="860" width="140" height="170" />
        </clipPath>
      </defs>

      {/* luz de borde */}
      <g filter={`url(#${id}rim)`} opacity={0.85}>
        <ellipse cx="528" cy="694" rx="176" ry="226" fill="none" stroke={C.oro} strokeWidth="10" strokeDasharray="520 900" strokeDashoffset="-560" />
        <path d={cuerpo(ant)} fill="none" stroke={C.oro} strokeWidth="9" strokeDasharray="700 3000" strokeDashoffset="-40" />
      </g>

      <rect x="474" y="860" width="132" height="160" fill={`url(#${id}piel)`} />
      {/* cuerpo */}
      <path d={cuerpo(ant)} fill={`url(#${id}ropa)`} />
      {ropa === 'levita' && (
        <g>
          <path d="M466 975 L540 1100 L614 975 L640 1030 L540 1240 L440 1030 Z" fill="#D9CBB0" opacity="0.8" />
          <path d="M505 990 Q540 1040 575 990 L560 1070 Q540 1090 520 1070 Z" fill="#20160E" />
          <path d="M440 1040 L330 1500 L480 1500 L540 1240 Z" fill="#120C08" opacity="0.9" />
          <path d="M640 1040 L760 1500 L600 1500 L540 1240 Z" fill="#070504" opacity="0.9" />
        </g>
      )}
      {ant && <path d="M300 1120 Q520 1040 760 1500 L650 1500 Q520 1180 330 1180 Z" fill="#B59F7C" opacity="0.35" />}
      {ropa === 'hanfu' && <path d="M470 1000 L610 1160 L640 1500 M610 1000 L470 1160" stroke="#C9B48A" strokeOpacity="0.5" strokeWidth="14" fill="none" />}

      {/* cuello y cabeza */}
      
      <ellipse cx="540" cy="700" rx="172" ry="222" fill={`url(#${id}piel)`} />
      {/* orejas */}
      <ellipse cx="370" cy="720" rx="22" ry="48" fill="#8B6440" />
      <ellipse cx="710" cy="720" rx="22" ry="48" fill="#1A120B" />
      {/* sombras de rasgos */}
      <ellipse cx="478" cy="672" rx="70" ry="44" fill={`url(#${id}ojo)`} />
      <ellipse cx="606" cy="672" rx="74" ry="48" fill={`url(#${id}ojo)`} />
      <path d="M436 636 Q478 620 522 636" stroke="#1E140C" strokeOpacity="0.55" strokeWidth="9" fill="none" strokeLinecap="round" />
      <path d="M560 636 Q604 620 648 636" stroke="#0C0806" strokeOpacity="0.6" strokeWidth="9" fill="none" strokeLinecap="round" />
      <ellipse cx="480" cy="674" rx="15" ry="7" fill="#0A0604" opacity="0.8" />
      <circle cx="485" cy="672" r="3" fill={C.crema} opacity="0.6" />
      <path d="M470 760 Q420 800 430 880" stroke="#000" strokeOpacity="0.18" strokeWidth="24" fill="none" />
      <ellipse cx="640" cy="780" rx="90" ry="150" fill="#000" opacity="0.35" />
      <path d="M530 660 Q516 740 522 770 Q540 784 562 772" stroke="#E0B47A" strokeOpacity="0.55" strokeWidth="6" fill="none" strokeLinecap="round" />
      <path d="M548 668 Q566 740 562 772" stroke="#0C0806" strokeOpacity="0.6" strokeWidth="10" fill="none" />
      {!r.bigote && !r.barba && <path d="M488 842 Q540 858 592 842" stroke="#2A1B10" strokeWidth="8" fill="none" strokeLinecap="round" />}

      {/* pelo */}
      {pelo === 'atras' && <path d="M362 690 Q350 470 540 452 Q760 460 724 700 Q712 590 650 540 Q560 500 470 530 Q392 570 362 690 Z" fill={`url(#${id}pelo)`} />}
      {pelo === 'corto' && <path d="M368 660 Q360 470 540 462 Q720 470 712 660 Q690 560 540 540 Q400 552 368 660 Z" fill={`url(#${id}pelo)`} />}
      {pelo === 'calvo' && <path d="M366 720 Q360 640 380 600 L392 700 Z M714 720 Q720 640 700 600 L688 700 Z" fill={`url(#${id}pelo)`} />}
      {pelo === 'largo' && <path d="M350 900 Q320 480 540 456 Q770 470 730 900 Q700 700 700 620 Q620 520 540 530 Q440 530 380 620 Q380 760 350 900 Z" fill={`url(#${id}pelo)`} />}
      {pelo === 'rizado' && (
        <g fill={`url(#${id}pelo)`}>
          {Array.from({length: 11}).map((_, i) => {
            const a = Math.PI * (0.05 + (i / 10) * 0.9);
            return <circle key={i} cx={540 - Math.cos(a) * 170} cy={690 - Math.sin(a) * 215} r={46} />;
          })}
        </g>
      )}
      {pelo === 'mono' && <path d="M380 640 Q380 470 540 462 Q700 470 700 640 Q640 560 540 556 Q440 560 380 640 Z M520 470 Q540 380 560 470 Z" fill={`url(#${id}pelo)`} />}
      {ropa === 'peluca' && (
        <path d="M340 1000 Q300 700 360 560 Q420 430 540 440 Q660 430 720 560 Q780 700 740 1000 Q700 880 700 760 Q700 600 540 560 Q380 600 380 760 Q380 880 340 1000 Z" fill="#B8A88A" opacity="0.9" />
      )}

      {/* bigote y barba */}
      {r.barba && (
        <path
          d={r.barba === 'larga' ? 'M380 770 Q400 1120 540 1170 Q680 1120 700 770 Q660 880 540 880 Q420 880 380 770 Z' : 'M392 780 Q420 990 540 1010 Q660 990 688 780 Q650 870 540 872 Q430 870 392 780 Z'}
          fill={`url(#${id}pelo)`}
        />
      )}
      {r.bigote === 'grande' && <path d="M440 842 Q452 782 540 790 Q628 782 640 842 Q640 880 612 876 Q580 820 540 834 Q500 820 468 876 Q440 880 440 842 Z" fill={`url(#${id}pelo)`} />}
      {r.bigote === 'fino' && <path d="M482 812 Q540 796 598 812" stroke="#24180F" strokeWidth="10" fill="none" />}
      {r.gafas && (
        <g stroke={C.oro} strokeOpacity="0.6" strokeWidth="4" fill="none">
          <circle cx="478" cy="668" r="40" />
          <circle cx="604" cy="668" r="40" />
          <path d="M518 664 L564 664" />
        </g>
      )}

      {/* grabado: trama sobre todo el busto */}
      <g clipPath={`url(#${id}clip)`}>
        <rect x="0" y="0" width="1080" height="1500" fill={`url(#${id}h)`} />
        <rect x="560" y="0" width="520" height="1500" fill={`url(#${id}h2)`} />
      </g>
    </svg>
  );
};

const cuerpo = (ant: boolean) =>
  ant
    ? 'M120 1500 Q150 1130 470 1010 L610 1010 Q930 1130 960 1500 Z'
    : 'M110 1500 Q130 1090 440 975 L640 975 Q950 1090 970 1500 Z';

export const Retrato: React.FC<EscenaProps> = ({esc, ep, f, dur, at}) => {
  const r = ep.filosofo?.rasgos ?? {};
  const luz = rango(f, 0, dur, 0.38, 0.62);
  const nombre = (esc.nombre ?? ep.filosofo?.nombre ?? '').split('\n');
  const oN = aparece(f, at(0.25), 20);
  const oS = aparece(f, at(0.5), 20);
  return (
    <>
      <Capa p={0.2} f={f} dur={dur}>
        <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse at 42% 36%, #3A2A18 0%, #150F0A 46%, ${C.negro} 80%)`}} />
        <div style={{position: 'absolute', top: 380, left: -60, right: -60, textAlign: 'center', fontFamily: F.titulo, fontSize: 420, color: C.dorado, opacity: 0.06, letterSpacing: -10, lineHeight: 1}}>
          {ep.filosofo?.corto}
        </div>
      </Capa>
      <Capa p={0.55} f={f} dur={dur} style={{top: 120, left: 150, right: 150, bottom: 640}}>
        <Busto r={r} luz={luz} id="ret" />
      </Capa>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 900, background: `linear-gradient(to bottom, transparent, ${C.negro}E8 55%, ${C.negro})`}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 1045, textAlign: 'center'}}>
        {nombre.map((l: string, i: number) => (
          <div key={i} style={{fontFamily: F.titulo, fontSize: i === nombre.length - 1 ? 132 : 64, letterSpacing: i === nombre.length - 1 ? 10 : 22, color: i === nombre.length - 1 ? C.oro : C.crema, lineHeight: 1.05, opacity: oN, transform: `translateY(${(1 - oN) * 24}px)`, textShadow: '0 6px 30px #000'}}>
            {l}
          </div>
        ))}
        <div style={{marginTop: 14, fontFamily: F.ui, fontWeight: 500, fontSize: 34, letterSpacing: 12, color: C.dorado, opacity: oS}}>{esc.sub}</div>
      </div>
    </>
  );
};
