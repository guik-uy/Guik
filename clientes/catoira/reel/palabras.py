"""Voz de un reel → voz un 10 % más rápida + el segundo en que empieza y termina cada palabra del guion.
Uso: <python con faster-whisper> clientes/catoira/reel/palabras.py r01b-grasera voz.mp3
  -> reel/audio/<reel>-voz.wav (×1,1, sin cambiar el tono) y reel/audio/<reel>-palabras.json
El guion sale de GUIONES (las palabras se escriben como en el guion, con su puntuación; Whisper solo da los tiempos).
faster-whisper está instalado en la plantilla Curiosidades Animadas: /home/user/curiosidades-animadas/.venv/bin/python
(con HF_HUB_DISABLE_XET=1 la primera vez, para bajar el modelo).
"""
import difflib, json, os, re, subprocess, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
RITMO = 1.1
GUIONES = {
    'r01b-grasera': 'Tu grasera te avisa antes de taparse. Una: olor feo en la cocina o en el patio. Dos: la pileta desagota lento. '
                    'Tres: gorgotea, y el agua vuelve a subir. ¿Y si no hacés nada? Se tapa. Y ahí ya es una urgencia. '
                    'Una limpieza a tiempo lo evita. Escribinos al 098 965 054.',
}

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9ñ]', '', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))

reel, voz = sys.argv[1:3]
os.makedirs(os.path.join(HERE, 'audio'), exist_ok=True)
rapida = os.path.join(HERE, 'audio', reel + '-voz.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', voz, '-af', f'atempo={RITMO}', '-ar', '48000', '-ac', '1', rapida], check=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', rapida],
                           capture_output=True, text=True, check=True).stdout)
texto = GUIONES[reel]; guion = texto.split()
from faster_whisper import WhisperModel
seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(
    rapida, language='es', word_timestamps=True, vad_filter=False, condition_on_previous_text=False, initial_prompt=texto)
oidas = [(w.word.strip(), w.start, w.end) for s in seg for w in (s.words or []) if w.word.strip()]
# cada palabra del guion con el tiempo de la palabra oída que le corresponde; las que faltan, repartidas en su hueco
a, b = [norm(w) for w in guion], [norm(w) for w, _, _ in oidas]
t = [None] * len(a)
for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
    for k in range(m.size):
        t[m.a + k] = (oidas[m.b + k][1], oidas[m.b + k][2])
i = 0
while i < len(a):
    if t[i] is None:
        j = i
        while j < len(a) and t[j] is None: j += 1
        t0 = t[i - 1][1] if i else 0.0
        t1 = t[j][0] if j < len(a) else dur
        paso = max(t1 - t0, .05) / (j - i)
        for k in range(i, j): t[k] = (t0 + paso * (k - i), t0 + paso * (k - i + 1))
        i = j
    else:
        i += 1
oidas_ok = sum(1 for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks() for _ in range(m.size))
out = {'duracion': round(dur, 3), 'palabras': [{'p': w, 'ini': round(x[0], 3), 'fin': round(x[1], 3)} for w, x in zip(guion, t)]}
json.dump(out, open(os.path.join(HERE, 'audio', reel + '-palabras.json'), 'w'), ensure_ascii=False, indent=1)
print(f'{len(guion)} palabras ({oidas_ok} oídas claras) en {dur:.2f} s')
for w in out['palabras']: print(f"{w['ini']:6.2f} {w['fin']:6.2f}  {w['p']}")
