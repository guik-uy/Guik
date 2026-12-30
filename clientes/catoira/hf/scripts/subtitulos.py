"""Grupos de subtítulos (1-3 palabras) desde los tiempos de la voz.
Corta en puntuación, en pausas de 150 ms o más, a las 3 palabras o a los 18 caracteres.
Junta palabras que se leen como una (números dichos en letras -> cifra).
Escribe rNN/assets/subs.js con window.SUBS = [{s, e, w: [[texto, desde, hasta, acento]]}].
Uso: python3 scripts/subtitulos.py r16|r17|r18"""
import json, sys, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
R = sys.argv[1]
W = json.load(open(f'{R}/assets/voz/{R}-palabras.json'))
# (palabras dichas, texto que se muestra)
JUNTAR = {'r16': [], 'r17': [(['Ciento', 'treinta'], '130'), (['dos', 'mil', 'diecisiete:'], '2017:'), (['doscientos', 'cincuenta'], '250'), (['hilo', 'dental'], 'hilo dental')],
          'r18': [(['once', 'mil'], '11.000'), (['ciento', 'ochenta'], '180')]}[R]
ACENTO = {'r16': {'mancha', 'pintura', 'agua', 'sube', 'suelo.', 'poros', 'esponja.', 'capilaridad.', 'sales:', 'blanco', 'no', 'vuelve.', 'paso', 'humedad.'},
          'r17': {'130', 'toneladas.', 'cloaca', 'Londres', '250', 'toallitas', 'grasa', 'papel.', 'aceite', 'caño.', 'pelos', 'dental', 'tres', 'pis,', 'caca'},
          'r18': {'gota', 'segundo.', 'nada,', '11.000', 'litros', '180', 'duchas.', 'cuerito', 'escondida?', 'canillas', 'contador', 'moviendo...', 'pérdida.'}}[R]
HASTA = {'r16': 22.5, 'r17': 24.6, 'r18': 19.5}[R]   # desde ahí habla el cierre (tiene su propio texto)
FUNC = {'la', 'el', 'los', 'las', 'de', 'en', 'que', 'y', 'un', 'una', 'con', 'se', 'por', 'al', 'lo', 'no', 'es', 'si', 'del'}
ws = []; i = 0
while i < len(W):
    for dichas, txt in JUNTAR:
        if [w[2] for w in W[i:i+len(dichas)]] == dichas:
            ws.append([txt, W[i][0], W[i+len(dichas)-1][1]]); i += len(dichas); break
    else:
        ws.append([W[i][2], W[i][0], W[i][1]]); i += 1
ws = [w for w in ws if w[1] < HASTA]
grupos = []; cur = []
for j, w in enumerate(ws):
    cur.append(w)
    corta = re.search(r'[.,:;?!…]$', w[0]) or w[0].endswith('...')
    hueco = ws[j+1][1] - w[2] if j+1 < len(ws) else 9
    lleno = len(cur) == 3 or sum(len(x[0])+1 for x in cur) >= 18
    if corta or hueco >= .15 or lleno or j == len(ws)-1:
        if lleno and not corta and hueco < .15 and len(cur) > 1 and cur[-1][0].lower() in FUNC:
            grupos.append(cur[:-1]); cur = [cur[-1]]   # no cortar después de "la", "de", "que"...
        else:
            grupos.append(cur); cur = []
out = []
for k, g in enumerate(grupos):
    s = max(0, g[0][1]-.03); nxt = grupos[k+1][0][1]-.03 if k+1 < len(grupos) else 99
    e = min(g[-1][2]+.35, nxt, HASTA)
    limpio = lambda t: t.replace('...', '').rstrip('.,:;') if not t.endswith('?') else t
    out.append({'s': round(s, 3), 'e': round(e, 3), 'w': [[limpio(x[0]), x[1], x[2], 1 if x[0] in ACENTO else 0] for x in g]})
open(f'{R}/assets/subs.js', 'w').write('// generado por scripts/subtitulos.py\nwindow.SUBS = ' + json.dumps(out, ensure_ascii=False) + ';\n')
print(R, len(out), 'grupos:', ' | '.join(' '.join(x[0] for x in g['w']) for g in out))
