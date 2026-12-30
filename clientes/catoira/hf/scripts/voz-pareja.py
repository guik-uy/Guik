#!/usr/bin/env python3
"""Empareja el volumen de cada frase (los personajes salieron con niveles distintos), comprime suave y deja
rNN/assets/voice/voz.wav lista para normalizar. Uso: python3 scripts/voz-pareja.py r19 | r20 | r21"""
import json, subprocess, sys, wave
import numpy as np
R = sys.argv[1]; SR = 48000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{R}/assets/voz/{R}-voz-pad.wav', '-af', 'acompressor=threshold=-22dB:ratio=3:attack=4:release=90:makeup=5dB',
    '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
s = open(f'{R}/assets/dialogo.js').read(); D = json.JSONDecoder().raw_decode(s[s.index('window.DLG') + 13:])[0]
g = np.zeros(len(x)); rms = []
for l in D:
    v = np.concatenate([x[int(a * SR):int(b * SR)] for _, a, b in l['w']]); r = 20 * np.log10(np.sqrt(np.mean(v ** 2))); d = float(np.clip(-17.6 - r, -5, 10)); rms.append(round(d, 1))
    g[max(0, int((l['s'] - .06) * SR)):int((l['e'] + .14) * SR)] = d
k = np.hanning(int(.05 * SR)); g = np.convolve(np.pad(g, len(k), mode='edge'), k / k.sum(), 'same')[len(k):-len(k)]
x = x * 10 ** (g / 20)
p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'alimiter=limit=0.84:level=false', '-ar', str(SR), f'{R}/assets/voice/voz.wav'], input=x.astype(np.float32).tobytes(), check=True)
print(R, 'ganancia por frase (dB):', rms)
