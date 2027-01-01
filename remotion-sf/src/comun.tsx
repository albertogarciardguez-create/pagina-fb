import React from 'react';
import {interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

export const C = {negro: '#0B0D10', lima: '#C4F52B', blanco: '#F2F1EB', rojo: '#FF3B30', gris: '#8A8F98', panel: '#151920'};
export const BEBAS = "'Bebas Neue', sans-serif";
export const MONT = "'Montserrat', sans-serif";

// Fuentes: engine/build_remotion.py las instala en el sistema (~/.local/share/fonts) antes del render, así Chromium
// las usa como fuentes locales sin descargas ni delayRender (con 2+ pestañas la carga por URL se quedaba colgada).

export type Palabra = {t: string; de: number; a: number; g: number};
export type Linea = {de: number; a: number; src: string; env: number[]; [k: string]: any};

// amplitud de la voz (0–1) en el cuadro f, a partir de la envolvente calculada en Python
export const amplitud = (lineas: Linea[], f: number, filtro?: (l: Linea) => boolean) => {
	for (const l of lineas) {
		if (filtro && !filtro(l)) continue;
		if (f >= l.de && f < l.a) {
			const i = f - l.de;
			return l.env[i] ?? 0;
		}
	}
	return 0;
};

export const lineaEn = (lineas: Linea[], f: number) => {
	let cur = -1;
	for (let i = 0; i < lineas.length; i++) if (f >= lineas[i].de) cur = i;
	return cur;
};

// resalta: palabras que van en lima además de la actual
export const Subtitulos: React.FC<{palabras: Palabra[]; y: number; resalta?: string[]; tam?: number}> = ({palabras, y, resalta = [], tam = 88}) => {
	const f = useCurrentFrame();
	let actual = -1;
	for (let i = 0; i < palabras.length; i++) if (f >= palabras[i].de - 1) actual = i;
	if (actual < 0) return null;
	const w = palabras[actual];
	if (f > w.a + 18) return null;
	const grupo = palabras.filter((p) => p.g === w.g);
	const inicio = grupo[0].de;
	const s = spring({frame: f - inicio, fps: 30, config: {damping: 14, stiffness: 200}});
	const rs = resalta.map((x) => x.toLowerCase());
	return (
		<div style={{position: 'absolute', left: 60, right: 60, top: y, display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: '0 22px',
			transform: `scale(${0.85 + 0.15 * s})`, opacity: Math.min(1, s * 1.5)}}>
			{grupo.map((p, i) => {
				const on = palabras.indexOf(p) === actual;
				const hl = on || rs.some((r) => p.t.toLowerCase().replace(/[^\p{L}\p{N}]/gu, '').includes(r.replace(/[^\p{L}\p{N}]/gu, '')) && r.length > 1);
				return (
					<span key={i} style={{fontFamily: BEBAS, fontSize: tam, lineHeight: 1.05, color: hl ? C.lima : C.blanco, letterSpacing: 1,
						textShadow: '0 6px 0 rgba(0,0,0,.55), 0 0 24px rgba(0,0,0,.8)', transform: on ? 'scale(1.08)' : 'none', display: 'inline-block'}}>
						{p.t.toUpperCase()}
					</span>
				);
			})}
		</div>
	);
};

export const Marca: React.FC<{serie: string; chip?: string; ia?: string}> = ({serie, chip, ia}) => (
	<>
		<div style={{position: 'absolute', left: 56, top: 70, display: 'flex', alignItems: 'center', gap: 16}}>
			<div style={{width: 10, height: 64, background: C.lima}} />
			<div>
				<div style={{fontFamily: BEBAS, fontSize: 58, color: C.blanco, lineHeight: 0.95}}>SEÑOR FÚTBOL</div>
				<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 22, color: C.lima, letterSpacing: 3}}>{serie}</div>
			</div>
		</div>
		{chip ? (
			<div style={{position: 'absolute', right: 56, top: 78, background: C.lima, color: C.negro, fontFamily: MONT, fontWeight: 800, fontSize: 24,
				padding: '10px 20px', borderRadius: 12}}>{chip}</div>
		) : null}
		{ia ? (
			<div style={{position: 'absolute', right: 56, top: chip ? 142 : 84, background: 'rgba(11,13,16,.72)', color: C.blanco, fontFamily: MONT, fontWeight: 600,
				fontSize: 19, padding: '7px 14px', borderRadius: 10, border: '1px solid rgba(242,241,235,.25)'}}>{ia}</div>
		) : null}
	</>
);

export const Cierre: React.FC<{q: string[]; opts: string[]; desde: number; pre?: string}> = ({q, opts, desde, pre = 'TE LEO EN LOS COMENTARIOS'}) => {
	const f = useCurrentFrame() - desde;
	if (f < 0) return null;
	const s = spring({frame: f, fps: 30, config: {damping: 16}});
	return (
		<div style={{position: 'absolute', left: 70, right: 70, top: 470, background: 'rgba(11,13,16,.98)', border: `4px solid ${C.lima}`, borderRadius: 34,
			padding: '54px 50px', transform: `translateY(${(1 - s) * 120}px)`, opacity: s, boxShadow: '0 40px 80px rgba(0,0,0,.6)'}}>
			<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 28, color: C.lima, letterSpacing: 4, marginBottom: 18}}>LA PREGUNTA</div>
			{q.map((l, i) => (
				<div key={i} style={{fontFamily: BEBAS, fontSize: 104, color: C.blanco, lineHeight: 0.98}}>{l}</div>
			))}
			<div style={{display: 'flex', flexDirection: 'column', gap: 22, marginTop: 40}}>
				{opts.map((o, i) => {
					const so = spring({frame: f - 10 - i * 6, fps: 30, config: {damping: 14}});
					return (
						<div key={i} style={{display: 'flex', alignItems: 'center', gap: 22, background: '#1B2029', borderRadius: 20, padding: '20px 26px',
							transform: `translateX(${(1 - so) * 80}px)`, opacity: so}}>
							<div style={{width: 64, height: 64, borderRadius: 32, background: i ? '#7FD3FF' : C.lima, color: C.negro, fontFamily: BEBAS, fontSize: 48,
								display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{'AB'[i]}</div>
							<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 38, color: C.blanco}}>{o}</div>
						</div>
					);
				})}
			</div>
			<div style={{fontFamily: MONT, fontWeight: 600, fontSize: 28, color: C.gris, marginTop: 34, textAlign: 'center'}}>💬 {pre}</div>
		</div>
	);
};

