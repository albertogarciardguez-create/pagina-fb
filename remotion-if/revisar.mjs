import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import fs from 'fs';
const [,, propsFile, outPrefix, ...frames] = process.argv;
const serveUrl = await bundle({entryPoint: process.cwd()+'/src/index.ts'});
const inputProps = JSON.parse(fs.readFileSync(propsFile,'utf8'));
const comp = await selectComposition({serveUrl, id: 'Noticia', inputProps, browserExecutable: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'});
for (const f of frames) await renderStill({composition: comp, serveUrl, output: `${outPrefix}-${f}.jpg`, frame: +f, inputProps, imageFormat:'jpeg', scale: 0.34, browserExecutable: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'});
