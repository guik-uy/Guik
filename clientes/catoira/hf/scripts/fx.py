#!/usr/bin/env python3
"""Efectos de r20 y r21: escribe los <audio> entre <!--fx--> y <!--/fx--> de rNN/index.html.
Cada efecto se anota por el momento en que se VE el golpe; el archivo arranca antes, según dónde tiene el ataque.
También sintetiza (sin bibliotecas ajenas) la descarga del inodoro y la gota: assets/sfx/descarga.wav y gota.wav.
Uso: python3 scripts/fx.py r20 | r21"""
import re, subprocess, sys, wave
import numpy as np
SR = 48000
ONSET = {'pop': .115, 'click': .046, 'click-soft': .046, 'whoosh': .161, 'whoosh-short': .161, 'ping': .32, 'notification': .084,
         'golpe-1': .048, 'golpe-2': .022, 'sparkle': .023, 'error': .04, 'miau-corto': 0, 'descarga': 0, 'gota': 0}
TOPE = {'sparkle': 1.5, 'notification': 1.2, 'ping': 1.3, 'error': 1.2}
FX = {
 'r20': [(.12,'pop',.35),(1.5,'whoosh-short',.25),(2.4,'whoosh-short',.3),(3.45,'whoosh-short',.3),(4.62,'whoosh',.35),(4.767,'miau-corto',.6),(5.9,'golpe-2',.32),
         (7.12,'whoosh-short',.25),(7.48,'golpe-2',.28),(7.5,'ping',.3),(8.25,'whoosh',.4),(8.73,'gota',.5),(9.58,'click',.35),(9.73,'gota',.5),(10.73,'gota',.4),
         (11.2,'pop',.35),(11.4,'click',.3),(11.6,'click',.3),(11.8,'click',.3),(12.06,'golpe-1',.35),(13.6,'whoosh',.4),(14.2,'whoosh-short',.3),(15.92,'pop',.4),
         (16.14,'error',.3),(17.4,'whoosh',.4),(17.64,'click',.3),(18.42,'click',.4),(18.82,'click',.4),(19.26,'click',.4),(19.5,'ping',.25),(19.95,'pop',.4),(21.1,'whoosh-short',.3),
         (21.62,'click-soft',.4),(21.95,'click-soft',.4),(22.2,'click-soft',.4),(22.42,'click-soft',.4),(22.05,'pop',.3),(24.45,'whoosh-short',.35),(24.86,'gota',.5),(25.08,'golpe-2',.35),
         (25.677,'miau-corto',.6),(26.95,'whoosh-short',.3),(27.2,'sparkle',.2),(28.75,'notification',.3)],
 'r21': [(.12,'pop',.35),(1.0,'whoosh-short',.25),(1.27,'descarga',.5),(1.85,'whoosh',.25),(3.0,'whoosh-short',.3),(6.6,'whoosh-short',.25),(7.2,'sparkle',.3),(7.4,'click',.35),
         (8.36,'error',.3),(10.1,'whoosh-short',.22),(10.58,'pop',.3),(10.7,'sparkle',.22),(11.62,'ping',.28),(12.43,'golpe-1',.35),(12.45,'pop',.4),(13.3,'whoosh-short',.25),(13.48,'pop',.35),
         (14.62,'pop',.32),(14.92,'pop',.32),(15.22,'pop',.32),(15.75,'whoosh-short',.25),(16.28,'golpe-2',.4),(17.0,'whoosh',.35),(17.84,'golpe-1',.5),(18.62,'click',.3),
         (18.84,'click',.3),(19.16,'pop',.4),(19.55,'golpe-2',.35),(20.56,'gota',.4),(21.66,'gota',.3),(22.05,'whoosh',.4),(23.15,'pop',.3),(24.08,'pop',.38),(24.6,'pop',.38),
         (25.18,'pop',.38),(25.4,'ping',.25),(25.98,'whoosh-short',.25),(27.55,'whoosh-short',.35),(28.02,'golpe-2',.35),(28.04,'click',.45),(28.75,'whoosh-short',.3),(28.9,'pop',.35),
         (30.75,'notification',.3)]}
def guardar(p, x):
    x = x / np.max(np.abs(x)) * .8
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
def banda(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 6) / np.sqrt(1 + (f / hi) ** 6); return np.fft.irfft(X, len(x))
def descarga():  # golpe de agua, remolino que baja y gorgoteo final
    rng = np.random.default_rng(21); n = int(1.35 * SR); t = np.arange(n) / SR
    a = banda(rng.normal(size=n), 250, 5200) * np.minimum(1, t / .05) * np.exp(-t * 2.6)
    b = banda(rng.normal(size=n), 90, 700) * np.minimum(1, t / .12) * np.exp(-t * 2.0) * (1 + .6 * np.sin(2 * np.pi * (5 + 7 * t) * t))
    g = np.zeros(n)
    for k in range(9):
        t0 = .62 + k * .075 + rng.uniform(-.015, .015); d = .07; m = int(d * SR); i = int(t0 * SR); tt = np.arange(m) / SR; f = rng.uniform(170, 330) * (1 + 1.6 * tt / d)
        if i + m < n: g[i:i + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / d) * (1 - k * .07)
    return (a / np.abs(a).max() + .9 * b / np.abs(b).max() + .55 * g) * np.minimum(1, (1.35 - t) / .15)
def gota():
    d = .16; t = np.arange(int(d * SR)) / SR; f = 620 + 900 * (t / d) ** 1.4; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 24) * np.minimum(1, t / .002) * np.minimum(1, (d - t) / .02)
R = sys.argv[1]; S = f'{R}/assets/sfx/'
guardar(S + 'gota.wav', gota())
if R == 'r21': guardar(S + 'descarga.wav', descarga())
def largo(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True, check=True).stdout)
D = float(re.search(r'data-duration="([\d.]+)"', open(f'{R}/index.html').read()).group(1)); L = {}; out = []
for i, (tv, n, v) in enumerate(sorted(FX[R])):
    ext = 'wav' if n in ('gota', 'descarga', 'miau-corto', 'golpe-1', 'golpe-2') else 'mp3'; L.setdefault(n, largo(f'{S}{n}.{ext}'))
    s = max(0, tv - ONSET[n]); d = min(L[n], TOPE.get(n, 9), D - s)
    out.append(f'      <audio id="fx-{i:02d}" src="assets/sfx/{n}.{ext}" data-start="{s:.3f}" data-duration="{int(d * 1000) / 1000}" data-track-index="{6 + i}" data-volume="{v}"></audio>')
p = f'{R}/index.html'; h = open(p).read(); h = re.sub(r'<!--fx-->.*?<!--/fx-->', lambda m: '<!--fx-->\n' + '\n'.join(out) + '\n      <!--/fx-->', h, flags=re.S); open(p, 'w').write(h)
print(R, len(out), 'efectos')
