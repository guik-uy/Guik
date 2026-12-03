// Vista de ejemplo de un reel en Instagram (interfaz aproximada) para controlar que nada importante quede tapado.
// node clientes/catoira/reel/qa/vista-instagram.mjs <reel-final.mp4> <portada.png> "<primera línea de la descripción>" <t1> <t2> <t3> <salida.png> ["Reel 1"]
import { createRequire } from 'node:module'; import http from 'node:http'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
import { execFileSync } from 'node:child_process';
const require = createRequire(import.meta.url); const { chromium } = require('playwright');
const [video, portada, caption, t1, t2, t3, salida, titulo = 'Reel'] = process.argv.slice(2);
if (!salida) { console.error('uso: vista-instagram.mjs <video> <portada> "<descripción>" <t1> <t2> <t3> <salida.png> [título]'); process.exit(1); }
const HERE = path.dirname(new URL(import.meta.url).pathname), CAT = path.resolve(HERE, '../..');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'vista-ig-'));
[t1, t2, t3].forEach((t, i) => execFileSync('ffmpeg', ['-v', 'error', '-y', '-ss', t, '-i', video, '-frames:v', '1', path.join(tmp, `f${i + 1}.png`)]));
fs.copyFileSync(portada, path.join(tmp, 'portada.png'));
fs.copyFileSync(path.join(CAT, 'piezas/perfil/catoira-foto-perfil.png'), path.join(tmp, 'avatar.png'));
fs.copyFileSync(path.join(CAT, 'reel/fonts/inter-latin-wght-normal.woff2'), path.join(tmp, 'inter-latin-wght-normal.woff2'));
const coma = t => String(t).replace('.', ',');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
fs.writeFileSync(path.join(tmp, 'index.html'), fs.readFileSync(path.join(HERE, 'vista-instagram.html'), 'utf8')
  .replaceAll('{{TITULO}}', esc(titulo)).replaceAll('{{CAPTION}}', esc(caption)).replaceAll('{{T1}}', coma(t1)).replaceAll('{{T2}}', coma(t2)).replaceAll('{{T3}}', coma(t3)));
const srv = http.createServer((q, r) => { const f = path.join(tmp, decodeURIComponent(new URL(q.url, 'http://x').pathname)); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200); fs.createReadStream(f).pipe(r); });
await new Promise(r => srv.listen(0, '127.0.0.1', r));
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2380, height: 1300 }, deviceScaleFactor: 1 });
await p.goto(`http://127.0.0.1:${srv.address().port}/index.html`); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
await p.screenshot({ path: salida, fullPage: true }); await b.close(); srv.close(); fs.rmSync(tmp, { recursive: true });
console.log('ok', salida);
