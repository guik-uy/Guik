"""Voz + música + efectos para los reels de Catoira, con la imagen sincronizada a la voz.

1) Sincronizar (antes de renderizar):  python3 clientes/catoira/reel/sonido.py r01-grasera sync voz.mp3
   Corta la voz en frases por sus pausas (tiene que dar una frase por escena, ANCLAS), ubica cada frase cuando entra
   su escena y, si la frase anterior todavía habla, corre la escena. Escribe SYNC en el HTML (tiempo real ↔ diseño)
   y guarda la voz ya ubicada en .video-out/<reel>-voz.wav. Después: render final con render-timeline.mjs.
2) Mezclar (con el MP4 ya renderizado):  python3 clientes/catoira/reel/sonido.py r01-grasera mezcla musica.mp3  (o '-' sin música)
   Voz adelante, música abajo que baja sola cuando habla la voz (sidechain), efectos de earshot y -14 LUFS (Instagram).
   Sale <reel>-final.mp4 (el video no se re-codifica).
3) Reels atados a palabras (r01b…):  python3 clientes/catoira/reel/sonido.py r01b-grasera palabras -
   Voz ×1,1 de palabras.py + efectos anclados a palabras (CUES_PAL), sin música, -14 LUFS.
   Un efecto del BANCO que empieza con '@' es un archivo propio (p. ej. de ElevenLabs, en audio/sfx/) y no usa earshot.
   CAMAS: un fondo continuo (lluvia) en loop, con su volumen dibujado por puntos anclados a palabras.
"""
import os, re, sys, json, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '.video-out')
SR = 48000
# por reel: segundo de diseño en que entra cada escena que tiene una frase de voz, y duración de diseño
ANCLAS = {
    'r01-grasera': {'escenas': [0.15, 3.3, 6.75, 10.15, 13.55, 17.5], 'salidas': [2.95, 6.45, 9.85, 13.25, 16.45, None], 'fin': 21.2,
                    'frases': ['¿Tu grasera necesita limpieza? Fijate en estas tres señales.', 'Una: olor feo…', 'Dos: la pileta…',
                               'Tres: gorgotea…', 'No esperes a que se tape…', 'Escribinos al 098 965 054.']},
}
# efectos (tiempo de diseño): banco earshot -> (id, opciones, segundos hasta el golpe)
BANCO = {
    'hit': ('cut_hit/air', [], 0.04), 'wh': ('swipe/velvet', ['--apex', '0.3'], 0.3),
    'pop': ('ui_pop/soft', [], 0.04), 'drip': ('drip/plink', [], 0.03), 'bub': ('drip/bubble', [], 0.02),
    'ok': ('notify/mid_tine', [], 0.04), 'big': ('whoosh_big/swell', ['--apex', '0.6'], 0.6), 'cta': ('notify/m1', [], 0.0),
}
CUES = {
    'r01-grasera': [('hit', .15, -14),
        *[('wh', t, -12) for t in (3.15, 6.6, 10.0, 13.4)],
        *[('pop', t, -15) for t in (3.35, 6.8, 10.2)],
        *[('drip', t, -18) for t in (7.6, 8.5, 9.4)],
        *[('bub', t, -18) for t in (11.0, 11.6, 12.3)],
        ('ok', 15.0, -12), ('big', 17.2, -11), ('cta', 18.35, -15)],
}

def sh(*a, **k): return subprocess.run(a, check=True, capture_output=True, text=True, **k)
def dur(f): return float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f).stdout)

