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
    'r01b-grasera': 'Tu grasera te avisa antes de taparse. Uno: olor feo en la cocina o en el patio. Dos: la pileta desagota lento. '
                    'Tres: gorgotea, y el agua vuelve a subir. ¿Y si no hacés nada? Se tapa. Y ahí ya es una urgencia. '
                    'Una limpieza a tiempo lo evita. Escribinos al 098 965 054.',
    'r03-tanque': 'El agua de tu canilla pasa primero por acá: el tanque. ¿Hace cuánto no lo limpiás? Fijate en tres cosas. '
                  'Una: si el agua sale con olor. Dos: si sale con color o con restos. Tres: si la tapa no cierra bien. '
                  'Llega el verano y se usa más agua. Mejor que esté limpio. Limpiamos tanques en casas y edificios. '
                  'Escribinos al 098 965 054.',
    'r04-diagnostico': 'Antes de romper una pared, sabé dónde está la falla. Una mancha o una pérdida muchas veces nace lejos '
                       'de donde la ves. Por eso, primero, un diagnóstico: vamos al lugar y buscamos el origen. Te llevás un '
                       'plan claro: lo urgente y lo preventivo. Sirve como segunda opinión, o antes de comprar una propiedad. '
                       'Escribinos al 098 965 054.',
    # r05: esta es la toma original (audio/r05-tormentas-voz-v1.wav). El arranque final, "Los medios están anunciando tormentas fuertes…", lo pega r05-empalme.py
    'r05-tormentas': 'Se vienen tormentas fuertes. ¿Tu azotea está preparada? Así estaba esta azotea, con los desagües tapados. '
                     'Y esto es lo que los tapaba: tierra y restos. El problema no es solo la lluvia: son los pluviales, '
                     'los sifones y las cámaras tapadas. Limpiamos pluviales, sifones y cámaras, en casas y edificios. '
                     'No esperes a que el agua entre. Escribinos al 098 965 054.',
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
import numpy as np  # se decodifica con ffmpeg (algunas versiones de PyAV no le sirven a faster-whisper)
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', rapida, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'],
                                   capture_output=True, check=True).stdout, dtype=np.float32)
seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(
    pcm, language='es', word_timestamps=True, vad_filter=False, condition_on_previous_text=False, initial_prompt=texto)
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
