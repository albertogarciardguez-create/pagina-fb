import React from 'react';
import {Img, staticFile} from 'remotion';
import {C, EscenaProps, F, aparece, rango} from '../lib';

// Imagen propia (pintura, grabado o foto de dominio público que pongas en public/<id>/img/).
// JSON: {"tipo": "imagen", "img": "img/retrato.jpg", "credito": "Autor, año · Dominio público",
//        "desde": [x, y, zoom], "hasta": [x, y, zoom], "tono": "sepia"}
export const Imagen: React.FC<EscenaProps> = ({esc, ep, f, dur}) => {
  const a = esc.desde ?? [50, 45, 1.05];
  const b = esc.hasta ?? [50, 40, 1.18];
  const t = rango(f, 0, dur);
  const x = a[0] + (b[0] - a[0]) * t, y = a[1] + (b[1] - a[1]) * t, z = a[2] + (b[2] - a[2]) * t;
  const filtro = esc.tono === 'color' ? 'contrast(1.05)' : 'sepia(0.55) contrast(1.08) brightness(0.9)';
  return (
    <>
      <Img src={staticFile(`${ep.id}/${esc.img}`)} style={{position: 'absolute', inset: -60, width: 1200, height: 2040, objectFit: 'cover', filter: `blur(30px) ${filtro} brightness(0.5)`}} />
      <div style={{position: 'absolute', left: 60, right: 60, top: 330, height: 1000, overflow: 'hidden', boxShadow: '0 30px 80px #000', border: `2px solid ${C.dorado}66`}}>
        <Img src={staticFile(`${ep.id}/${esc.img}`)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', objectPosition: `${x}% ${y}%`, transform: `scale(${z})`, transformOrigin: `${x}% ${y}%`, filter: filtro}} />
      </div>
      {esc.credito && (
        <div style={{position: 'absolute', top: 1345, left: 60, right: 60, textAlign: 'right', fontFamily: F.ui, fontSize: 18, letterSpacing: 2, color: C.crema, opacity: 0.6 * aparece(f, 10)}}>{esc.credito}</div>
      )}
    </>
  );
};