def frases(voz, anclas):
    """Tramos con voz (inicio, fin), uno por escena. Entre todas las pausas elige las n-1 que mejor caen donde empieza
    cada escena (el guion se escribe a la medida del video), prefiriendo las más largas: así una pausa dentro de una
    frase ("Una: …") no la parte."""
    n = len(anclas)
    log = subprocess.run(['ffmpeg', '-hide_banner', '-i', voz, '-af', 'silencedetect=noise=-38dB:d=0.12', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    D = dur(voz)
    pausas = [(s, e) for s, e in zip(st, en) if s > 0.05 and e < D - 0.05]
    if len(pausas) < n - 1:
        sys.exit(f'la voz tiene {len(pausas)} pausas y hacen falta {n - 1}: revisá el texto o bajá el umbral')
    # programación dinámica: pausas en orden, la k-ésima elegida abre la frase k+1 (ancla anclas[k+1])
    P, K, INF = len(pausas), n - 1, float('inf')
    costo = lambda j, k: abs(pausas[j][1] - anclas[k + 1]) - 0.8 * (pausas[j][1] - pausas[j][0])
    best = [[INF] * P for _ in range(K)]; prev = [[-1] * P for _ in range(K)]
    for j in range(P): best[0][j] = costo(j, 0)
    for k in range(1, K):
        for j in range(k, P):
            i = min(range(k - 1, j), key=lambda i: best[k - 1][i])
            best[k][j] = best[k - 1][i] + costo(j, k); prev[k][j] = i
    j = min(range(K - 1, P), key=lambda j: best[K - 1][j]); idx = []
    for k in range(K - 1, -1, -1): idx.append(j); j = prev[k][j]
    cortes = [pausas[j] for j in reversed(idx)]
    ini = en[0] if st and st[0] <= 0.05 else 0.0
    cola = [s for s, e in zip(st, en + [D] * (len(st) - len(en))) if e >= D - 0.05 and s > 0.05]
    fin = cola[0] if cola else D  # silencio al final
    tramos, a = [], ini
    for s, e in cortes:
        tramos.append((a, s)); a = e
    tramos.append((a, fin))
    return [(round(a, 3), round(b, 3)) for a, b in tramos]

def leer_sync(html):
    m = re.search(r'const SYNC=(\[\[.*?\]\]);', open(html).read())
    return json.loads(m.group(1).replace('T_END', '0')) if m else None

def warp_inv(sync, d):  # diseño -> real
    for k in range(1, len(sync)):
        if d <= sync[k][1] or k == len(sync) - 1:
            (a0, d0), (a1, d1) = sync[k - 1], sync[k]
            return a0 + (d - d0) * (a1 - a0) / (d1 - d0)

def sync(reel, voz):
    A = ANCLAS[reel]; esc = A['escenas']
    tr = frases(voz, esc)
    sal = A.get('salidas') or [None] * len(esc)
    LEAD, HOLD = 0.12, 0.2  # la escena entra un poquito antes que la frase y su texto se queda un poco después
    pares, ubic, prev, prev_sal, prev_r = [[0, 0]], [], None, None, None
    for k, ((a, b), d) in enumerate(zip(tr, esc)):
        if prev is None: t = d + LEAD
        else:  # la transición entre escenas dura lo mismo que en el diseño
            t = max(d + LEAD, prev_r + (d - prev_sal) + LEAD if prev_sal is not None else prev + 0.3)
        if k: pares.append([round(t - LEAD, 3), d])
        prev = t + (b - a)
        if sal[k] is not None:  # el texto de la escena no se va mientras la voz lo dice (y corre a lo sumo 25 % más rápido)
            r = round(max(prev + HOLD, t - LEAD + (sal[k] - d) / 1.25), 3)
            pares.append([r, sal[k]]); prev_r = r
        prev_sal = sal[k]
        ubic.append((a, b, t))
    fin = round(max(pares[-1][0] + (A['fin'] - pares[-1][1]), prev + 1.8), 3)
    pares.append([fin, A['fin']])
    for i in range(1, len(pares)):
        assert pares[i][0] > pares[i - 1][0] and pares[i][1] > pares[i - 1][1], pares
    html = os.path.join(HERE, reel + '.html'); s = open(html).read()
    s, n = re.subn(r'const SYNC=\[\[.*?\]\];', 'const SYNC=' + json.dumps(pares, separators=(',', ':')) + ';', s)
    assert n == 1; open(html, 'w').write(s)
    # voz ubicada: cada frase en su lugar, con fundidos cortos para que no haga clic
    os.makedirs(OUT, exist_ok=True)
    fil = []
    for i, (a, b, t) in enumerate(ubic):
        ms = round(t * 1000)
        fil.append(f'[0:a]atrim={max(0, a - 0.04):.3f}:{b + 0.08:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates={SR}:channel_layouts=stereo,'
                   f'afade=t=in:d=0.02,areverse,afade=t=in:d=0.06,areverse,adelay={ms}|{ms}[v{i}]')
    fil.append(''.join(f'[v{i}]' for i in range(len(ubic))) + f'amix=inputs={len(ubic)}:normalize=0,apad,atrim=0:{fin:.3f}[o]')
    sh('ffmpeg', '-y', '-v', 'error', '-i', voz, '-filter_complex', ';'.join(fil), '-map', '[o]', '-c:a', 'pcm_s24le',
       os.path.join(OUT, reel + '-voz.wav'))
    for (a, b, t), f in zip(ubic, A['frases']):
        print(f'{t:6.2f}s  ({b - a:4.2f}s)  {f}')
    print('SYNC', pares, '→ duración', fin, 's')

def mezcla(reel, musica):
    video = os.path.join(HERE, reel + '.mp4'); D = dur(video)
    syn = leer_sync(os.path.join(HERE, reel + '.html'))
    voz = os.path.join(OUT, reel + '-voz.wav')
    tmp = tempfile.mkdtemp(); wav = {}
    cues = CUES[reel]
    for k in {c[0] for c in cues}:
        sid, opts, _ = BANCO[k]; wav[k] = os.path.join(tmp, k + '.wav')
        sh('earshot', 'sfx', 'render', sid, '-o', wav[k], '--sr', str(SR), *opts)
    con_musica = musica != '-'  # '-' = sin música (pedido de Guille para el reel 01)
    ins = ['-i', voz] + (['-i', musica] if con_musica else ['-f', 'lavfi', '-t', '1', '-i', 'anullsrc=r=48000:cl=stereo']); fil = []
    for i, (k, t, db) in enumerate(cues):
        ins += ['-i', wav[k]]; ms = max(0, round((warp_inv(syn, t) - BANCO[k][2]) * 1000))
        fil.append(f'[{i + 2}:a]aformat=sample_rates={SR}:channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{i}]')
    fil.append(''.join(f'[s{i}]' for i in range(len(cues))) + f'amix=inputs={len(cues)}:normalize=0[sfx]')
    fil.append(f'[0:a]aformat=sample_rates={SR}:channel_layouts=stereo,asplit=2[voz][key]')
    # música: a la medida del video, con entrada y salida suaves, y que se corra cuando habla la voz
    fil.append(f'[1:a]aformat=sample_rates={SR}:channel_layouts=stereo,atrim=0:{D:.3f},asetpts=PTS-STARTPTS,apad,atrim=0:{D:.3f},'
               f'afade=t=in:d=0.4,afade=t=out:st={D - 1.6:.3f}:d=1.6,volume={-15 if con_musica else -90}dB[mus0]')
    fil.append('[mus0][key]sidechaincompress=threshold=0.03:ratio=6:attack=30:release=450[mus]')
    fil.append('[voz][mus][sfx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,'
               f'aresample={SR},atrim=0:{D:.3f}[out]')
    mix = os.path.join(OUT, reel + '-mezcla.wav')
    sh('ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', ';'.join(fil), '-map', '[out]', '-c:a', 'pcm_s24le', mix)
    final = os.path.join(HERE, reel + '-final.mp4')
    sh('ffmpeg', '-y', '-v', 'error', '-i', video, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
       '-b:a', '256k', '-shortest', '-movflags', '+faststart', final)
    print('ok', final, os.path.getsize(final) // 1024 // 1024, 'MB')

# ---------------------------------------------------------------- reels atados a palabras (palabras.py), sin música
# cue: (efecto, palabra tal cual en el guion, vez, segundos de corrimiento, dB). 'corte' = whoosh en cada barrido.
CUES_PAL = {
    'r01b-grasera': [('hit', 'Tu', 0, 0, -14),
        *[('whf', w, v, -2 / 60, -10) for w, v in (('Uno:', 0), ('Dos:', 0), ('Tres:', 0), ('¿Y', 0), ('Una', 0), ('Escribinos', 0))],
        *[('pop', w, 0, .02, -13) for w in ('Uno:', 'Dos:', 'Tres:')],
        ('drip', 'lento.', 0, 0, -16), ('drip', 'lento.', 0, .35, -18),
        ('bub', 'gorgotea,', 0, 0, -15), ('bub', 'gorgotea,', 0, .25, -17), ('bub', 'gorgotea,', 0, .5, -16),
        ('thud', 'tapa.', 0, 0, -9), ('ok', 'evita.', 0, -.2, -12), ('cta', '098', 0, -.1, -15)],
}
BANCO.update({'whf': ('whoosh_fast/tight', ['--apex', '0.16'], 0.16), 'thud': ('cut_hit/kick', [], 0.013)})
BANCO.update({'tapa': ('knock/plastic', [], 0.0), 'brillo': ('mallet/celesta', [], 0.0), 'lupa': ('fit/whoosh.short/bamboo_swish', [], 0.13),
              'clic': ('click/soft', [], 0.004)})
CUES_PAL['r03-tanque'] = [('hit', 'El', 0, 0, -14),
    *[('whf', w, 0, -2 / 60, -10) for w in ('Fijate', 'Una:', 'Dos:', 'Tres:', 'Llega', 'Limpiamos', 'Escribinos')],
    ('pop', 'acá:', 0, .1, -14), ('thud', 'tanque.', 0, 0, -11),
    *[('pop', w, 0, .02, -13) for w in ('Una:', 'Dos:', 'Tres:')],
    ('drip', 'restos.', 0, 0, -16), ('drip', 'restos.', 0, .3, -18),
    ('tapa', 'tapa', 0, 0, -12), ('tapa', 'tapa', 0, .2, -15),
    ('brillo', 'verano', 0, 0, -15), ('ok', 'limpio.', 0, 0, -12),
    ('pop', 'casas', 0, 0, -15), ('pop', 'edificios.', 0, 0, -15), ('cta', '098', 0, -.1, -15)]
CUES_PAL['r04-diagnostico'] = [('hit', 'Antes', 0, 0, -14),
    *[('whf', w, 0, -2 / 60, -10) for w in ('Una', 'Por', 'Te', 'Sirve', 'Escribinos')],
    ('pop', 'falla.', 0, 0, -13), ('drip', 'pérdida', 0, .1, -16), ('drip', 'pérdida', 0, .4, -18), ('thud', 'lejos', 0, 0, -11),
    ('lupa', 'vamos', 0, 0, -13), ('thud', 'origen.', 0, 0, -11), ('clic', 'urgente', 0, 0, -12), ('clic', 'preventivo.', 0, 0, -12),
    ('pop', 'segunda', 0, 0, -14), ('pop', 'comprar', 0, 0, -14), ('cta', '098', 0, -.1, -15)]

# r05 (tormentas): efectos de ElevenLabs (audio/sfx/, flow 7TLIFPnUQSggnsMTXSsP). Golpe = segundos hasta el pico, medido.
BANCO.update({'trueno': ('@audio/sfx/trueno.mp3', [], 0.27), 'whe': ('@audio/sfx/whoosh.mp3', [], 0.41),
              'pope': ('@audio/sfx/pop.mp3', [], 0.03)})
CUES_PAL['r05-tormentas'] = [('trueno', 'tormentas', 0, 0, -15),
    *[('whe', w, 0, -2 / 60, -18) for w in ('Así', 'Y', 'El', 'Limpiamos', 'Escribinos')],
    ('pope', 'tierra', 0, 0, -3),
    *[('pope', w, 0, .02, -4) for w in ('pluviales,', 'sifones', 'cámaras')],
    *[('pope', w, v, .2, -5) for w, v in (('pluviales,', 1), ('sifones', 1), ('cámaras,', 0))],
    ('pope', 'casas', 0, 0, -6), ('pope', 'edificios.', 0, 0, -6), ('pope', '098', 0, -.1, -5)]
# cama: (archivo, [(palabra o None=segundo, vez, corrimiento, dB)]): el volumen va en línea recta entre puntos
CAMAS = {'r05-tormentas': [('audio/sfx/lluvia.mp3', [(None, 0, 0, -13), ('Así', 0, -.1, -13), ('Así', 0, .3, -18),
    ('El', 0, -.1, -18), ('El', 0, .3, -14), ('Limpiamos', 0, 0, -14), ('casas', 0, 0, -22), ('Escribinos', 0, 0, -24),
    ('Escribinos', 0, 1.2, -70)])]}
# versión orgánica (placa del medio al principio): misma voz y efectos + un barrido en el corte de "¿Tu"
CUES_PAL['r05-tormentas-medios'] = CUES_PAL['r05-tormentas'] + [('whe', '¿Tu', 0, -2 / 60, -19)]
CAMAS['r05-tormentas-medios'] = CAMAS['r05-tormentas']
VOZ_DE = {'r05-tormentas-medios': 'r05-tormentas'}  # reel -> nombre de su voz y sus palabras en audio/

def env_expr(puntos):
    """volumen (lineal) de ffmpeg con eval=frame a partir de puntos (segundo, dB)"""
    e = f'{puntos[-1][1]}'
    for (t0, g0), (t1, g1) in reversed(list(zip(puntos, puntos[1:]))):
        e = f'if(lt(t,{t1:.3f}),{g0}+({g1 - g0})*(t-{t0:.3f})/{max(t1 - t0, 1e-3):.3f},{e})'
    return f"pow(10,({e})/20)"

def mezcla_palabras(reel, _):
    video = os.path.join(HERE, reel + '.mp4'); D = dur(video)
    pal = json.load(open(os.path.join(HERE, 'audio', VOZ_DE.get(reel, reel) + '-palabras.json')))['palabras']
    def T(p, vez):
        l = [w for w in pal if w['p'] == p]
        return l[vez]['ini']
    voz = os.path.join(HERE, 'audio', VOZ_DE.get(reel, reel) + '-voz.wav')
    tmp = tempfile.mkdtemp(); wav = {}; cues = CUES_PAL[reel]
    for k in {c[0] for c in cues}:
        sid, opts, _ = BANCO[k]
        if sid.startswith('@'): wav[k] = os.path.join(HERE, sid[1:]); continue
        wav[k] = os.path.join(tmp, k + '.wav')
        sh('earshot', 'sfx', 'render', sid, '-o', wav[k], '--sr', str(SR), *opts)
    ins = ['-i', voz]; fil = []
    for i, (k, p, vez, dt, db) in enumerate(cues):
        ins += ['-i', wav[k]]; ms = max(0, round((T(p, vez) + dt - BANCO[k][2]) * 1000))
        fil.append(f'[{i + 1}:a]aformat=sample_rates={SR}:channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{i}]')
    camas = CAMAS.get(reel, [])
    for j, (arch, pts) in enumerate(camas):
        n = len(cues) + 1 + j; ins += ['-stream_loop', '-1', '-i', os.path.join(HERE, arch)]
        pts = [((0 if p is None else T(p, vez)) + dt, db) for p, vez, dt, db in pts]
        fil.append(f'[{n}:a]aformat=sample_rates={SR}:channel_layouts=stereo,atrim=0:{D:.3f},asetpts=N/SR/TB,'
                   f"volume='{env_expr(pts)}':eval=frame[c{j}]")
    fil.append(f'[0:a]aformat=sample_rates={SR}:channel_layouts=stereo[voz]')
    fil.append('[voz]' + ''.join(f'[s{i}]' for i in range(len(cues))) + ''.join(f'[c{j}]' for j in range(len(camas))) +
               f'amix=inputs={len(cues) + len(camas) + 1}:normalize=0,apad,'
               f'atrim=0:{D:.3f},loudnorm=I=-14:TP=-1.5:LRA=9,aresample={SR}[out]')
    mix = os.path.join(OUT, reel + '-mezcla.wav'); os.makedirs(OUT, exist_ok=True)
    sh('ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', ';'.join(fil), '-map', '[out]', '-c:a', 'pcm_s24le', mix)
    final = os.path.join(HERE, reel + '-final.mp4')
    sh('ffmpeg', '-y', '-v', 'error', '-i', video, '-i', mix, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
       '-b:a', '256k', '-shortest', '-movflags', '+faststart', final)
    print('ok', final, os.path.getsize(final) // 1024 // 1024, 'MB')

if __name__ == '__main__':
    reel, modo, arch = sys.argv[1:4]
    {'sync': sync, 'mezcla': mezcla, 'palabras': mezcla_palabras}[modo](reel, arch)
