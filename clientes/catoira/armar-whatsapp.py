"""Arma la carpeta "WhatsApp Fernando" (zip) para terminar WhatsApp Business: guía + fotos en orden.
Uso: python3 clientes/catoira/armar-whatsapp.py  ->  entrega/WhatsApp Fernando.zip
  0. Guía - Catálogo y mensaje de bienvenida.pdf   (kit/guia-catalogo-bienvenida.pdf)
  1. Catálogo/01 - Visita diagnóstica.png ... 10 - Mantenimiento para edificios.png   (piezas/catalogo, nombres de textos.js)
  2. Perfil/Foto de perfil.png (la de fondo liso)  ·  2. Perfil/Portada de WhatsApp Business.png
"""
import os, json, subprocess, zipfile, glob

HERE = os.path.dirname(os.path.abspath(__file__))
R = 'WhatsApp Fernando/'
nombres = json.loads(subprocess.run(['node', '-e', "const T=require(process.argv[1]);console.log(JSON.stringify(T.wa.catalogo.map(c=>c[0])))",
                                     os.path.join(HERE, 'kit', 'textos.js')], capture_output=True, text=True, check=True).stdout)
cat = sorted(glob.glob(os.path.join(HERE, 'piezas', 'catalogo', 'catalogo-*.png')))
assert len(cat) == len(nombres) == 10, (len(cat), len(nombres))
archivos = [(os.path.join(HERE, 'kit', 'guia-catalogo-bienvenida.pdf'), '0. Guía - Catálogo y mensaje de bienvenida.pdf')]
archivos += [(f, f'1. Catálogo/{i + 1:02d} - {n.replace("/", "-")}.png') for i, (f, n) in enumerate(zip(cat, nombres))]
archivos += [(os.path.join(HERE, 'piezas', 'perfil', 'catoira-foto-perfil-liso.png'), '2. Perfil/Foto de perfil.png'),
             (os.path.join(HERE, 'piezas', 'portadas', 'portada-whatsapp-business.png'), '2. Perfil/Portada de WhatsApp Business.png')]
out = os.path.join(HERE, 'entrega', 'WhatsApp Fernando.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for src, dst in archivos:
        z.write(src, R + dst)
        print(dst)
print('ok', out, os.path.getsize(out) // 1024, 'KB')
