import React from 'react';
import {AbsoluteFill, Audio, Sequence, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import {BEBAS, C, Cierre, Grafico, Linea, MONT, Marca, Palabra, Subtitulos, amplitud, lineaEn} from './comun';
import {Presentador} from './Presentador';

// «El Debate de Señor Fútbol»: dos analistas ficticios en un estudio dibujado en código.
// Los props los arma engine/build_remotion.py a partir de episodios/<id>.json y remotion/elenco.json.
export type PropsDebate = {
	titulo: string; pregunta: string; chip: string; elenco: any; lineas: Linea[]; palabras: Palabra[]; duracion: number;
	musica?: string; cierre: {q: string[]; opts: string[]; de: number}; resalta?: string[]; aviso?: string;
};

const POS: Record<string, {x: number; y: number}> = {A: {x: 290, y: 895}, B: {x: 790, y: 895}};
const ESC = 0.78; // escala de los presentadores en el estudio

const Estudio: React.FC<{p: PropsDebate; f: number; reac: Record<string, number>; limpio?: boolean}> = ({p, f, reac, limpio}) => {
	const habla = (q: string) => amplitud(p.lineas, f, (l) => l.quien === q);
	const activo = (q: string) => p.lineas.some((l) => l.quien === q && f >= l.de && f < l.a);
	return (
		<div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920}}>
			{/* fondo del estudio */}
			<div style={{position: 'absolute', inset: 0, background: 'radial-gradient(120% 70% at 50% 35%, #1A2540 0%, #0D1220 45%, #07090E 100%)'}} />
			{[120, 300, 780, 960].map((x, i) => (
				<div key={i} style={{position: 'absolute', left: x - 14, top: 0, width: 28, height: 1250,
					background: `linear-gradient(180deg, rgba(196,245,43,${0.0}) 0%, rgba(${i % 2 ? '127,211,255' : '196,245,43'},${0.16 + 0.05 * Math.sin(f / 20 + i)}) 50%, rgba(0,0,0,0) 100%)`, filter: 'blur(6px)'}} />
			))}
			{/* pantalla LED */}
			<div style={{position: 'absolute', left: 80, top: 300, width: 920, height: 560, borderRadius: 26, overflow: 'hidden', border: '6px solid #1E2634',
				boxShadow: '0 0 90px rgba(127,211,255,.18)', background: 'linear-gradient(135deg, #0F1B33 0%, #142848 55%, #0B1426 100%)'}}>
				<svg width={920} height={560} style={{position: 'absolute', inset: 0, opacity: 0.35}}>
					{Array.from({length: 24}).map((_, i) => (
						<line key={i} x1={((i * 60 + f * 1.6) % 1440) - 260} y1={0} x2={((i * 60 + f * 1.6) % 1440) - 520} y2={560} stroke={i % 5 ? '#2C5A8A' : C.lima} strokeWidth={i % 5 ? 2 : 3} />
					))}
				</svg>
				<div style={{position: 'absolute', left: 0, right: 0, top: 150, opacity: limpio ? 0 : 1, textAlign: 'center', fontFamily: BEBAS, fontSize: 150, color: C.blanco, letterSpacing: 4,
					textShadow: '0 0 40px rgba(196,245,43,.35)'}}>EL DEBATE</div>
				<div style={{position: 'absolute', left: 0, right: 0, top: 312, opacity: limpio ? 0 : 1, textAlign: 'center', fontFamily: MONT, fontWeight: 800, fontSize: 30, color: C.lima, letterSpacing: 6}}>DE SEÑOR FÚTBOL</div>
				<div style={{position: 'absolute', inset: 0, background: 'repeating-linear-gradient(0deg, rgba(0,0,0,.18) 0 2px, transparent 2px 5px)'}} />
			</div>
			{/* cubierta del escritorio */}
			<div style={{position: 'absolute', left: -40, top: 1215, width: 1160, height: 150, borderRadius: '50% 50% 0 0 / 60% 60% 0 0', background: 'linear-gradient(180deg, #2A3242 0%, #161B25 100%)'}} />
			{(['A', 'B'] as const).map((q) => (
				<div key={q} style={{position: 'absolute', left: POS[q].x - 300 * ESC, top: POS[q].y - 250 * ESC, transform: `scale(${ESC})`, transformOrigin: '0 0'}}>
					<Presentador cfg={p.elenco[q]} id={q} f={f} a={habla(q)} hablando={activo(q)} reaccion={reac[q] || 0} />
				</div>
			))}
			{/* micrófonos */}
			{[{x: 420, q: 'A'}, {x: 660, q: 'B'}].map((m, i) => (
				<div key={i} style={{position: 'absolute', left: m.x - 22, top: 1130}}>
					<div style={{width: 44, height: 78, borderRadius: 22, background: 'radial-gradient(circle at 35% 30%, #4A4F58, #15171B)', border: '2px solid #2B2F36'}} />
					<div style={{width: 10, height: 120, background: '#1C1F24', marginLeft: 17}} />
					<div style={{width: 60, height: 14, background: p.elenco[m.q].acento, marginLeft: -8, borderRadius: 4, opacity: 0.9}} />
				</div>
			))}
			{/* frente del escritorio */}
			<div style={{position: 'absolute', left: -20, top: 1320, width: 1120, height: 600, background: 'linear-gradient(180deg, #121722 0%, #07090D 100%)', borderTop: `6px solid ${C.lima}`}}>
				{limpio ? null : <div style={{position: 'absolute', left: 0, right: 0, top: 380, textAlign: 'center', fontFamily: BEBAS, fontSize: 64, color: 'rgba(242,241,235,.18)', letterSpacing: 18}}>SEÑOR FÚTBOL</div>}
			</div>
		</div>
	);
};

