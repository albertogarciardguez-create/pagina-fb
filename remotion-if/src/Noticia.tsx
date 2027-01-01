import React from 'react';
import {AbsoluteFill, Audio, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, F, FPS, PLANTILLAS, Plantilla} from './tema';
import {ALTO_ESCENARIO, ESCENAS, Escena} from './Escenas';
import {cargarFuentes} from './fuentes';

cargarFuentes();

export type Palabra = {t: string; ini: number; fin: number};
export type Bloque = {ini: number; fin: number; w: Palabra[]};

export type NoticiaProps = {
  id: string;
  plantilla: Plantilla;
  fecha: string; // «31 DIC 2026»
  lugar: string; // «CIUDAD JUÁREZ, CHIH.»
  seccion?: string;
  banda?: {titulo: string; fuente?: string};
  ticker?: string[];
  escenas: Escena[];
  audio?: string;
  duracion: number; // s
  subtitulos?: Bloque[];
  portada?: {titulo: string; kicker?: string};
};

const TOP_ESCENARIO = 250;

const Cabecera: React.FC<{p: NoticiaProps}> = ({p}) => {
  const frame = useCurrentFrame();
  const pl = PLANTILLAS[p.plantilla] || PLANTILLAS.general;
  const parpadeo = pl.urgente ? 0.55 + 0.45 * Math.abs(Math.sin(frame / 9)) : 1;
  return (
    <>
      <div style={{position: 'absolute', left: 50, right: 50, top: 70, display: 'flex', alignItems: 'center', justifyContent: 'space-between'}}>
        <div style={{display: 'flex', alignItems: 'center', gap: 14}}>
          <div style={{width: 26, height: 26, borderRadius: 13, background: C.naranja}} />
          <div style={{fontFamily: F.titulo, fontSize: 38, color: C.blanco, letterSpacing: 1}}>IMPULSO FRONTERIZO</div>
        </div>
        <div style={{fontFamily: F.semi, fontSize: 30, color: C.gris}}>{p.fecha}</div>
      </div>
      <div style={{position: 'absolute', left: 50, right: 50, top: 150, display: 'flex', alignItems: 'center', gap: 16}}>
        <div style={{background: pl.acento, color: pl.acento === C.amarillo ? C.marino : C.blanco, fontFamily: F.titulo, fontSize: 28, letterSpacing: 2,
          padding: '8px 18px', borderRadius: 6, opacity: parpadeo, display: 'flex', alignItems: 'center', gap: 10}}>
          {pl.urgente && <span style={{width: 16, height: 16, borderRadius: 8, background: C.blanco, display: 'inline-block'}} />}
          {pl.etiqueta}
        </div>
        <div style={{fontFamily: F.semi, fontSize: 28, color: C.blanco, letterSpacing: 1}}>📍 {p.lugar}</div>
      </div>
    </>
  );
};

const Barrido: React.FC<{acento: string}> = ({acento}) => {
  const f = useCurrentFrame();
  const x = interpolate(f, [0, 14], [-1300, 1300], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  if (f > 14) return null;
  return (
    <div style={{position: 'absolute', top: 0, left: 0, width: 1080, height: ALTO_ESCENARIO, overflow: 'hidden', pointerEvents: 'none'}}>
      <div style={{position: 'absolute', top: -200, left: x, width: 260, height: ALTO_ESCENARIO + 400, background: acento, transform: 'skewX(-18deg)', opacity: 0.95}} />
      <div style={{position: 'absolute', top: -200, left: x - 120, width: 60, height: ALTO_ESCENARIO + 400, background: C.blanco, transform: 'skewX(-18deg)', opacity: 0.8}} />
    </div>
  );
};

const Subtitulos: React.FC<{bloques: Bloque[]; acento: string}> = ({bloques, acento}) => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const b = bloques.find((x) => t >= x.ini && t < x.fin + 0.15);
  if (!b) return null;
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top: 1175, height: 170, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{background: 'rgba(10,26,51,0.88)', borderRadius: 14, padding: '14px 26px', textAlign: 'center', lineHeight: 1.18}}>
        {b.w.map((w, i) => {
          const activa = t >= w.ini && t < w.fin + 0.05;
          return (
            <span key={i} style={{fontFamily: F.titulo, fontSize: 60, marginRight: 14, display: 'inline-block',
              color: activa ? C.marino : C.blanco, background: activa ? C.blanco : 'transparent', borderRadius: 8, padding: '0 8px'}}>{w.t}</span>
          );
        })}
      </div>
    </div>
  );
};

