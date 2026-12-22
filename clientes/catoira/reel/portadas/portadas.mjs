import { createRequire } from 'node:module'; import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const require = createRequire(import.meta.url); const { chromium } = require('playwright');
const dir = process.argv[2], outDir = process.argv[3];
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(new URL(q.url, 'http://x').pathname)); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const base = `http://127.0.0.1:${srv.address().port}/`;
const b = await chromium.launch();
// sin más argumentos, las portadas de los reels 1, 3 y 4; si no: node portadas.mjs <carpeta> <salida> <html> <t> <nombre.png> [...]
const extra = process.argv.slice(4), lista = [];
for (let i = 0; i + 2 < extra.length; i += 3) lista.push([extra[i], +extra[i + 1], extra[i + 2]]);
for (const [html, t, name] of lista.length ? lista : [['r01b-grasera.html', 1.9, 'Portada reel 1.png'], ['r03-tanque.html', 2.3, 'Portada reel 3.png'], ['r04-diagnostico.html', 1.3, 'Portada reel 4.png']]) {
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto(base + html + '?t=' + t); await p.waitForFunction(() => window.__ready || window.__error);
  await p.evaluate(async t => { await window.renderAt(t); document.getElementById('cap').style.display = 'none'; }, t);
  await (await p.$('.story')).screenshot({ path: path.join(outDir, 'tmp.png') });
  const { execFileSync } = await import('node:child_process');
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', path.join(outDir, 'tmp.png'), '-vf', 'scale=1080:1920:flags=lanczos', path.join(outDir, name)]);
  await p.close();
}
fs.unlinkSync(path.join(outDir, 'tmp.png')); await b.close(); srv.close(); console.log('ok');
