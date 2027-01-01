import React from 'react';
import {Composition} from 'remotion';
import {Documental} from './Documental';
import {Portada} from './Portada';
import {H, Props, W} from './lib';

const vacio: Props = {ep: {id: 'x', escenas: []}, linea: {fps: 30, total: 1, frames: 30, escenas: []}};

export const Root: React.FC = () => (
  <>
    <Composition
      id="Documental"
      component={Documental as any}
      width={W}
      height={H}
      fps={30}
      durationInFrames={30}
      defaultProps={vacio as any}
      calculateMetadata={({props}) => ({durationInFrames: (props as any).linea.frames})}
    />
    <Composition id="Portada" component={Portada as any} width={W} height={H} fps={30} durationInFrames={1} defaultProps={vacio as any} />
  </>
);