const Banda: React.FC<{p: NoticiaProps; desde: number}> = ({p, desde}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const pl = PLANTILLAS[p.plantilla] || PLANTILLAS.general;
  if (!p.banda) return null;
  const x = interpolate(frame, [desde * fps, desde * fps + 12], [-1100, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: 0, top: 1365, width: 1080, transform: `translateX(${x}px)`}}>
      <div style={{display: 'flex', marginLeft: 40}}>
        <div style={{background: pl.acento, color: pl.acento === C.amarillo ? C.marino : C.blanco, fontFamily: F.titulo, fontSize: 26, letterSpacing: 2, padding: '8px 18px'}}>
          {(p.seccion || pl.etiqueta).toUpperCase()}
        </div>
      </div>
      <div style={{background: C.blanco, marginLeft: 40, marginRight: 40, padding: '16px 24px', borderLeft: `14px solid ${pl.acento}`}}>
        <div style={{fontFamily: F.titulo, fontSize: 40, color: C.marino, lineHeight: 1.12}}>{p.banda.titulo}</div>
      </div>
      {p.banda.fuente && (
        <div style={{background: C.marino2, marginLeft: 40, marginRight: 40, padding: '8px 24px', fontFamily: F.texto, fontSize: 24, color: C.gris}}>
          {p.banda.fuente}
        </div>
      )}
    </div>
  );
};

const Cintillo: React.FC<{p: NoticiaProps}> = ({p}) => {
  const frame = useCurrentFrame();
  const pl = PLANTILLAS[p.plantilla] || PLANTILLAS.general;
  const items = p.ticker || [];
  if (!items.length) return null;
  const texto = items.join('     ●     ') + '     ●     ';
  const anchoAprox = texto.length * 17;
  const x = -((frame * 5) % anchoAprox);
  return (
    <div style={{position: 'absolute', left: 0, top: 1580, width: 1080, height: 64, background: C.marino2, borderTop: `3px solid ${pl.acento}`, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 220, top: 0, height: 64, display: 'flex', alignItems: 'center', whiteSpace: 'nowrap', transform: `translateX(${x}px)`}}>
        <span style={{fontFamily: F.semi, fontSize: 28, color: C.blanco}}>{texto}{texto}</span>
      </div>
      <div style={{position: 'absolute', left: 0, top: 0, width: 220, height: 64, background: pl.urgente ? C.rojo : C.blanco, display: 'flex', alignItems: 'center', justifyContent: 'center',
        fontFamily: F.titulo, fontSize: 26, color: pl.urgente ? C.blanco : C.marino, letterSpacing: 2}}>FRONTERA</div>
    </div>
  );
};

export const Noticia: React.FC<NoticiaProps> = (p) => {
  const {fps, durationInFrames} = useVideoConfig();
  const frame = useCurrentFrame();
  const pl = PLANTILLAS[p.plantilla] || PLANTILLAS.general;
  const esc = p.escenas;
  const cierreIdx = esc.findIndex((e) => e.tipo === 'cierre');
  const iniCierre = cierreIdx >= 0 ? esc[cierreIdx]._ini : p.duracion;
  const finTitular = esc[1]?._ini ?? 3;
  const enCierre = frame / fps >= iniCierre;

  return (
    <AbsoluteFill style={{background: C.marino}}>
      {p.audio && <Audio src={staticFile(p.audio)} />}
      {!enCierre && (
        <>
          <Cabecera p={p} />
          <div style={{position: 'absolute', left: 0, top: TOP_ESCENARIO, width: 1080, height: ALTO_ESCENARIO, overflow: 'hidden'}}>
            {esc.map((e, i) => {
              if (e.tipo === 'cierre') return null;
              const desde = Math.round(e._ini * fps);
              const hasta = i + 1 < esc.length ? Math.round(esc[i + 1]._ini * fps) : durationInFrames;
              const Comp = ESCENAS[e.tipo] || ESCENAS.puntos;
              return (
                <Sequence key={i} from={desde} durationInFrames={Math.max(1, hasta - desde)} layout="none">
                  <EscenaViva e={e} Comp={Comp} acento={pl.acento} urgente={pl.urgente} primera={i === 0} />
                </Sequence>
              );
            })}
          </div>
          {/* barra de avance */}
          <div style={{position: 'absolute', left: 0, top: TOP_ESCENARIO - 8, height: 8, width: `${(frame / durationInFrames) * 100}%`, background: pl.acento}} />
          <Subtitulos bloques={p.subtitulos || []} acento={pl.acento} />
          <Banda p={p} desde={finTitular} />
          <Cintillo p={p} />
        </>
      )}
      {cierreIdx >= 0 && (
        <Sequence from={Math.round(iniCierre * fps)} layout="none">
          <EscenaViva e={esc[cierreIdx]} Comp={ESCENAS.cierre} acento={pl.acento} primera={false} completa />
        </Sequence>
      )}
    </AbsoluteFill>
  );
};

