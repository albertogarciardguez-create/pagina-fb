import React from 'react';

// Analista ficticio dibujado en código (vectores con sombreado). Lienzo 600×900: cabeza al centro (300, 250),
// hombros en y≈470; lo de abajo queda detrás del escritorio. a = amplitud de la voz (0–1) para la boca.
export type Cfg = {piel: string; pielSombra: string; pelo: string; peinado: string; barba: boolean; lentes: boolean; saco: string; camisa: string; ojos: string; lado: string};

const mezcla = (h: string, k: number) => {
	const n = parseInt(h.slice(1), 16);
	const r = Math.min(255, Math.max(0, ((n >> 16) & 255) * k)), g = Math.min(255, Math.max(0, ((n >> 8) & 255) * k)), b = Math.min(255, Math.max(0, (n & 255) * k));
	return `rgb(${r | 0},${g | 0},${b | 0})`;
};

export const Presentador: React.FC<{cfg: Cfg; id: string; f: number; a: number; hablando: boolean; reaccion: number}> = ({cfg, id, f, a, hablando, reaccion}) => {
	const mira = cfg.lado === 'izq' ? 1 : -1; // hacia el otro analista
	// parpadeo determinista
	const ciclo = (f + (id === 'A' ? 0 : 53)) % 97;
	const parp = ciclo < 4 ? 0.12 : 1;
	// cabeza: balanceo suave, más vivo al hablar
	const bob = Math.sin(f / 9) * (hablando ? 3.2 : 1.2) + (hablando ? a * 5 : 0);
	const giro = Math.sin(f / 23 + (id === 'A' ? 0 : 2)) * (hablando ? 3.5 : 1.6) + mira * (hablando ? 2 : 5);
	const ceja = hablando ? -a * 9 - (Math.sin(f / 7) > 0.7 ? 4 : 0) : reaccion * -10;
	const bocaAbre = hablando ? 3 + a * 30 : reaccion > 0.5 ? 2 : 0;
	const sonrisa = hablando ? 2 : reaccion > 0 ? 6 * reaccion : 3;
	// gesto de manos al hablar
	const g1 = hablando ? Math.sin(f / 6.5) * 10 * Math.min(1, a * 1.8) - 14 * Math.min(1, a * 2) : 0;
	const g2 = hablando ? Math.sin(f / 8 + 1.3) * 8 * Math.min(1, a * 1.5) : 0;
	const pS = mezcla(cfg.piel, 0.82), pL = mezcla(cfg.piel, 1.08);
	const sacoL = mezcla(cfg.saco, 1.35), sacoD = mezcla(cfg.saco, 0.7);
	const P = (s: string) => `${id}-${s}`;
	const largo = cfg.peinado === 'largo';
	return (
		<svg viewBox="0 0 600 900" width={600} height={900} style={{overflow: 'visible'}}>
			<defs>
				<radialGradient id={P('piel')} cx="45%" cy="38%" r="65%">
					<stop offset="0%" stopColor={pL} />
					<stop offset="62%" stopColor={cfg.piel} />
					<stop offset="100%" stopColor={pS} />
				</radialGradient>
				<linearGradient id={P('saco')} x1="0" y1="0" x2="0" y2="1">
					<stop offset="0%" stopColor={sacoL} />
					<stop offset="100%" stopColor={sacoD} />
				</linearGradient>
				<linearGradient id={P('pelo')} x1="0" y1="0" x2="0" y2="1">
					<stop offset="0%" stopColor={mezcla(cfg.pelo, 1.9)} />
					<stop offset="100%" stopColor={cfg.pelo} />
				</linearGradient>
				<radialGradient id={P('luz')} cx="30%" cy="20%" r="80%">
					<stop offset="0%" stopColor="rgba(255,255,255,.18)" />
					<stop offset="100%" stopColor="rgba(255,255,255,0)" />
				</radialGradient>
			</defs>
			{/* torso */}
			<g>
				<path d="M95 900 C 90 640, 120 520, 205 482 L 300 462 L 395 482 C 480 520, 510 640, 505 900 Z" fill={`url(#${P('saco')})`} />
				<path d="M252 470 L 300 600 L 348 470 L 330 462 L 300 480 L 270 462 Z" fill={cfg.camisa} />
				<path d="M262 468 L 300 520 L 338 468" fill="none" stroke={mezcla(cfg.camisa, 0.8)} strokeWidth={5} />
				<path d="M205 482 L 262 470 L 300 610 L 250 640 Z" fill={sacoL} opacity={0.55} />
				<path d="M395 482 L 338 470 L 300 610 L 350 640 Z" fill={sacoD} opacity={0.55} />
				<path d="M120 900 C 118 700, 140 580, 200 520" fill="none" stroke={sacoD} strokeWidth={4} opacity={0.6} />
				<path d="M480 900 C 482 700, 460 580, 400 520" fill="none" stroke={sacoD} strokeWidth={4} opacity={0.6} />
			</g>
			{/* cabeza */}
			<g transform={`translate(0 ${-bob}) rotate(${giro} 300 360)`}>
				{largo ? <path d="M178 250 C 160 120, 250 70, 310 74 C 390 78, 450 140, 428 260 C 440 360, 450 440, 440 500 L 160 500 C 150 430, 168 340, 178 250 Z" fill={`url(#${P('pelo')})`} /> : null}
				<rect x={262} y={330} width={76} height={120} rx={30} fill={pS} />
				<path d="M262 410 Q 300 445 338 410 L 338 450 Q 300 470 262 450 Z" fill={mezcla(cfg.piel, 0.7)} opacity={0.6} />
				<ellipse cx={203} cy={262} rx={18} ry={30} fill={cfg.pielSombra} />
				<ellipse cx={397} cy={262} rx={18} ry={30} fill={cfg.pielSombra} />
				<path d="M210 220 C 208 130, 250 95, 300 95 C 350 95, 392 130, 390 220 C 392 300, 372 352, 336 378 C 318 390, 282 390, 264 378 C 228 352, 208 300, 210 220 Z" fill={`url(#${P('piel')})`} />
				<path d="M222 300 C 238 350, 262 372, 300 378 C 338 372, 362 350, 378 300 C 372 340, 350 380, 300 388 C 250 380, 228 340, 222 300 Z" fill={pS} opacity={0.5} />
				{cfg.barba ? <path d="M226 300 C 240 352, 266 376, 300 380 C 334 376, 360 352, 374 300 C 370 330, 356 350, 330 352 C 312 340, 288 340, 270 352 C 244 350, 230 330, 226 300 Z" fill={cfg.pelo} opacity={0.42} /> : null}
				{/* ojos */}
				{[250, 350].map((x, i) => (
					<g key={i}>
						<ellipse cx={x} cy={236} rx={21} ry={12 * parp} fill="#F7F3EE" />
						<circle cx={x + mira * 5} cy={237} r={8.5 * Math.min(1, parp * 1.4)} fill={cfg.ojos} />
						<circle cx={x + mira * 5} cy={237} r={4 * parp} fill="#0A0806" />
						<circle cx={x + mira * 5 + 3} cy={233} r={2} fill="#fff" opacity={parp > 0.5 ? 0.9 : 0} />
						<path d={`M${x - 23} ${233 - 1} Q ${x} ${222 - 2 * parp} ${x + 23} ${233 - 1}`} fill="none" stroke={mezcla(cfg.piel, 0.55)} strokeWidth={3} />
					</g>
				))}
				{/* cejas */}
				<path d={`M226 ${206 + ceja * 0.6} Q 250 ${194 + ceja} 274 ${204 + ceja * 0.4}`} fill="none" stroke={cfg.pelo} strokeWidth={9} strokeLinecap="round" />
				<path d={`M326 ${204 + ceja * 0.4} Q 350 ${194 + ceja} 374 ${206 + ceja * 0.6}`} fill="none" stroke={cfg.pelo} strokeWidth={9} strokeLinecap="round" />
				{/* nariz */}
				<path d="M300 244 C 296 272, 288 290, 290 300 C 296 308, 310 308, 314 300" fill="none" stroke={mezcla(cfg.piel, 0.68)} strokeWidth={4} strokeLinecap="round" />
				<ellipse cx={300} cy={292} rx={16} ry={9} fill={pS} opacity={0.35} />
				{/* boca */}
				<g transform="translate(300 330)">
					<path d={`M-34 ${-sonrisa * 0.3} Q 0 ${-6 - sonrisa * 0.2} 34 ${-sonrisa * 0.3} Q 0 ${bocaAbre + 8 + sonrisa} -34 ${-sonrisa * 0.3} Z`} fill="#5A1F1F" />
					{bocaAbre > 6 ? <rect x={-22} y={-4} width={44} height={Math.min(10, bocaAbre * 0.35)} rx={4} fill="#F4EEE8" /> : null}
					<path d={`M-34 ${-sonrisa * 0.3} Q 0 ${-6 - sonrisa * 0.2} 34 ${-sonrisa * 0.3}`} fill="none" stroke={mezcla(cfg.piel, 0.55)} strokeWidth={5} strokeLinecap="round" />
					<path d={`M-26 ${bocaAbre * 0.7 + 8 + sonrisa * 0.6} Q 0 ${bocaAbre + 14 + sonrisa} 26 ${bocaAbre * 0.7 + 8 + sonrisa * 0.6}`} fill="none" stroke={mezcla(cfg.piel, 0.75)} strokeWidth={4} strokeLinecap="round" opacity={0.7} />
				</g>
				{/* pelo */}
				{largo ? (
					<path d="M208 230 C 196 120, 262 82, 316 88 C 380 94, 410 150, 394 236 C 380 180, 350 150, 300 138 C 262 150, 236 178, 226 250 Z" fill={`url(#${P('pelo')})`} />
				) : (
					<path d="M206 222 C 196 130, 250 84, 304 86 C 362 88, 408 128, 394 224 C 388 180, 372 152, 350 146 C 320 132, 270 134, 246 150 C 224 164, 214 190, 206 222 Z" fill={`url(#${P('pelo')})`} />
				)}
				{cfg.lentes ? (
					<g fill="none" stroke="#151515" strokeWidth={5}>
						<rect x={218} y={216} width={64} height={44} rx={14} />
						<rect x={318} y={216} width={64} height={44} rx={14} />
						<path d="M282 234 Q 300 226 318 234" />
						<rect x={218} y={216} width={64} height={44} rx={14} fill="rgba(180,220,255,.08)" stroke="none" />
					</g>
				) : null}
				<path d="M210 220 C 208 130, 250 95, 300 95 C 350 95, 392 130, 390 220 C 392 300, 372 352, 336 378 C 318 390, 282 390, 264 378 C 228 352, 208 300, 210 220 Z" fill={`url(#${P('luz')})`} />
			</g>
			{/* antebrazos y manos apoyados en el escritorio (el gesto levanta la mano al hablar) */}
			{[{x: 0, g: g1, lado: 1}, {x: 1, g: g2, lado: -1}].map(({x, g, lado}) => {
				const cx = x ? 372 : 228;
				return (
					<g key={x} transform={`rotate(${lado * g} ${x ? 470 : 130} 700)`}>
						<path d={x ? 'M500 640 C 505 720, 470 775, 400 792 L 392 748 C 440 730, 452 690, 445 640 Z' : 'M100 640 C 95 720, 130 775, 200 792 L 208 748 C 160 730, 148 690, 155 640 Z'} fill={sacoL} stroke={sacoD} strokeWidth={3} />
						<rect x={x ? 378 : 192} y={744} width={30} height={50} rx={8} fill={cfg.camisa} transform={`rotate(${x ? -14 : 14} ${x ? 393 : 207} 769)`} />
						<path d={`M${cx - 36} 760 C ${cx - 40} 742, ${cx - 14} 734, ${cx + 8} 738 C ${cx + 34} 742, ${cx + 44} 760, ${cx + 38} 776 C ${cx + 30} 794, ${cx - 20} 798, ${cx - 32} 784 Z`} fill={`url(#${P('piel')})`} stroke={pS} strokeWidth={3} />
						{[0, 1, 2].map((k) => <path key={k} d={`M${cx - 12 + k * 14} 742 Q ${cx - 10 + k * 14} 762 ${cx - 14 + k * 14} 786`} fill="none" stroke={pS} strokeWidth={2.5} opacity={0.7} />)}
					</g>
				);
			})}
		</svg>
	);
};
