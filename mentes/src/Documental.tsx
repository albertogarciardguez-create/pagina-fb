import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, EscenaProps, F, Kicker, Linea as TLinea, Palabra, Props, Sello, aparece, clamp, norm, rango, rnd, useFuentes} from './lib';
import {Retrato} from './escenas/Retrato';
import {Mapa} from './escenas/Mapa';
import {Escenario} from './escenas/Escenario';
import {Archivo, Cierre, Idea, Legado, Linea, Manuscrito} from './escenas/Graficos';
import {Imagen} from './escenas/Imagen';

const TIPOS: Record<string, React.FC<EscenaProps>> = {
  retrato: Retrato, mapa: Mapa, escenario: Escenario, linea: Linea, manuscrito: Manuscrito,
  idea: Idea, archivo: Archivo, legado: Legado, cierre: Cierre, imagen: Imagen,
};
const CRUCE = 12; // cuadros de transición entre escenas

// ------------------------------------------------ subtítulos cinematográficos
type Trozo = {ws: Palabra[]; s: number; e: number};
const trozos = (ws: Palabra[]): Trozo[] => {
  const out: Trozo[] = [];
  let cur: Palabra[] = [];
  const cerrar = () => { if (cur.length) out.push({ws: cur, s: cur[0].s, e: cur[cur.length - 1].e}); cur = []; };
  ws.forEach((w, i) => {
    cur.push(w);
    const chars = cur.map((x) => x.w).join(' ').length;
    const sig = ws[i + 1];
    const debil = /^(el|la|los|las|de|del|su|sus|a|al|y|e|en|que|un|una|no|se|lo|por|con|es)$/i.test(w.w);
    if (/[.,;:?!»]$/.test(w.w) || (sig && sig.s - w.e > 0.3)) cerrar();
    else if ((cur.length >= 4 || chars > 20) && !(debil && cur.length < 6)) cerrar();
  });
  cerrar();
  return out.map((t, i) => ({...t, e: out[i + 1] ? out[i + 1].s : t.e + 0.5}));
};

const Subtitulos: React.FC<{lin: TLinea; clave: string[]; f: number; fps: number}> = ({lin, clave, f, fps}) => {
  const ts = React.useMemo(() => trozos(lin.words), [lin]);
  const t = f / fps;
  const actual = ts.find((x) => t >= x.s - 0.05 && t < x.e);
  if (!actual) return null;
  const claves = new Set(clave.map(norm));
  const o = clamp((t - actual.s + 0.05) / 0.12);
  return (
    <div style={{position: 'absolute', top: 1440, left: 60, right: 60, textAlign: 'center', opacity: o, transform: `translateY(${(1 - o) * 8}px)`}}>
      {actual.ws.map((w, i) => {
        const on = t >= w.s && t < w.e + 0.08;
        const k = claves.has(norm(w.w));
        return (
          <span key={i} style={{fontFamily: F.texto, fontWeight: 600, fontStyle: k ? 'italic' : 'normal', fontSize: 76, lineHeight: 1.15, color: k ? C.oro : on ? '#FFF6E0' : '#E9DDC2CC', textShadow: '0 4px 18px #000, 0 0 40px #000, 0 2px 3px #000', margin: '0 10px', display: 'inline-block'}}>
            {w.w}
          </span>
        );
      })}
    </div>
  );
};

// ------------------------------------------------ película antigua
const Pelicula: React.FC<{f: number; cortes: number[]}> = ({f, cortes}) => {
  const k = Math.floor(f / 2) % 6;
  const ox = Math.floor(rnd('gx' + f) * 200), oy = Math.floor(rnd('gy' + f) * 300);
  const parpadeo = 0.035 * (rnd('fl' + Math.floor(f / 2)) - 0.5);
  const rayas = rnd('r' + Math.floor(f / 3)) > 0.82;
  const cerca = cortes.reduce((m, c) => Math.min(m, Math.abs(f - c)), 999);
  const destello = Math.max(0, 1 - cerca / 9);
  return (
    <>
      <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse at 50% 45%, transparent 48%, #000000B0 100%)`}} />
      <Img src={staticFile(`comun/grano_${k}.png`)} style={{position: 'absolute', left: -ox, top: -oy, width: 1080 + 200, height: 1920 + 300, opacity: 0.55, mixBlendMode: 'overlay'}} />
      <div style={{position: 'absolute', inset: 0, background: parpadeo > 0 ? '#FFF3D0' : '#000', opacity: Math.abs(parpadeo)}} />
      {rayas && <div style={{position: 'absolute', top: 0, bottom: 0, left: rnd('rx' + Math.floor(f / 3)) * 1080, width: 2, background: '#F5E6C8', opacity: 0.18}} />}
      {Array.from({length: 3}).map((_, i) => (
        rnd('p' + i + Math.floor(f / 4)) > 0.7 ? <div key={i} style={{position: 'absolute', left: rnd('px' + i + f) * 1080, top: rnd('py' + i + f) * 1920, width: 3 + rnd('ps' + i) * 5, height: 3 + rnd('ps' + i) * 5, borderRadius: '50%', background: '#EFE3C8', opacity: 0.35}} /> : null
      ))}
      {destello > 0 && (
        <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse at ${30 + rnd('lk' + cerca) * 40}% 40%, #FFC96A, #C9A34E55 40%, transparent 70%)`, opacity: destello * 0.55, mixBlendMode: 'screen'}} />
      )}
    </>
  );
};

