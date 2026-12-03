"""Cambia una palabra de la voz de un reel por la misma palabra dicha en otra toma (misma voz), sin mover nada más.

Uso: python3 clientes/catoira/reel/empalme.py <voz.wav> <toma.mp3> --toma-on S --voz-on S --desde S --hasta S
  - La toma se procesa igual que en palabras.py (×1,1, 48 kHz, mono).
  - toma-on / voz-on: donde arranca la parte sonora de la palabra (cruce de -30 dB) en la toma y en la voz.
    La palabra nueva arranca exactamente donde arrancaba la vieja, así los tiempos del JSON y del video no cambian.
  - desde / hasta: tramo de la voz que se reemplaza (en segundos de la voz). Los dos bordes caen en pausas.
  - El nivel se iguala con el arranque de la palabra (la "U" de "Una"/"Uno", igual en las dos) y los bordes se
    funden en 25 ms (potencia constante). Fuera del tramo y de los fundidos, la voz queda idéntica, muestra por muestra.
  - Elegir los bordes donde la voz y la toma tienen el mismo nivel (silencio con silencio, respiración con respiración).
Reel 1 (r01b), "Una:" → "Uno:" (3/12), sobre la voz aprobada (la del commit 27c2a7c):
  python3 clientes/catoira/reel/empalme.py clientes/catoira/reel/audio/r01b-grasera-voz.wav \
      clientes/catoira/reel/audio/r01b-voz-uno-toma.mp3 --toma-on 2.641 --voz-on 2.461 --desde 2.38 --hasta 2.81
"""
import argparse, subprocess, sys
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser()
ap.add_argument('voz'); ap.add_argument('toma')
for k in ('--toma-on', '--voz-on', '--desde', '--hasta'): ap.add_argument(k, type=float, required=True)
ap.add_argument('--fundido', type=float, default=0.025)
ap.add_argument('--igualar', type=float, default=0.08, help='segundos del arranque de la palabra con que se iguala el nivel')
ap.add_argument('-o', '--salida', help='por defecto pisa voz.wav')
a = ap.parse_args()

voz, sr = sf.read(a.voz, dtype='int16')
info = sf.info(a.voz)
if voz.ndim != 1 or sr != 48000 or info.subtype != 'PCM_16': sys.exit('la voz tiene que ser WAV mono, 48 kHz, 16 bits (la de palabras.py)')
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', a.toma, '-af', 'atempo=1.1', '-ar', '48000', '-ac', '1', '-f', 'f32le', '-'],
                     capture_output=True, check=True).stdout
toma = np.frombuffer(raw, dtype='<f4').astype(np.float64)
v = voz.astype(np.float64) / 32768

d = a.toma_on - a.voz_on                      # segundos de la toma = segundos de la voz + d
S = lambda t: int(round(t * sr))
rms = lambda x: np.sqrt(np.mean(x ** 2))
g = rms(v[S(a.voz_on):S(a.voz_on + a.igualar)]) / rms(toma[S(a.toma_on):S(a.toma_on + a.igualar)])

i0, i1, f = S(a.desde - a.fundido), S(a.hasta + a.fundido), S(a.fundido)
j0 = i0 + S(d)
if j0 < 0 or j0 + (i1 - i0) > len(toma): sys.exit('el tramo se sale de la toma')
nuevo = toma[j0:j0 + (i1 - i0)] * g
w = np.ones(i1 - i0)                           # peso de la toma: sube en el primer fundido, baja en el último
r = np.linspace(0, 1, f, endpoint=False) + .5 / f
w[:f], w[-f:] = np.sin(r * np.pi / 2), np.cos(r * np.pi / 2)
out = v.copy()
out[i0:i1] = v[i0:i1] * np.sqrt(1 - w ** 2) + nuevo * w
pcm = np.clip(np.round(out * 32768), -32768, 32767).astype(np.int16)
pcm[:i0], pcm[i1:] = voz[:i0], voz[i1:]
sf.write(a.salida or a.voz, pcm, sr, subtype='PCM_16')

db = lambda x: 20 * np.log10(rms(x) + 1e-12)
print(f'toma corrida {d:+.3f} s, nivel {20 * np.log10(g):+.2f} dB; tramo {a.desde:.3f}–{a.hasta:.3f} s (+{a.fundido * 1000:.0f} ms de fundido)')
print(f'bordes: voz {db(v[i0:i0 + f]):.1f} / toma {db(nuevo[:f]):.1f} dB al entrar, voz {db(v[i1 - f:i1]):.1f} / toma {db(nuevo[-f:]):.1f} dB al salir')
print(f'muestras cambiadas {int(np.sum(pcm != voz))} de {len(voz)} (solo entre {i0 / sr:.3f} y {i1 / sr:.3f} s)')
