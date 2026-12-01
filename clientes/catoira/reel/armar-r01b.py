"""Arma r01b-grasera.html: toma la plantilla r01b-plantilla.html y le pone la ilustración, los estilos y el olor del
reel 01 (r01-grasera.html), así las dos versiones comparten el dibujo. Agrega lo nuevo de la ilustración: el rebalse de
la pileta y la cruz en la entrada de la grasera ("se tapa").
Uso: python3 clientes/catoira/reel/armar-r01b.py
"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'r01-grasera.html')).read()
tpl = open(os.path.join(HERE, 'r01b-plantilla.html')).read()

style = src[src.index('<style>'):src.index('</style>') + len('</style>')]
i0 = src.index('  <svg id="ill"'); i1 = src.index('</svg>', i0) + len('</svg>')
svg = src[i0:i1]
svg = re.sub(r'style="left:\d+px;top:\d+px;width:\d+px"', 'style="left:80px;top:720px;width:920px"', svg, count=1)
nuevo = '''    <!-- se tapa: la pileta rebalsa y la entrada de la grasera queda bloqueada -->
    <g id="rebal" fill="#5FD0C1"><circle cx="84" r="7"/><circle cx="80" r="6"/><circle cx="276" r="7"/><circle cx="281" r="6"/></g>
    <g id="tapX"><circle cx="392" cy="420" r="34" fill="#2A1E12" stroke="#E2CD96" stroke-width="5"/><path d="M378 406l28 28m0-28-28 28" stroke="#E2CD96" stroke-width="6"/></g>
  </svg>'''
svg = svg[:-len('</svg>')].rstrip() + '\n' + nuevo
v0 = src.index('// olor: las rayitas'); v1 = src.index('window.renderAt=async function')
volutas = src[v0:v1].rstrip()
out = tpl.replace('{{STYLE}}', style).replace('{{SVG}}', svg).replace('{{VOLUTAS}}', volutas)
assert '{{' not in out
open(os.path.join(HERE, 'r01b-grasera.html'), 'w').write(out)
print('ok r01b-grasera.html')
