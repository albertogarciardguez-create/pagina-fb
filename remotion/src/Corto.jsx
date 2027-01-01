// Corto live-action con clips de IA: montaje, narración, subtítulos palabra por palabra, título, aviso de IA y cierre.
import React, { useState, useEffect } from 'react';
import { AbsoluteFill, Audio, OffthreadVideo, Sequence, Freeze, staticFile, useCurrentFrame, useVideoConfig, interpolate, delayRender, continueRender } from 'remotion';

const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const back = (p) => { const c = 1.9; return 1 + (c + 1) * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2); };
const AC = '#FF6A3D';

const useFuentes = () => {
  const [h] = useState(() => delayRender('fuentes'));
  useEffect(() => {
    const f = [['Bebas', 'BebasNeue-Regular.ttf', 400], ['Montserrat', 'Montserrat-ExtraBold.ttf', 800], ['Montserrat', 'Montserrat-SemiBold.ttf', 600]];
    Promise.all(f.map(([n, a, w]) => new FontFace(n, `url(${staticFile('fonts/' + a)})`, { weight: String(w) }).load().then((x) => document.fonts.add(x))))
      .then(() => continueRender(h)).catch(() => continueRender(h));
  }, [h]);
};

const trozos = (lineas) => {
  const out = [];
  lineas.forEach((s) => {
    let cur = [];
    s.words.forEach((w, i) => {
      cur.push(w);
      const len = cur.map((x) => x.w).join(' ').length;
      if (/[,.:;?!…]$/.test(w.w) || cur.length >= 3 || len > 15 || i === s.words.length - 1) { out.push({ w: cur, s: cur[0].s, e: cur[cur.length - 1].e }); cur = []; }
    });
  });
  out.sort((a, b) => a.s - b.s);
  out.forEach((c, i) => { c.hasta = i < out.length - 1 ? Math.min(out[i + 1].s, c.e + 0.5) : c.e + 0.6; });
  return out;
};

export const Corto = ({ corto, clips, voz, dialogo, total }) => {
  useFuentes();
  const frame = useCurrentFrame(); const { fps } = useVideoConfig(); const t = frame / fps;
  if (!corto) return null;
  let acc = 0; const inicios = clips.map((c) => { const a = acc; acc += c.dur; return a; });
  const finClips = acc; const X = 0.25; // fundido entre clips
  const chunks = trozos([...voz, ...dialogo]);
  const ch = chunks.find((x) => t >= x.s - 0.05 && t < x.hasta);
  const hablando = voz.some((v) => t >= v.en - 0.2 && t < v.en + v.dur + 0.2);
  const tit = corto.titulo; const tp = clamp(t / 0.5); const tf = clamp((2.6 - t) / 0.4);
  const cierre = corto.cierre || {}; const cp = clamp((t - finClips) / 0.6);
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      {clips.map((c, k) => {
        const a = Math.round(inicios[k] * fps); const d = Math.round((c.dur + (k < clips.length - 1 ? X : 0)) * fps);
        return (
          <Sequence key={k} from={a} durationInFrames={d}>
            <AbsoluteFill style={{ opacity: k ? interpolate(frame - a, [0, X * fps], [0, 1], { extrapolateRight: 'clamp' }) : 1,
              filter: `saturate(1.05) contrast(1.04)` }}>
              <OffthreadVideo src={staticFile(c.file)} volume={(f) => (hablando ? 0.32 : 0.85) * (c.vol ?? 1)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
            </AbsoluteFill>
          </Sequence>
        );
      })}
      {clips.length > 0 && t >= finClips - 0.05 && (
        <AbsoluteFill><Freeze frame={Math.max(0, Math.round(clips[clips.length - 1].dur * fps) - 3)}>
          <OffthreadVideo muted src={staticFile(clips[clips.length - 1].file)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
        </Freeze></AbsoluteFill>
      )}
      {voz.map((v, k) => <Sequence key={'v' + k} from={Math.round(v.en * fps)}><Audio src={staticFile(v.file)} volume={1} /></Sequence>)}
      {/* viñeta suave */}
      <AbsoluteFill style={{ background: 'radial-gradient(120% 90% at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,.45) 100%)' }} />
      {/* título */}
      {t < 3 && <div style={{ position: 'absolute', top: 250, left: 0, right: 0, textAlign: 'center', opacity: tf * tp, transform: `scale(${0.7 + 0.3 * back(tp)})` }}>
        <div style={{ fontFamily: 'Bebas', fontSize: 150, lineHeight: 0.9, color: '#fff', letterSpacing: 3, textShadow: '0 8px 24px rgba(0,0,0,.7)' }}>{tit[0]}<br /><span style={{ color: AC }}>{tit[1]}</span></div>
      </div>}
      {/* subtítulos */}
      {ch && (
        <div style={{ position: 'absolute', top: 1330, left: 40, right: 40, display: 'flex', justifyContent: 'center', flexWrap: 'wrap', gap: '6px 20px', transform: `scale(${0.85 + 0.15 * back(clamp((t - ch.s + 0.05) / 0.16))})` }}>
          {ch.w.map((w, i) => { const on = t >= w.s && t < w.e + 0.05; return (
            <span key={i} style={{ fontFamily: 'Montserrat', fontWeight: 800, fontSize: 80, textTransform: 'uppercase', lineHeight: 1.12, padding: '2px 14px', borderRadius: 16, color: '#fff',
              background: on ? AC : 'transparent', textShadow: on ? 'none' : '0 5px 0 rgba(0,0,0,.6), 0 0 22px rgba(0,0,0,.7)' }}>{w.w}</span>); })}
        </div>
      )}
      {/* aviso de IA */}
      <div style={{ position: 'absolute', top: 120, right: 40, fontFamily: 'Montserrat', fontWeight: 600, fontSize: 28, color: '#fff', background: 'rgba(0,0,0,.45)', borderRadius: 30, padding: '8px 20px', opacity: t < finClips ? 0.85 : 0 }}>{corto.aviso}</div>
      {/* cierre */}
      {t >= finClips && (
        <AbsoluteFill style={{ background: `rgba(8,8,10,${0.72 * cp})`, alignItems: 'center', justifyContent: 'center', flexDirection: 'column', gap: 30 }}>
          <div style={{ fontFamily: 'Bebas', fontSize: 140, lineHeight: 0.92, color: '#fff', textAlign: 'center', opacity: cp, transform: `scale(${0.7 + 0.3 * back(cp)})` }}>{cierre.q[0]}<br /><span style={{ color: AC }}>{cierre.q[1]}</span></div>
          <div style={{ fontFamily: 'Montserrat', fontWeight: 600, fontSize: 40, color: '#ddd', opacity: clamp((t - finClips - 0.5) / 0.4) }}>Te leo en los comentarios</div>
          <div style={{ fontFamily: 'Bebas', fontSize: 64, letterSpacing: 10, color: AC, marginTop: 40, opacity: clamp((t - finClips - 0.8) / 0.4) }}>IMPULSO REAL</div>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};
