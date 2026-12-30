"""Voz del narrador para r16-r18 (Rafi, ElevenLabs eleven_v4, una toma por reel).
Corta la toma en frases donde hay silencio, achica las pausas y la pasa a x1,1.
Las palabras y sus tiempos son los que devolvió ElevenLabs con la toma.
Escribe assets/voz/rNN-voz.wav y assets/voz/rNN-palabras.json ([desde, hasta, palabra] en segundos del reel).
Uso: python3 scripts/voz.py r16|r17|r18"""
import numpy as np, subprocess, sys, os, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
R = sys.argv[1]; SR = 48000; K = 1.1; T0 = .12
W = json.load(open('scripts/palabras-elevenlabs.json'))[R]
pal = [(w[0], w[1], w[2]) for w in W]
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'assets/voz/{R}-voz-original.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
h = SR // 100; e = np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0, len(x)-h, h)]); db = 20*np.log10(e/e.max()+1e-9)
cal = db < -48
sil = []; i = 0
while i < len(cal):
    if cal[i]:
        j = i
        while j < len(cal) and cal[j]: j += 1
        if j-i >= 15 or i == 0 or j == len(cal): sil.append((i/100, j/100))
        i = j
    else: i += 1
fr = [[max(0, a1-.03), b0+.06] for (a0, a1), (b0, b1) in zip(sil[:-1], sil[1:])]
if sil[0][0] > 0: fr.insert(0, [0, sil[0][0]+.06])
if sil[-1][1] < len(cal)/100: fr.append([sil[-1][1]-.03, len(x)/SR])
duena = lambda s: max(i for i, (a, b) in enumerate(fr) if a <= s+.12 or i == 0)
def ultima(i):
    ws = [w for w in pal if duena(w[1]) == i]; return ws[-1][0] if ws else ''
def pausa(w):
    if w.endswith('...'): return .26
    if w.endswith(('.', '?', '!')): return .2
    if w.endswith((':', ',')): return .13
    return .06
t = T0; out = []; partes = [np.zeros(int(T0*SR), np.float32)]
for i, (a, b) in enumerate(fr):
    seg = x[int(a*SR):int(b*SR)]
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={K}', '-f', 'f32le', '-'], input=seg.tobytes(), capture_output=True, check=True).stdout
    y = np.frombuffer(r, np.float32).copy(); n = min(len(y), int(.004*SR)); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
    d = len(y)/SR
    for w, s, f in pal:
        if duena(s) == i: out.append([round(t+max(0, s-a)/K, 3), round(min(t+(f-a)/K, t+d-.04), 3), w])
    p = pausa(ultima(i)); partes += [y, np.zeros(int(p*SR), np.float32)]; t += d+p
voz = np.concatenate(partes)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le', f'assets/voz/{R}-voz.wav'], input=voz.tobytes(), check=True)
json.dump(out, open(f'assets/voz/{R}-palabras.json', 'w'), ensure_ascii=False)
print(f'{R}: {len(fr)} frases, {len(out)} palabras de {len(pal)}, la voz dura {len(voz)/SR:.2f} s (termina en {out[-1][1]:.2f})')
for i, (a, b) in enumerate(fr): print(f'  {a:6.2f}-{b:6.2f}  {" ".join(w for w, s, f in pal if duena(s) == i)}')
