import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {C, F, LogoIR, Props, useFuentes} from './lib';
import {Busto} from './escenas/Retrato';

// Portada 1080x1920 (se exporta como JPG con render.mjs)
export const Portada: React.FC<Props> = ({ep}) => {
  useFuentes();
  const p = ep.portada ?? {};
  const num = String(ep.numero ?? 1).padStart(2, '0');
  return (
    <AbsoluteFill style={{background: C.negro, overflow: 'hidden'}}>
      <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse at 40% 34%, #4A331D 0%, #150F0A 50%, ${C.negro} 82%)`}} />
      <div style={{position: 'absolute', top: 160, left: -80, right: -80, textAlign: 'center', fontFamily: F.titulo, fontSize: 440, color: C.dorado, opacity: 0.07, lineHeight: 1}}>{ep.filosofo?.corto}</div>
      <div style={{position: 'absolute', top: 120, left: 20, right: 20, bottom: 520}}>
        <Busto r={ep.filosofo?.rasgos ?? {}} luz={0.42} id="por" />
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 1100, background: `linear-gradient(to bottom, transparent, ${C.negro}F0 45%, ${C.negro})`}} />
      <Img src={staticFile('comun/grano_0.png')} style={{position: 'absolute', inset: 0, width: 1080, height: 1920, opacity: 0.5, mixBlendMode: 'overlay'}} />
      <div style={{position: 'absolute', top: 90, left: 0, right: 0, textAlign: 'center', fontFamily: F.ui, fontWeight: 600, fontSize: 26, letterSpacing: 9, color: C.dorado}}>
        {ep.serie} <span style={{color: C.naranja}}>·</span> EP. {num}
      </div>
      <div style={{position: 'absolute', top: 1080, left: 50, right: 50, textAlign: 'center'}}>
        <div style={{fontFamily: F.ui, fontWeight: 800, fontSize: 64, letterSpacing: 14, color: C.crema}}>{ep.filosofo?.corto}</div>
        <div style={{width: 160, height: 3, background: C.oro, margin: '28px auto 30px'}} />
        <div style={{fontFamily: F.titulo, fontSize: 96, lineHeight: 1.02, color: C.crema}}>{p.linea1}</div>
        <div style={{fontFamily: F.titulo, fontSize: 118, lineHeight: 1.02, color: C.oro}}>{p.linea2}</div>
        <div style={{marginTop: 34, fontFamily: F.ui, fontWeight: 600, fontSize: 32, letterSpacing: 8, color: C.dorado}}>{p.sub}</div>
      </div>
      <div style={{position: 'absolute', bottom: 120, left: 0, right: 0, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 22}}>
        <LogoIR size={86} f={60} />
        <div style={{fontFamily: F.ui, fontWeight: 800, fontSize: 34, letterSpacing: 10, color: C.crema}}>IMPULSO REAL</div>
      </div>
      <div style={{position: 'absolute', bottom: 60, left: 0, right: 0, textAlign: 'center', fontFamily: F.ui, fontSize: 16, letterSpacing: 3, color: C.crema, opacity: 0.45}}>{ep.aviso}</div>
    </AbsoluteFill>
  );
};
