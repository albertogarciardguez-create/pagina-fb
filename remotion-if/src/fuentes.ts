import {continueRender, delayRender, staticFile} from 'remotion';

// Carga las tipografías locales (OFL) antes de pintar el primer cuadro.
const FAMILIAS: [string, string][] = [
  ['Montserrat XB', 'fonts/Montserrat-ExtraBold.ttf'],
  ['Montserrat SB', 'fonts/Montserrat-SemiBold.ttf'],
  ['Inter', 'fonts/Inter-Regular.otf'],
  ['Inter SB', 'fonts/Inter-SemiBold.otf'],
];

let cargadas = false;
export const cargarFuentes = () => {
  if (cargadas || typeof document === 'undefined') return;
  cargadas = true;
  const h = delayRender('fuentes');
  Promise.all(
    FAMILIAS.map(([n, f]) => {
      const ff = new FontFace(n, `url(${staticFile(f)})`);
      return ff.load().then((x) => (document as any).fonts.add(x));
    })
  )
    .then(() => continueRender(h))
    .catch((e) => {
      console.error(e);
      continueRender(h);
    });
};