const EscenaViva: React.FC<{e: Escena; Comp: React.FC<any>; acento: string; urgente?: boolean; primera: boolean; completa?: boolean}> = ({e, Comp, acento, urgente, primera, completa}) => {
  const f = useCurrentFrame();
  const t = Math.min(1.2, f / FPS / Math.max(0.5, e._dur));
  const entrada = primera ? 1 : interpolate(f, [4, 10], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={completa ? {} : {width: 1080, height: ALTO_ESCENARIO}}>
      <AbsoluteFill style={{opacity: entrada}}>
        <Comp e={e} t={t} acento={acento} urgente={urgente} />
      </AbsoluteFill>
      {!primera && !completa && <Barrido acento={acento} />}
    </AbsoluteFill>
  );
};

// Portada (imagen fija para la miniatura del reel)
export const Portada: React.FC<NoticiaProps> = (p) => {
  const pl = PLANTILLAS[p.plantilla] || PLANTILLAS.general;
  const e0 = {...p.escenas[0], _dur: 1};
  const Comp = ESCENAS[e0.tipo] || ESCENAS.titular;
  return (
    <AbsoluteFill style={{background: C.marino}}>
      <Cabecera p={p} />
      <div style={{position: 'absolute', left: 0, top: TOP_ESCENARIO, width: 1080, height: ALTO_ESCENARIO, overflow: 'hidden'}}>
        <Comp e={{...e0, titulo: '', kicker: ''}} t={1} acento={pl.acento} urgente={pl.urgente} />
      </div>
      <div style={{position: 'absolute', left: 0, top: 1000, width: 1080, height: 400, background: `linear-gradient(180deg, rgba(10,26,51,0) 0%, ${C.marino} 60%)`}} />
      <div style={{position: 'absolute', left: 60, right: 60, top: 1090}}>
        {p.portada?.kicker && (
          <div style={{display: 'inline-block', background: pl.acento, color: C.blanco, fontFamily: F.titulo, fontSize: 34, letterSpacing: 3, padding: '10px 22px', borderRadius: 8, marginBottom: 24}}>
            {p.portada.kicker}
          </div>
        )}
        <div style={{fontFamily: F.titulo, fontSize: 110, lineHeight: 1.04, color: C.blanco, textTransform: 'uppercase'}}
          dangerouslySetInnerHTML={{__html: (p.portada?.titulo || '').replace(/<em>/g, `<span style="color:${pl.urgente ? '#FF8A8A' : C.celeste}">`).replace(/<\/em>/g, '</span>')}} />
        <div style={{marginTop: 30, fontFamily: F.semi, fontSize: 36, color: C.gris}}>{p.lugar} · {p.fecha}</div>
      </div>
      <div style={{position: 'absolute', left: 60, right: 60, top: 1640, height: 8, background: `linear-gradient(90deg, ${C.azul}, ${C.blanco}, ${C.rojo})`}} />
      <div style={{position: 'absolute', left: 60, right: 60, top: 1670, fontFamily: F.semi, fontSize: 32, color: C.gris}}>Dos países. Una frontera. Toda la información.</div>
    </AbsoluteFill>
  );
};
