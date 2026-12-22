"""Reel 05: la voz arranca con "Los medios están anunciando tormentas fuertes. ¿Tu azotea está preparada?" (pedido de Guille).
Esa frase es una toma nueva (audio/r05-voz-inicio-medios.mp3, misma voz y modelo) y se le pega la voz de siempre desde "Así"
(audio/r05-tormentas-voz-v1.wav, la de palabras.py). Sale audio/r05-tormentas-voz.wav y audio/r05-tormentas-palabras.json
(las palabras nuevas con faster-whisper; las de siempre, corridas). Uso: HF_HUB_DISABLE_XET=1 python3 r05-empalme.py"""
import json, os, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); A = lambda f: os.path.join(HERE, 'audio', f); SR = 48000
CORTE_NUEVA, CORTE_VIEJA, AIRE, GAN = 4.26, 3.40, 0.04, -1.0  # s: después de "preparada?" en cada toma; dB a la nueva
def load(f, af, sr=SR):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', af, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'],
                                        capture_output=True, check=True).stdout, dtype=np.float32).copy()
nueva = load(A('r05-voz-inicio-medios.mp3'), 'atempo=1.1') * 10 ** (GAN / 20)
vieja = load(A('r05-tormentas-voz-v1.wav'), 'anull')
n = int(CORTE_NUEVA * SR); fade = int(.01 * SR); nueva = nueva[:n].copy(); nueva[-fade:] *= np.linspace(1, 0, fade)
voz = np.concatenate([nueva, np.zeros(int(AIRE * SR), np.float32), vieja[int(CORTE_VIEJA * SR):]])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le',
                A('r05-tormentas-voz.wav')], input=voz.astype(np.float32).tobytes(), check=True)
corr = CORTE_NUEVA + AIRE - CORTE_VIEJA
# palabras de la frase nueva
from faster_whisper import WhisperModel
texto = 'Los medios están anunciando tormentas fuertes. ¿Tu azotea está preparada?'
seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(
    load(A('r05-voz-inicio-medios.mp3'), 'atempo=1.1', 16000)[:int(CORTE_NUEVA * 16000)], language='es', word_timestamps=True, initial_prompt=texto)
ws = [w for s in seg for w in s.words]
guion = texto.split(); assert len(ws) == len(guion), [w.word for w in ws]
nuevas = [{'p': g, 'ini': round(w.start, 3), 'fin': round(w.end, 3)} for g, w in zip(guion, ws)]
pal = json.load(open(A('r05-tormentas-palabras-v1.json')))['palabras']
i = next(k for k, w in enumerate(pal) if w['p'] == 'Así')
resto = [{'p': w['p'], 'ini': round(w['ini'] + corr, 3), 'fin': round(w['fin'] + corr, 3)} for w in pal[i:]]
out = {'duracion': round(len(voz) / SR, 3), 'palabras': nuevas + resto}
json.dump(out, open(A('r05-tormentas-palabras.json'), 'w'), ensure_ascii=False, indent=1)
for w in out['palabras'][:12]: print(f"{w['ini']:6.2f} {w['fin']:6.2f}  {w['p']}")
print('...', out['palabras'][-1], 'duración', out['duracion'])
