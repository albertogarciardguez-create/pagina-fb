// node render.mjs episodios/<id>.json [--revision] [--desde N --hasta M]
// Requiere haber corrido antes: python3 preparar.py episodios/<id>.json
import {bundle} from '@remotion/bundler';
import {renderMedia, renderStill, selectComposition} from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
const ruta = args[0];
const ep = JSON.parse(fs.readFileSync(ruta, 'utf8'));
const linea = JSON.parse(fs.readFileSync(`public/${ep.id}/linea.json`, 'utf8'));
const props = {ep, linea};
const salida = path.join('salida', ep.id);
fs.mkdirSync(salida, {recursive: true});
const browserExecutable = process.env.CHROME === '' ? undefined : (process.env.CHROME || (fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined));
const chromiumOptions = process.env.CHROME === '' ? {} : {gl: 'swangle'};

const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
const comp = await selectComposition({serveUrl, id: 'Documental', inputProps: props, browserExecutable, chromiumOptions});

if (args.includes('--revision')) {
  // cuadros sueltos para revisar: el centro de cada escena
  for (const e of linea.escenas) {
    for (const k of [0.35, 0.8]) {
      const frame = Math.min(comp.durationInFrames - 1, Math.round((e.t0 + e.dur * k) * linea.fps));
      await renderStill({composition: comp, serveUrl, inputProps: props, frame, output: `${salida}/rev/e${String(e.i).padStart(2, '0')}_${k}.jpg`, imageFormat: 'jpeg', jpegQuality: 80, browserExecutable, chromiumOptions, scale: 0.5});
    }
  }
  console.log('revisión lista en', `${salida}/rev`);
  process.exit(0);
}

const portada = await selectComposition({serveUrl, id: 'Portada', inputProps: props, browserExecutable, chromiumOptions});
await renderStill({composition: portada, serveUrl, inputProps: props, output: `${salida}/portada.jpg`, imageFormat: 'jpeg', jpegQuality: 92, browserExecutable, chromiumOptions});
console.log('portada lista');

let ultimo = -1;
await renderMedia({
  composition: comp, serveUrl, inputProps: props, codec: 'h264', crf: 18, pixelFormat: 'yuv420p',
  audioCodec: 'aac', audioBitrate: '256k', outputLocation: `${salida}/${ep.id}.mp4`,
  browserExecutable, chromiumOptions, concurrency: Number(process.env.PROCESOS || 2),
  onProgress: ({progress}) => { const p = Math.floor(progress * 20); if (p !== ultimo) { ultimo = p; console.log(`render ${Math.round(progress * 100)}%`); } },
});
console.log('video listo:', `${salida}/${ep.id}.mp4`);
