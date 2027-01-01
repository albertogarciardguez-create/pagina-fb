import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import {BEBAS, C, Cierre, Grafico, Linea, MONT, Marca, Palabra, Subtitulos, lineaEn} from './comun';

// «Leyendas de la Liga MX»: documental vertical sin personajes. Fondo de estadio de noche dibujado en código con
// parallax; fotos SOLO con licencia libre (jugador.foto = {src, credito, licencia}); sin foto, camiseta de la época.
export type PropsLeyenda = {
	jugador: {nombre: string; corto: string; apodo?: string; c1: string; c2: string; num?: string; foto?: {src: string; credito: string; licencia: string}};
	lineas: Linea[]; palabras: Palabra[]; duracion: number; musica?: string; cierre: {q: string[]; opts: string[]; de: number}; resalta?: string[]; chip?: string;
};

const rnd = (i: number) => {
	const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
	return x - Math.floor(x);
};

const Estadio: React.FC<{f: number; c1: string; px: number; py: number; zoom: number}> = ({f, c1, px, py, zoom}) => {
	const capa = (k: number, hijos: React.ReactNode) => (
		<div style={{position: 'absolute', inset: -200, transform: `translate(${px * k}px, ${py * k}px) scale(${1 + (zoom - 1) * k})`}}>{hijos}</div>
	);
	return (
		<AbsoluteFill style={{overflow: 'hidden', background: '#04060B'}}>
			{capa(0.2, <div style={{position: 'absolute', inset: 0, background: `radial-gradient(70% 45% at 50% 30%, #1B2B4A 0%, #0A1020 55%, #04060B 100%)`}} />)}
			{capa(0.35, (
				<svg width={1480} height={2320} style={{position: 'absolute', left: 0, top: 0}}>
					{Array.from({length: 60}).map((_, i) => <circle key={i} cx={rnd(i) * 1480} cy={rnd(i + 99) * 700} r={rnd(i + 7) * 2 + 0.5} fill="#fff" opacity={0.25 + 0.2 * Math.sin(f / 15 + i)} />)}
					{/* torres de luz */}
					{[220, 1260].map((x, i) => (
						<g key={i}>
							<rect x={x - 8} y={420} width={16} height={620} fill="#11151D" />
							<rect x={x - 90} y={360} width={180} height={70} rx={8} fill="#1C2230" />
							{Array.from({length: 8}).map((_, k) => <circle key={k} cx={x - 70 + (k % 4) * 46} cy={380 + Math.floor(k / 4) * 30} r={11} fill="#FFF8DD" />)}
							<circle cx={x} cy={395} r={190} fill="url(#halo)" />
							<polygon points={`${x - 80},430 ${x + 80},430 ${x + (i ? -420 : 420)},1500 ${x + (i ? -820 : 20)},1500`} fill="url(#cono)" opacity={0.5} />
						</g>
					))}
					<defs>
						<radialGradient id="halo"><stop offset="0%" stopColor="rgba(255,248,221,.55)" /><stop offset="100%" stopColor="rgba(255,248,221,0)" /></radialGradient>
						<linearGradient id="cono" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="rgba(255,248,221,.28)" /><stop offset="100%" stopColor="rgba(255,248,221,0)" /></linearGradient>
					</defs>
				</svg>
			))}
			{capa(0.6, (
				<svg width={1480} height={2320} style={{position: 'absolute', left: 0, top: 0}}>
					{/* gradas con público */}
					<path d="M-50 1020 L 1530 1020 L 1530 1480 L -50 1480 Z" fill="#0D1119" />
					{Array.from({length: 1100}).map((_, i) => {
						const fila = Math.floor(i / 110), col = i % 110;
						const x = col * 13.6 + (fila % 2) * 6 + rnd(i) * 4 - 40, y = 1040 + fila * 42 + rnd(i + 5) * 6;
						const flash = rnd(i + Math.floor(f / 6) * 7) > 0.995;
						const tono = rnd(i + 3) > 0.62 ? c1 : rnd(i + 4) > 0.5 ? '#E8E4DA' : '#2B3142';
						return <circle key={i} cx={x} cy={y - Math.abs(Math.sin(f / 5 + i)) * (rnd(i + 11) > 0.8 ? 4 : 0)} r={flash ? 7 : 5} fill={flash ? '#fff' : tono} opacity={flash ? 1 : 0.55} />;
					})}
					<rect x={-50} y={1470} width={1580} height={18} fill={c1} opacity={0.8} />
				</svg>
			))}
			{capa(1, (
				<svg width={1480} height={2320} style={{position: 'absolute', left: 0, top: 0}}>
					{/* cancha en perspectiva */}
					<path d="M-300 1490 L 1780 1490 L 2400 2320 L -920 2320 Z" fill="#0E3A1E" />
					{Array.from({length: 7}).map((_, i) => (
						<path key={i} d={`M${-300 + i * 297} 1490 L ${-300 + (i + 0.5) * 297} 1490 L ${-920 + (i + 0.5) * 474} 2320 L ${-920 + i * 474} 2320 Z`} fill="#124A26" opacity={0.7} />
					))}
					<ellipse cx={740} cy={1760} rx={420} ry={110} fill="none" stroke="rgba(255,255,255,.35)" strokeWidth={5} />
					<line x1={-300} y1={1760} x2={1780} y2={1760} stroke="rgba(255,255,255,.3)" strokeWidth={5} />
				</svg>
			))}
			{/* tono del club y viñeta */}
			<AbsoluteFill style={{background: `radial-gradient(80% 60% at 50% 60%, ${c1}22 0%, rgba(0,0,0,0) 60%)`, mixBlendMode: 'screen'}} />
			<AbsoluteFill style={{background: 'radial-gradient(90% 75% at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,.78) 100%)'}} />
			<AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 70%, rgba(0,0,0,.75) 100%)'}} />
		</AbsoluteFill>
	);
};

