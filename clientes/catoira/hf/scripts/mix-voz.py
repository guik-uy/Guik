"""Diálogo de los reels mezcla (r19-r21): personajes de los reels de humor + motion graphics de r16-r18.
Cada voz es UNA toma de ElevenLabs (eleven_v4) con todas sus frases de los tres reels (hf/voz-original/mix-*.mp3);
los tiempos de cada palabra son los que devolvió ElevenLabs (scripts/palabras-mix.json).
Corta cada frase, la acelera x1,1 (el nene además sube 4 semitonos, como en los reels de humor) y la ubica en el reel.
Escribe rNN/assets/voz/rNN-voz.wav y rNN/assets/dialogo.js (window.DLG: quién habla, cuándo y cada palabra).
Uso: python3 scripts/mix-voz.py r19|r20|r21"""
import numpy as np, subprocess, sys, os, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
R = sys.argv[1]; SR = 48000; K = 1.1; T0 = .12
PAL = json.load(open('scripts/palabras-mix.json'))
# (quién, desde, hasta en su toma, pausa antes). ('hueco', segundos) reserva lugar para un efecto (miau, descarga).
GUION = {
 'r19': [('carlos', .08, 3.44, 0), ('carlos', 4.80, 9.92, .3), ('carlos', 11.12, 15.64, .6), ('carlos', 16.60, 18.30, .25),
         ('bigote', .08, 2.20, .55), ('carlos', 19.04, 23.36, .45), ('bigote', 3.589, 4.60, .5), ('carlos', 24.08, 25.92, .2),
         ('carlos', 26.80, 30.24, .35), ('carlos', 30.867, 32.56, .3), ('bigote', 5.92, 8.44, .7)],
 'r20': [('abuela', .07, 2.04, 0), ('bigote', 9.76, 10.52, .25), ('nene', .32, 1.52, .2), ('hueco', .85, .2),
         ('rafi', 0, 2.0, .3), ('rafi', 4.08, 9.6, .35), ('rafi', 10.64, 14.24, .3), ('rafi', 15.44, 19.2, .3),
         ('bigote', 11.84, 12.88, .7), ('abuela', 3.28, 4.76, .25), ('nene', 2.64, 3.56, .25), ('hueco', .85, .2),
         ('rafi', 20.32, 22.56, .35)],
 'r21': [('nene', 4.693, 5.72, 0), ('hueco', .55, .1), ('gustavo', .08, 4.16, .15), ('gustavo', 5.24, 8.48, .3),
         ('gustavo', 9.60, 13.12, .3), ('gustavo', 13.52, 14.40, .2), ('gustavo', 15.28, 17.76, .35), ('gustavo', 18.72, 22.0, .45),
         ('gustavo', 22.867, 23.84, .3), ('abuela', 5.92, 9.68, .5), ('nene', 6.853, 7.84, .25), ('abuela', 10.68, 11.68, .25),
         ('gustavo', 24.72, 27.12, .55)],
}[R]
SEMI = {'nene': 4}
tomas = {}
def toma(q):
    if q not in tomas:
        tomas[q] = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'voz-original/mix-{q}.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                                capture_output=True, check=True).stdout, np.float32)
    return tomas[q]
def procesa(seg, q):
    st = SEMI.get(q, 0)
    if st: r = 2**(st/12); af = f'asetrate={SR*r:.0f},aresample={SR},atempo={K/r:.4f},highpass=f=90'
    else: af = f'atempo={K}'
    y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', af, '-f', 'f32le', '-'],
                                     input=seg.tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
    n = min(len(y)//4, int(.006*SR)); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
    return y
t = T0; partes = [np.zeros(int(T0*SR), np.float32)]; dlg = []; huecos = []
for L in GUION:
    if L[0] == 'hueco':
        d, p = L[1], L[2]; partes.append(np.zeros(int((p+d)*SR), np.float32)); huecos.append([round(t+p, 3), round(t+p+d, 3)]); t += p+d; continue
    q, a, b, p = L
    partes.append(np.zeros(int(p*SR), np.float32)); t += p
    ws = [w for w in PAL[q] if w[1] >= a-.02 and w[2] <= b+.02]
    a0 = max(0, a-.05); b0 = b+.1
    x = toma(q); y = procesa(x[int(a0*SR):int(b0*SR)], q); d = len(y)/SR
    pal = [[w[0], round(t+(w[1]-a0)/K, 3), round(min(t+(w[2]-a0)/K, t+d-.02), 3)] for w in ws]
    dlg.append({'q': q, 's': pal[0][1], 'e': pal[-1][2], 'w': pal})
    partes.append(y); t += d
partes.append(np.zeros(int(.3*SR), np.float32))
voz = np.concatenate(partes)
os.makedirs(f'{R}/assets/voz', exist_ok=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', f'{R}/assets/voz/{R}-voz.wav'], input=voz.tobytes(), check=True)
open(f'{R}/assets/dialogo.js', 'w').write('// generado por scripts/mix-voz.py: quién habla, cuándo y cada palabra (segundos del reel)\n'
    f'window.DLG = {json.dumps(dlg, ensure_ascii=False)};\nwindow.HUECOS = {json.dumps(huecos)};\n')
print(f'{R}: la voz dura {len(voz)/SR:.2f} s')
for i, l in enumerate(dlg): print(f'  {i:2d} {l["q"]:8s} {l["s"]:6.2f}-{l["e"]:6.2f}  {" ".join(w[0] for w in l["w"])}')
print('  huecos:', huecos)
