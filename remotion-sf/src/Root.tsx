import React from 'react';
import {Composition} from 'remotion';
import {Debate, PortadaDebate} from './Debate';
import {Leyenda, PortadaLeyenda} from './Leyenda';

// Las cuatro composiciones leen sus props de salida/<id>/props.json (engine/build_remotion.py).
const meta = ({props}: any) => ({durationInFrames: Math.max(30, props.duracion || 300)});
const vacio: any = {lineas: [], palabras: [], duracion: 300, cierre: {q: [], opts: [], de: 9999}, elenco: {}, jugador: {nombre: '', corto: '', c1: '#D0102B', c2: '#FFFFFF'}};

export const Root: React.FC = () => (
	<>
		<Composition id="Debate" component={Debate as any} width={1080} height={1920} fps={30} durationInFrames={300} defaultProps={vacio} calculateMetadata={meta} />
		<Composition id="Leyenda" component={Leyenda as any} width={1080} height={1920} fps={30} durationInFrames={300} defaultProps={vacio} calculateMetadata={meta} />
		<Composition id="PortadaDebate" component={PortadaDebate as any} width={1080} height={1920} fps={30} durationInFrames={1} defaultProps={vacio} />
		<Composition id="PortadaLeyenda" component={PortadaLeyenda as any} width={1080} height={1920} fps={30} durationInFrames={1} defaultProps={vacio} />
	</>
);