const Camiseta: React.FC<{c1: string; c2: string; nombre: string; num?: string; f: number}> = ({c1, c2, nombre, num, f}) => (
	<svg viewBox="0 0 600 640" width={560} height={600} style={{filter: 'drop-shadow(0 40px 50px rgba(0,0,0,.7))', transform: `rotate(${Math.sin(f / 40) * 2}deg)`}}>
		<defs>
			<linearGradient id="tela" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stopColor={c1} /><stop offset="100%" stopColor={c1} stopOpacity={0.78} /></linearGradient>
		</defs>
		<path d="M190 40 C 230 70, 370 70, 410 40 L 560 120 L 510 250 L 450 220 L 455 610 L 145 610 L 150 220 L 90 250 L 40 120 Z" fill="url(#tela)" stroke="rgba(0,0,0,.35)" strokeWidth={4} />
		<path d="M190 40 C 230 90, 370 90, 410 40" fill="none" stroke={c2} strokeWidth={14} />
		<path d="M40 120 L 90 250 M560 120 L 510 250" stroke={c2} strokeWidth={12} />
		<path d="M150 230 C 250 280, 350 280, 450 230" fill="none" stroke="rgba(255,255,255,.08)" strokeWidth={30} />
		<text x={300} y={225} textAnchor="middle" fontFamily="Bebas Neue" fontSize={nombre.length > 8 ? 74 : 92} fill={c2} letterSpacing={6}>{nombre}</text>
		{num ? <text x={300} y={470} textAnchor="middle" fontFamily="Bebas Neue" fontSize={230} fill={c2}>{num}</text> : null}
	</svg>
);