const camara = (plano: string, quien: string, f: number): React.CSSProperties => {
	const d = Math.sin(f / 50) * 6;
	if (plano === 'cerca' || plano === 'reaccion') {
		const P = POS[quien] || POS.A; const S = 2.05;
		return {transform: `translate(${540 - P.x * S + d}px, ${1560 - 1320 * S}px) scale(${S})`, transformOrigin: '0 0'};
	}
	if (plano === 'medio') {
		const P = POS[quien] || POS.A; const S = 1.42;
		return {transform: `translate(${540 - P.x * S + d}px, ${880 - P.y * S}px) scale(${S})`, transformOrigin: '0 0'};
	}
	if (plano === 'graf' || plano === 'pregunta') {
		const S = 0.66;
		return {transform: `translate(${540 - 540 * S}px, ${1480 - 1320 * S}px) scale(${S})`, transformOrigin: '0 0'};
	}
	const S = 1.02 + Math.sin(f / 80) * 0.01;
	return {transform: `translate(${540 - 540 * S + d}px, ${40 - 0 * S}px) scale(${S})`, transformOrigin: '0 0'};
};

export const Debate: React.FC<PropsDebate> = (p) => {
	const f = useCurrentFrame();
	const i = lineaEn(p.lineas, f);
	const l = i >= 0 ? p.lineas[i] : p.lineas[0];
	let plano = 'general', quien = 'A';
	for (const s of l.planos || []) if (f >= s.de) {
		plano = s.plano; quien = s.quien;
	}
	const reac: Record<string, number> = {};
	if (plano === 'reaccion') reac[quien] = 1;
	if (f >= p.cierre.de) plano = 'general';
	const dividida = plano === 'dividida';
	const escena = (pl: string, q: string) => (
		<div style={{position: 'absolute', inset: 0, ...camara(pl, q, f)}}>
			<Estudio p={p} f={f} reac={reac} limpio={pl === 'cerca' || pl === 'reaccion' || pl === 'medio' || pl === 'dividida'} />
		</div>
	);
	const enGraf = l.graf && (plano === 'graf') ? f - l.de : -1;
	// cintillo con el nombre la primera vez que habla cada uno
	const cint = p.lineas.find((x) => x.cintillo && f >= x.de && f < x.de + 95);
	return (
		<AbsoluteFill style={{background: C.negro, overflow: 'hidden'}}>
			{dividida ? (
				<>
					<div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 960, overflow: 'hidden'}}>
						<div style={{position: 'absolute', inset: 0, transform: 'translateY(-300px)'}}>{escena('cerca', 'A')}</div>
					</div>
					<div style={{position: 'absolute', left: 0, top: 960, width: 1080, height: 960, overflow: 'hidden'}}>
						<div style={{position: 'absolute', inset: 0, transform: 'translateY(-330px)'}}>{escena('cerca', 'B')}</div>
					</div>
					<div style={{position: 'absolute', left: 0, top: 952, width: 1080, height: 16, background: C.lima}} />
					{(['A', 'B'] as const).map((q, k) => (
						<div key={q} style={{position: 'absolute', left: 40, top: k ? 1000 : 250, background: 'rgba(11,13,16,.8)', padding: '8px 18px', borderRadius: 10,
							borderLeft: `8px solid ${p.elenco[q].acento}`, fontFamily: BEBAS, fontSize: 44, color: C.blanco}}>{p.elenco[q].nombre}</div>
					))}
				</>
			) : (
				escena(plano, quien)
			)}
			{/* viñeta y luz de estudio */}
			<AbsoluteFill style={{background: 'radial-gradient(90% 70% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%)', pointerEvents: 'none'}} />
			{plano === 'pregunta' && f < p.cierre.de ? (
				<div style={{position: 'absolute', left: 70, right: 70, top: 300}}>
					<div style={{display: 'inline-block', background: C.rojo, color: C.blanco, fontFamily: MONT, fontWeight: 800, fontSize: 30, padding: '10px 20px', borderRadius: 10, letterSpacing: 3,
						transform: `scale(${spring({frame: f, fps: 30, config: {damping: 12}})})`}}>LA PREGUNTA DE HOY</div>
					<div style={{fontFamily: BEBAS, fontSize: 132, color: C.blanco, lineHeight: 0.98, marginTop: 24, textShadow: '0 8px 0 rgba(0,0,0,.5)',
						opacity: spring({frame: f - 4, fps: 30}), transform: `translateY(${(1 - spring({frame: f - 4, fps: 30})) * 40}px)`}}
						dangerouslySetInnerHTML={{__html: p.pregunta.replace(/\n/g, '<br/>').replace(/<em>/g, `<span style="color:${C.lima}">`).replace(/<\/em>/g, '</span>')}} />
				</div>
			) : null}
			{enGraf >= 0 && f < p.cierre.de ? (
				<div style={{position: 'absolute', left: 70, right: 70, top: 300}}>
					<Grafico g={l.graf} f={enGraf} dur={l.a - l.de} acento={(p.elenco[l.quien] || {}).acento || C.lima} />
				</div>
			) : null}
			{cint && !dividida && f < p.cierre.de ? (() => {
				const e = p.elenco[cint.quien]; const s = spring({frame: f - cint.de, fps: 30, config: {damping: 15}});
				const sal = interpolate(f, [cint.de + 80, cint.de + 95], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
				return (
					<div style={{position: 'absolute', left: 50, top: 1440, transform: `translateX(${(-1 + s - sal) * 700}px)`, display: 'flex', alignItems: 'stretch'}}>
						<div style={{width: 14, background: e.acento}} />
						<div style={{background: 'rgba(11,13,16,.92)', padding: '14px 26px 14px 22px'}}>
							<div style={{fontFamily: BEBAS, fontSize: 64, color: C.blanco, lineHeight: 1}}>{e.nombre}</div>
							<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 24, color: e.acento, letterSpacing: 3}}>{e.rol} · ANALISTA FICTICIO</div>
						</div>
					</div>
				);
			})() : null}
			<Marca serie="EL DEBATE" chip={p.chip} ia={p.aviso || 'Analistas ficticios · Video hecho con IA'} />
			{f < p.cierre.de ? <Subtitulos palabras={p.palabras} y={dividida ? 1700 : 1620} resalta={p.resalta} /> : null}
			<Cierre q={p.cierre.q} opts={p.cierre.opts} desde={p.cierre.de} />
			{p.lineas.map((x, k) => (
				<Sequence key={k} from={x.de} durationInFrames={x.a - x.de + 2}>
					<Audio src={staticFile(x.src)} />
				</Sequence>
			))}
			{p.musica ? <Audio src={staticFile(p.musica)} volume={0.9} /> : null}
		</AbsoluteFill>
	);
};

