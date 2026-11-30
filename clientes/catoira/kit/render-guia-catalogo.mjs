// Render de la guía "Catálogo y mensaje de bienvenida": kit/guia-catalogo-bienvenida.html → kit/guia-catalogo-bienvenida.pdf (A4).
// Uso: node clientes/catoira/kit/render-guia-catalogo.mjs  · Avisa si alguna página se desborda (contenido debajo del pie).
import { createRequire } from 'node:module'; import { fileURLToPath, pathToFileURL } from 'node:url'; import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const here = path.dirname(fileURLToPath(import.meta.url));
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
await page.goto(pathToFileURL(path.join(here, 'guia-catalogo-bienvenida.html')).href);
await page.evaluate(() => document.fonts.ready);
await page.evaluate(() => Promise.all([...document.images].map(i => i.decode())));
const qa = await page.evaluate(() => [...document.querySelectorAll('.page')].map((p, i) => {
  const pie = p.querySelector('.pie'); const lim = pie ? pie.getBoundingClientRect().top - 4 : p.getBoundingClientRect().bottom;
  let max = 0; p.querySelectorAll('*').forEach(e => { if (e.closest('.pie')) return; const r = e.getBoundingClientRect(); if (r.height) max = Math.max(max, r.bottom); });
  return max > lim ? `página ${i + 1}: se pasa ${Math.round(max - lim)} px` : null;
}).filter(Boolean));
console.log(qa.length ? 'QA:\n  ' + qa.join('\n  ') : 'QA: ninguna página se desborda');
const out = path.join(here, 'guia-catalogo-bienvenida.pdf');
await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
await browser.close();
console.log('ok', out);