const Vis: React.FC<{v: any; f: number; dur: number; j: PropsLeyenda['jugador']}> = ({v, f, dur, j}) => {
	const s = spring({frame: f, fps: 30, config: {damping: 14}});
	const html = (t: string) => ({__html: (t || '').replace(/\n/g, '<br/>').replace(/<em>/g, `<span style="color:${C.lima}">`).replace(/<\/em>/g, '</span>')});
	if (v.k === 'gancho' || v.k === 'legado') {
		return (
			<div style={{position: 'absolute', left: 70, right: 70, top: v.k === 'gancho' ? 420 : 520, opacity: s, transform: `scale(${1.15 - 0.15 * s})`}}>
				{v.tag ? <div style={{display: 'inline-block', background: C.lima, color: C.negro, fontFamily: MONT, fontWeight: 800, fontSize: 30, padding: '8px 18px', borderRadius: 10, letterSpacing: 3, marginBottom: 24}}>{v.tag}</div> : null}
				<div style={{fontFamily: BEBAS, fontSize: v.tam || 150, color: C.blanco, lineHeight: 0.95, textShadow: '0 10px 30px rgba(0,0,0,.8)'}} dangerouslySetInnerHTML={html(v.t)} />
				{v.sub ? <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 40, color: C.blanco, opacity: 0.85, marginTop: 24, lineHeight: 1.2}}>{v.sub}</div> : null}
			</div>
		);
	}
	if (v.k === 'retrato') {
		const foto = j.foto;
		return (
			<div style={{position: 'absolute', left: 0, right: 0, top: 330, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: s}}>
				{foto ? (
					<div style={{width: 760, height: 860, overflow: 'hidden', borderRadius: 24, border: `6px solid ${C.blanco}`, boxShadow: '0 40px 80px rgba(0,0,0,.7)'}}>
						<Img src={staticFile(foto.src)} style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.05 + f / dur * 0.08})`, filter: 'contrast(1.05) saturate(.9)'}} />
					</div>
				) : (
					<div style={{transform: `translateY(${(1 - s) * 80}px) scale(${0.95 + 0.05 * s})`}}><Camiseta c1={j.c1} c2={j.c2} nombre={j.corto} num={j.num} f={f} /></div>
				)}
				<div style={{fontFamily: BEBAS, fontSize: 118, color: C.blanco, marginTop: 20, lineHeight: 0.95, textAlign: 'center', textShadow: '0 8px 24px rgba(0,0,0,.8)'}}>{v.t || j.nombre}</div>
				{v.sub || j.apodo ? <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 38, color: C.lima, letterSpacing: 4, marginTop: 6}}>{v.sub || j.apodo}</div> : null}
				{foto ? <div style={{fontFamily: MONT, fontSize: 20, color: C.gris, marginTop: 10}}>Foto: {foto.credito} · {foto.licencia}</div> : null}
			</div>
		);
	}
	if (v.k === 'ruta') {
		const p = interpolate(f, [8, Math.max(20, dur * 0.7)], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
		const A = {x: 300, y: 1130}, B = {x: 760, y: 560};
		const d = `M${A.x} ${A.y} Q 180 700 ${B.x} ${B.y}`;
		return (
			<div style={{position: 'absolute', inset: 0, opacity: s}}>
				<svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
					<path d={d} fill="none" stroke="rgba(242,241,235,.25)" strokeWidth={6} strokeDasharray="4 18" strokeLinecap="round" />
					<path d={d} fill="none" stroke={C.lima} strokeWidth={8} strokeLinecap="round" pathLength={1} strokeDasharray={`${p} 1`} />
					{[A, B].map((q, i) => <circle key={i} cx={q.x} cy={q.y} r={i ? 18 + 8 * p : 18} fill={i ? (p > 0.98 ? C.lima : 'rgba(196,245,43,.3)') : C.blanco} />)}
				</svg>
				<div style={{position: 'absolute', left: 70, top: 1170, fontFamily: BEBAS, fontSize: 84, color: C.blanco, lineHeight: 0.95}}>{v.de}<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 30, color: C.gris}}>{v.deSub}</div></div>
				<div style={{position: 'absolute', right: 70, top: 380, textAlign: 'right', fontFamily: BEBAS, fontSize: 84, color: p > 0.98 ? C.lima : C.blanco, lineHeight: 0.95, opacity: interpolate(p, [0.7, 1], [0, 1], {extrapolateLeft: 'clamp'})}}>
					{v.a}<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 30, color: C.gris}}>{v.aSub}</div></div>
			</div>
		);
	}
	if (v.k === 'linea') {
		const n = v.puntos.length;
		return (
			<div style={{position: 'absolute', left: 90, right: 70, top: 380}}>
				{v.titulo ? <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 30, color: C.lima, letterSpacing: 4, marginBottom: 20, opacity: s}}>{v.titulo}</div> : null}
				<div style={{position: 'absolute', left: 18, top: v.titulo ? 80 : 20, width: 6, height: interpolate(f, [0, dur * 0.8], [0, n * 150], {extrapolateRight: 'clamp'}), background: C.lima}} />
				{v.puntos.map((pt: any, i: number) => {
					const at = Math.round((i / n) * dur * 0.78);
					const so = spring({frame: f - at, fps: 30, config: {damping: 14}});
					return (
						<div key={i} style={{display: 'flex', alignItems: 'center', gap: 34, height: 150, opacity: so, transform: `translateX(${(1 - so) * 60}px)`}}>
							<div style={{width: 42, height: 42, borderRadius: 21, background: C.negro, border: `6px solid ${C.lima}`, flexShrink: 0}} />
							<div>
								<div style={{fontFamily: BEBAS, fontSize: 78, color: C.lima, lineHeight: 0.9}}>{pt.a}</div>
								<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 36, color: C.blanco, lineHeight: 1.15}}>{pt.t}</div>
							</div>
						</div>
					);
				})}
			</div>
		);
	}
	if (v.k === 'cifras') {
		const n = v.items.length;
		return (
			<div style={{position: 'absolute', left: 70, right: 70, top: 380, display: 'flex', flexDirection: 'column', gap: 34}}>
				{v.titulo ? <div style={{fontFamily: MONT, fontWeight: 800, fontSize: 30, color: C.lima, letterSpacing: 4, opacity: s}}>{v.titulo}</div> : null}
				{v.items.map((it: any, i: number) => {
					const at = Math.round((i / n) * dur * 0.7);
					const so = spring({frame: f - at, fps: 30, config: {damping: 15}});
					const val = typeof it.n === 'number' ? Math.round(interpolate(f - at, [0, 26], [0, it.n], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})) : it.n;
					return (
						<div key={i} style={{display: 'flex', alignItems: 'center', gap: 30, background: 'rgba(11,13,16,.78)', borderLeft: `10px solid ${i === 0 ? C.lima : j.c1}`, borderRadius: 18,
							padding: '18px 30px', opacity: so, transform: `translateY(${(1 - so) * 50}px)`}}>
							<div style={{fontFamily: BEBAS, fontSize: 170, color: i === 0 ? C.lima : C.blanco, lineHeight: 0.9, minWidth: 250}}>{val}{it.suf || ''}</div>
							<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 36, color: C.blanco, lineHeight: 1.18}}>{it.l}</div>
						</div>
					);
				})}
			</div>
		);
	}
	if (v.k === 'titulos') {
		const n = v.items.length;
		return (
			<div style={{position: 'absolute', left: 60, right: 60, top: 390}}>
				<div style={{fontFamily: MONT, fontWeight: 800, fontSize: 30, color: C.lima, letterSpacing: 4, marginBottom: 30, opacity: s}}>{v.titulo}</div>
				<div style={{display: 'flex', flexWrap: 'wrap', justifyContent: 'center', gap: 26}}>
					{v.items.map((it: any, i: number) => {
						const at = Math.round((i / n) * dur * 0.75);
						const so = spring({frame: f - at, fps: 30, config: {damping: 12}});
						return (
							<div key={i} style={{width: 440, background: 'rgba(11,13,16,.8)', borderRadius: 24, padding: '26px 20px', textAlign: 'center', opacity: so, transform: `scale(${0.6 + 0.4 * so})`,
								border: '2px solid rgba(242,241,235,.15)'}}>
								<svg viewBox="0 0 120 140" width={120} height={140}>
									<path d="M30 10 L 90 10 L 86 60 C 82 82, 38 82, 34 60 Z" fill="#E3C15B" />
									<path d="M30 18 C 8 18, 8 50, 34 56 M90 18 C 112 18, 112 50, 86 56" fill="none" stroke="#E3C15B" strokeWidth={7} />
									<rect x={52} y={80} width={16} height={26} fill="#C9A544" />
									<rect x={34} y={106} width={52} height={20} rx={4} fill="#A8872F" />
									<path d="M44 20 L 50 56" stroke="rgba(255,255,255,.5)" strokeWidth={5} />
								</svg>
								<div style={{fontFamily: BEBAS, fontSize: 62, color: C.blanco, lineHeight: 1}}>{it.a}</div>
								<div style={{fontFamily: MONT, fontWeight: 600, fontSize: 28, color: C.gris}}>{it.t}</div>
							</div>
						);
					})}
				</div>
			</div>
		);
	}
	if (v.k === 'marcador' || v.k === 'dato' || v.k === 'versus' || v.k === 'lista') {
		return <div style={{position: 'absolute', left: 70, right: 70, top: 420}}><Grafico g={v} f={f} dur={dur} /></div>;
	}
	return null;
};

export const Leyenda: React.FC<PropsLeyenda> = (p) => {
	const f = useCurrentFrame();
	const i = lineaEn(p.lineas, f);
	const l = i >= 0 ? p.lineas[i] : p.lineas[0];
	const fin = i >= 0 && i + 1 < p.lineas.length ? p.lineas[i + 1].de : p.duracion;
	const loc = f - l.de;
	const k = i % 4;
	const t = loc / Math.max(1, fin - l.de);
	const px = [-60, 60, 0, -30][k] * (t - 0.5) * 2, py = [0, -20, 40, 20][k] * t, zoom = 1.02 + 0.06 * t;
	const flash = interpolate(loc, [0, 7], [0.55, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
	return (
		<AbsoluteFill style={{background: C.negro, overflow: 'hidden'}}>
			<Estadio f={f} c1={p.jugador.c1} px={px} py={py} zoom={zoom} />
			{f < p.cierre.de && l.vis ? <Vis v={l.vis} f={loc} dur={fin - l.de} j={p.jugador} /> : null}
			<AbsoluteFill style={{background: '#fff', opacity: i > 0 ? flash : 0}} />
			<Marca serie="LEYENDAS DE LA LIGA MX" chip={p.chip} ia="Narración con voz de IA" />
			{f < p.cierre.de ? <Subtitulos palabras={p.palabras} y={1560} resalta={p.resalta} /> : null}
			<Cierre q={p.cierre.q} opts={p.cierre.opts} desde={p.cierre.de} />
			{p.lineas.map((x, n) => (
				<Sequence key={n} from={x.de} durationInFrames={x.a - x.de + 2}>
					<Audio src={staticFile(x.src)} />
				</Sequence>
			))}
			{p.musica ? <Audio src={staticFile(p.musica)} volume={0.9} /> : null}
		</AbsoluteFill>
	);
};

export const PortadaLeyenda: React.FC<PropsLeyenda & {portada?: any}> = (p) => {
	const po = p.portada || {};
	return (
		<AbsoluteFill style={{background: C.negro, overflow: 'hidden'}}>
			<Estadio f={20} c1={p.jugador.c1} px={0} py={0} zoom={1.05} />
			<div style={{position: 'absolute', left: 0, right: 0, top: 880, display: 'flex', justifyContent: 'center'}}>
				{p.jugador.foto ? null : <Camiseta c1={p.jugador.c1} c2={p.jugador.c2} nombre={p.jugador.corto} num={p.jugador.num} f={0} />}
			</div>
			<div style={{position: 'absolute', left: 60, right: 60, top: 270}}>
				<div style={{display: 'inline-block', background: C.lima, color: C.negro, fontFamily: MONT, fontWeight: 800, fontSize: 32, padding: '10px 22px', borderRadius: 10, letterSpacing: 3}}>{po.etiqueta || 'LEYENDAS DE LA LIGA MX'}</div>
				<div style={{fontFamily: BEBAS, fontSize: 160, color: C.blanco, lineHeight: 0.93, marginTop: 24, textShadow: '0 10px 0 rgba(0,0,0,.6)'}}
					dangerouslySetInnerHTML={{__html: (po.titulo || p.jugador.nombre).replace(/\n/g, '<br/>').replace(/<em>/g, `<span style="color:${C.lima}">`).replace(/<\/em>/g, '</span>')}} />
			</div>
			<Marca serie="LEYENDAS DE LA LIGA MX" />
		</AbsoluteFill>
	);
};