const Polvo: React.FC<{f: number}> = ({f}) => (
  <>
    {Array.from({length: 22}).map((_, i) => {
      const x = (rnd('dx' + i) * 1080 + f * (0.3 + rnd('dv' + i) * 0.5)) % 1080;
      const y = (rnd('dy' + i) * 1920 - f * (0.2 + rnd('dw' + i) * 0.4) + 1920 * 4) % 1920;
      return <div key={i} style={{position: 'absolute', left: x, top: y, width: 4, height: 4, borderRadius: '50%', background: C.oro, opacity: 0.18 + 0.2 * Math.sin(f / 20 + i), boxShadow: `0 0 8px ${C.oro}`}} />;
    })}
  </>
);

// ------------------------------------------------ composición principal
export const Documental: React.FC<Props> = ({ep, linea}) => {
  useFuentes();
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const cortes = linea.escenas.slice(1).map((l) => Math.round(l.t0 * fps));
  const actualIdx = linea.escenas.reduce((a, l, i) => (frame >= Math.round(l.t0 * fps) ? i : a), 0);
  const escAct = ep.escenas[actualIdx];
  const linAct = linea.escenas[actualIdx];
  const fLocal = frame - Math.round(linAct.t0 * fps);
  const num = String(ep.numero ?? 1).padStart(2, '0');
  const oHud = rango(frame, 8, 30);
  const esCierre = escAct.tipo === 'cierre';

  return (
    <AbsoluteFill style={{background: C.negro, overflow: 'hidden'}}>
      <Audio src={staticFile(`${ep.id}/mezcla.wav`)} />
      {linea.escenas.map((lin, i) => {
        const esc = ep.escenas[i];
        const Comp = TIPOS[esc.tipo] ?? Escenario;
        const ini = Math.round(lin.t0 * fps);
        const durF = Math.round(lin.dur * fps);
        const from = Math.max(0, ini - (i ? CRUCE : 0));
        const largo = durF + (i ? CRUCE : 0) + (i < linea.escenas.length - 1 ? CRUCE : 0);
        return (
          <Sequence key={i} from={from} durationInFrames={largo} layout="none">
            <Tramo i={i} ini={ini} durF={durF}>
              {(f) => {
                const at = (x: number) => (lin.voz + x * lin.vdur) * fps;
                const empuje = 1.0 + 0.055 * clamp(f / durF) + (esc.zoom ?? 0) * clamp(f / durF);
                return (
                  <div style={{position: 'absolute', inset: 0, transform: `scale(${empuje})`, transformOrigin: esc.origen ?? '50% 42%'}}>
                    <Comp esc={esc} lin={lin} ep={ep} f={f} fps={fps} dur={durF} at={at} />
                  </div>
                );
              }}
            </Tramo>
          </Sequence>
        );
      })}

      <Polvo f={frame} />
      <Pelicula f={frame} cortes={cortes} />

      {/* identidad de la serie */}
      {!esCierre && (
        <div style={{position: 'absolute', top: 100, left: 0, right: 0, textAlign: 'center', opacity: oHud * 0.95}}>
          <div style={{fontFamily: F.ui, fontWeight: 600, fontSize: 24, letterSpacing: 9, color: C.dorado}}>
            {ep.serie} <span style={{color: C.naranja}}>·</span> EP. {num}
          </div>
          <div style={{width: 120, height: 2, background: C.dorado, opacity: 0.6, margin: '16px auto 0'}} />
        </div>
      )}
      {escAct.kicker && <Kicker key={'k' + actualIdx} t={escAct.kicker} f={fLocal} />}
      {escAct.sello && !esCierre && <Sello key={'s' + actualIdx} t={escAct.sello} f={fLocal} />}
      {!esCierre && !escAct.sinSubt && (
        <Subtitulos lin={linAct} clave={escAct.clave ?? []} f={fLocal} fps={fps} />
      )}
      <div style={{position: 'absolute', bottom: 265, left: 56, fontFamily: F.ui, fontWeight: 600, fontSize: 18, letterSpacing: 4, color: C.crema, opacity: 0.45}}>
        {ep.aviso ?? 'ILUSTRACIONES: RECREACIÓN ARTÍSTICA'}
      </div>
    </AbsoluteFill>
  );
};

// cada escena: cuadro local + fundido cruzado
const Tramo: React.FC<{i: number; ini: number; durF: number; children: (f: number) => React.ReactNode}> = ({i, ini, durF, children}) => {
  const frame = useCurrentFrame(); // relativo a la Sequence
  const abs = frame + Math.max(0, ini - (i ? CRUCE : 0));
  const f = abs - ini;
  const oIn = i ? aparece(f, -CRUCE, CRUCE) : 1;
  return <div style={{position: 'absolute', inset: 0, opacity: oIn}}>{children(f)}</div>;
};