export const PortadaDebate: React.FC<PropsDebate & {portada?: any}> = (p) => {
	const po = p.portada || {};
	return (
		<AbsoluteFill style={{background: C.negro, overflow: 'hidden'}}>
			<div style={{position: 'absolute', inset: 0, transform: 'translate(0px, 330px) scale(1.0)'}}><Estudio p={p} f={40} reac={{A: 0, B: 1}} limpio /></div>
			<AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(7,9,14,.96) 0%, rgba(7,9,14,.75) 38%, rgba(7,9,14,0) 60%)'}} />
			<div style={{position: 'absolute', left: 60, right: 60, top: 250}}>
				<div style={{display: 'inline-block', background: C.rojo, color: C.blanco, fontFamily: MONT, fontWeight: 800, fontSize: 34, padding: '10px 22px', borderRadius: 10, letterSpacing: 3}}>{po.etiqueta || 'EL DEBATE'}</div>
				<div style={{fontFamily: BEBAS, fontSize: 170, color: C.blanco, lineHeight: 0.93, marginTop: 24, textShadow: '0 10px 0 rgba(0,0,0,.6)'}}
					dangerouslySetInnerHTML={{__html: (po.titulo || p.titulo).replace(/\n/g, '<br/>').replace(/<em>/g, `<span style="color:${C.lima}">`).replace(/<\/em>/g, '</span>')}} />
				{po.sub ? <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 40, color: C.blanco, marginTop: 20, opacity: 0.9}}>{po.sub}</div> : null}
			</div>
			<Marca serie="EL DEBATE" chip={p.chip} ia="Analistas ficticios · Video hecho con IA" />
		</AbsoluteFill>
	);
};
