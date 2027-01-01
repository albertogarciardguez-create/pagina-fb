import React from 'react';
import {geoConicConformal, geoGraticule10, geoPath} from 'd3-geo';
import {feature, mesh} from 'topojson-client';
import world from 'world-atlas/countries-50m.json';
import {staticFile, Img} from 'remotion';
import {C, Capa, EscenaProps, F, aparece, rango} from '../lib';

const topo: any = world;
const paises = feature(topo, topo.objects.countries) as any;
const fronteras = mesh(topo, topo.objects.countries, (a: any, b: any) => a !== b) as any;

const BOX = {x: 50, y: 360, w: 980, h: 960};

export const Mapa: React.FC<EscenaProps> = ({esc, f, dur, at}) => {
  const reg = esc.region ?? {lat: [35, 60], lon: [-10, 30]};
  const {proj, path} = React.useMemo(() => {
    const lon0 = (reg.lon[0] + reg.lon[1]) / 2;
    const p = geoConicConformal().parallels([reg.lat[0], reg.lat[1]]).rotate([-lon0, 0]);
    const marco = {type: 'MultiPoint', coordinates: [[reg.lon[0], reg.lat[0]], [reg.lon[1], reg.lat[0]], [reg.lon[1], reg.lat[1]], [reg.lon[0], reg.lat[1]], [lon0, reg.lat[0]], [lon0, reg.lat[1]]]} as any;
    p.fitExtent([[BOX.x, BOX.y], [BOX.x + BOX.w, BOX.y + BOX.h]], marco);
    return {proj: p, path: geoPath(p)};
  }, [reg.lat[0], reg.lat[1], reg.lon[0], reg.lon[1]]);

  const lugares: any[] = esc.lugares ?? [];
  const pts = lugares.map((l) => proj([l.lon, l.lat]) as [number, number]);
  const oMapa = aparece(f, 0, 22);

  return (
    <>
      <Capa p={0.15} f={f} dur={dur}>
        <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse at 50% 45%, #22180F, ${C.negro} 75%)`}} />
        <Img src={staticFile('comun/papel.jpg')} style={{position: 'absolute', inset: 0, width: '100%', height: '100%', opacity: 0.07, mixBlendMode: 'screen'}} />
      </Capa>
      <Capa p={0.45} f={f} dur={dur}>
        <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, opacity: oMapa}}>
          <defs>
            <clipPath id="mclip"><rect x={BOX.x - 40} y={BOX.y - 60} width={BOX.w + 80} height={BOX.h + 120} rx={8} /></clipPath>
            <radialGradient id="mfade" cx="50%" cy="50%" r="60%">
              <stop offset="55%" stopColor="#fff" />
              <stop offset="100%" stopColor="#000" />
            </radialGradient>
            <mask id="mmask"><rect width={1080} height={1920} fill="url(#mfade)" /></mask>
          </defs>
          <g clipPath="url(#mclip)" mask="url(#mmask)">
            <path d={path(geoGraticule10()) ?? ''} fill="none" stroke={C.dorado} strokeOpacity={0.12} strokeWidth={1} />
            <path d={path(paises) ?? ''} fill="#3A2A19" stroke={C.oro} strokeOpacity={0.55} strokeWidth={1.6} />
            <path d={path(fronteras) ?? ''} fill="none" stroke={C.dorado} strokeOpacity={0.35} strokeWidth={1.2} strokeDasharray="5 5" />
          </g>
          <rect x={BOX.x - 40} y={BOX.y - 60} width={BOX.w + 80} height={BOX.h + 120} fill="none" stroke={C.dorado} strokeOpacity={0.35} strokeWidth={1.5} />
          {/* rosa de los vientos */}
          <g transform={`translate(${BOX.x + BOX.w - 60}, ${BOX.y + 20}) rotate(${rango(f, 0, dur, -8, 8)})`} opacity={0.6}>
            <path d="M0 -42 L8 0 L0 42 L-8 0 Z" fill={C.dorado} />
            <path d="M-42 0 L0 -6 L42 0 L0 6 Z" fill={C.sepia} />
            <text y={-52} textAnchor="middle" fill={C.oro} fontFamily={F.ui} fontSize={20} fontWeight={700}>N</text>
          </g>
          {/* ruta */}
          {esc.ruta && pts.slice(1).map((p, i) => {
            const a = pts[i];
            const t0 = at(lugares[i].at) + 4;
            const t1 = at(lugares[i + 1].at);
            const k = rango(f, t0, t1);
            const mx = (a[0] + p[0]) / 2 + (p[1] - a[1]) * 0.18;
            const my = (a[1] + p[1]) / 2 - (p[0] - a[0]) * 0.18;
            const len = Math.hypot(p[0] - a[0], p[1] - a[1]) * 1.15;
            return (
              <path key={i} d={`M${a[0]} ${a[1]} Q${mx} ${my} ${p[0]} ${p[1]}`} fill="none" stroke={C.oro} strokeWidth={4}
                strokeDasharray={`${len}`} strokeDashoffset={len * (1 - k)} strokeLinecap="round" opacity={0.9} />
            );
          })}
          {/* lugares */}
          {lugares.map((l, i) => {
            const [x, y] = pts[i];
            const t = at(l.at);
            const o = aparece(f, t, 10);
            const pulso = ((f - t) % 40) / 40;
            const izq = x > 700;
            return (
              <g key={i} opacity={o}>
                {f > t && <circle cx={x} cy={y} r={14 + pulso * 46} fill="none" stroke={C.oro} strokeOpacity={(1 - pulso) * 0.8} strokeWidth={3} />}
                <circle cx={x} cy={y} r={11} fill={C.oro} stroke={C.negro} strokeWidth={3} />
                <text x={izq ? x - 26 : x + 26} y={y + 12} textAnchor={izq ? 'end' : 'start'} fill={C.crema} fontFamily={F.titulo} fontSize={46} style={{paintOrder: 'stroke'}} stroke={C.negro} strokeWidth={8}>
                  {l.n}
                </text>
                {l.sub && (
                  <text x={izq ? x - 26 : x + 26} y={y + 52} textAnchor={izq ? 'end' : 'start'} fill={C.oro} fontFamily={F.ui} fontWeight={600} fontSize={24} letterSpacing={5} style={{paintOrder: 'stroke'}} stroke={C.negro} strokeWidth={6}>
                    {l.sub}
                  </text>
                )}
              </g>
            );
          })}
        </svg>
      </Capa>
    </>
  );
};
