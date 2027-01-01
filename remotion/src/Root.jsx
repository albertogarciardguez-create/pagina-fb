import React from 'react';
import { Composition } from 'remotion';
import { Video } from './Video';
import { Corto } from './Corto';

// Los datos (tema, narración, escenas, diagrama) llegan como props desde build/<id>.json,
// que genera preparar.py a partir de temas/<id>.json. El código no cambia entre temas.
export const Root = () => (
  <>
  <Composition
    id="ComoFunciona"
    component={Video}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={30 * 60}
    defaultProps={{ tema: null, timing: null }}
    calculateMetadata={({ props }) => ({
      durationInFrames: Math.max(30, Math.ceil(((props.timing && props.timing.total) || 60) * 30)),
    })}
  />
  <Composition
    id="Corto"
    component={Corto}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={30 * 30}
    defaultProps={{ corto: null, clips: [], voz: [], dialogo: [], total: 30 }}
    calculateMetadata={({ props }) => ({ durationInFrames: Math.max(30, Math.ceil((props.total || 30) * 30)) })}
  />
  </>
);
