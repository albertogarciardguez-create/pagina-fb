import React from 'react';
import {Composition} from 'remotion';
import {Noticia, NoticiaProps, Portada} from './Noticia';
import {FPS, H, W} from './tema';

// Props de arranque para el Studio; el render real recibe noticias/<id>.json procesado por producir.py.
const ejemplo: NoticiaProps = {
  id: 'ejemplo',
  plantilla: 'general',
  fecha: '31 DIC 2026',
  lugar: 'CIUDAD JUÁREZ, CHIH.',
  banda: {titulo: 'Ejemplo de banda', fuente: 'Fuente: ejemplo'},
  ticker: ['Cintillo de ejemplo'],
  escenas: [
    {tipo: 'titular', titulo: 'Titular de <em>ejemplo</em>', kicker: 'NOTICIA', _ini: 0, _dur: 3},
    {tipo: 'cierre', _ini: 3, _dur: 3},
  ],
  duracion: 6,
  subtitulos: [],
};

export const Root: React.FC = () => (
  <>
    <Composition
      id="Noticia"
      component={Noticia as any}
      fps={FPS}
      width={W}
      height={H}
      durationInFrames={180}
      defaultProps={ejemplo}
      calculateMetadata={({props}) => ({durationInFrames: Math.ceil((props as NoticiaProps).duracion * FPS)})}
    />
    <Composition id="Portada" component={Portada as any} fps={FPS} width={W} height={H} durationInFrames={1} defaultProps={ejemplo} />
  </>
);