// tarjetas de datos (compartidas por las dos series)
export const Grafico: React.FC<{g: any; f: number; dur: number; acento?: string}> = ({g, f, dur, acento = C.lima}) => {
	const s = spring({frame: f, fps: 30, config: {damping: 15}});
	const base: React.CSSProperties = {background: 'rgba(14,17,22,.94)', border: '2px solid rgba(242,241,235,.14)', borderRadius: 30, padding: '40px 44px',
		boxShadow: '0 30px 70px rgba(0,0,0,.55)', transform: `scale(${0.9 + 0.1 * s}) translateY(${(1 - s) * 50}px)`, opacity: s};
	const tit = (t?: string) => (t ? <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 30, color: acento, letterSpacing: 3, marginBottom: 22}}>{t}</div> : null);
	const fuente = g.fuente ? <div style={{fontFamily: MONT, fontSize: 21, color: C.gris, marginTop: 22}}>{g.fuente}</div> : null;
	if (g.k === 'dato') {
		const n = typeof g.n === 'number' ? Math.round(interpolate(f, [4, 30], [0, g.n], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})) : g.n;
		return (
			<div style={base}>
				{tit(g.titulo)}
				<div style={{fontFamily: BEBAS, fontSize: 230, color: acento, lineHeight: 0.9}}>{g.pre || ''}{n}{g.suf || ''}</div>
				<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 42, color: C.blanco, lineHeight: 1.15, marginTop: 10}}>{g.l}</div>
				{fuente}
			</div>
		);
	}
	if (g.k === 'versus') {
		return (
			<div style={base}>
				{tit(g.titulo)}
				<div style={{display: 'flex', justifyContent: 'space-between', fontFamily: BEBAS, fontSize: 56, color: C.blanco, marginBottom: 12}}>
					<span style={{color: g.cl || C.lima}}>{g.l}</span><span style={{color: g.cr || '#7FD3FF'}}>{g.r}</span>
				</div>
				{(g.filas || []).map((r: any, i: number) => {
					const so = spring({frame: f - 8 - i * 7, fps: 30, config: {damping: 14}});
					return (
						<div key={i} style={{display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '16px 0', borderTop: '1px solid rgba(242,241,235,.12)', opacity: so}}>
							<span style={{fontFamily: BEBAS, fontSize: 70, color: r.mejor === 'l' ? acento : C.blanco, width: 190}}>{r.l}</span>
							<span style={{fontFamily: MONT, fontWeight: 600, fontSize: 28, color: C.gris, textAlign: 'center', flex: 1}}>{r.label}</span>
							<span style={{fontFamily: BEBAS, fontSize: 70, color: r.mejor === 'r' ? acento : C.blanco, width: 190, textAlign: 'right'}}>{r.r}</span>
						</div>
					);
				})}
				{fuente}
			</div>
		);
	}
	if (g.k === 'lista') {
		const n = (g.items || []).length;
		return (
			<div style={base}>
				{tit(g.titulo)}
				{(g.items || []).map((it: any, i: number) => {
					const at = g.seguido ? 6 + i * 6 : Math.round((i / Math.max(1, n)) * dur * 0.7);
					const so = spring({frame: f - at, fps: 30, config: {damping: 14}});
					return (
						<div key={i} style={{display: 'flex', alignItems: 'baseline', gap: 22, padding: '12px 0', opacity: so, transform: `translateX(${(1 - so) * 60}px)`}}>
							<span style={{fontFamily: BEBAS, fontSize: 58, color: it.c || acento, minWidth: 150}}>{it.a}</span>
							<span style={{fontFamily: MONT, fontWeight: 800, fontSize: 36, color: C.blanco, lineHeight: 1.15}}>{it.t}</span>
						</div>
					);
				})}
				{fuente}
			</div>
		);
	}
	if (g.k === 'marcador') {
		return (
			<div style={{...base, textAlign: 'center'}}>
				{tit(g.titulo)}
				<div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 30}}>
					<div style={{flex: 1}}>
						<div style={{height: 12, background: g.cl || C.blanco, borderRadius: 6, marginBottom: 14}} />
						<div style={{fontFamily: BEBAS, fontSize: 60, color: C.blanco}}>{g.local}</div>
					</div>
					<div style={{fontFamily: BEBAS, fontSize: 190, color: C.blanco, lineHeight: 1}}>{g.gl}<span style={{color: C.gris}}>-</span>{g.gv}</div>
					<div style={{flex: 1}}>
						<div style={{height: 12, background: g.cv || C.blanco, borderRadius: 6, marginBottom: 14}} />
						<div style={{fontFamily: BEBAS, fontSize: 60, color: C.blanco}}>{g.visita}</div>
					</div>
				</div>
				{g.nota ? <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 34, color: acento, marginTop: 16}}>{g.nota}</div> : null}
				{fuente}
			</div>
		);
	}
	return null;
};
