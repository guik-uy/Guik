"""Arma la carpeta "WhatsApp Fernando" (zip) para terminar WhatsApp Business: guía + fotos en orden.
Uso: python3 clientes/catoira/armar-whatsapp.py  ->  entrega/WhatsApp Fernando.zip  +  entrega/Fotos WhatsApp Fernando.zip
Para el celular (lo que se le manda): la guía en PDF aparte + "Fotos WhatsApp Fernando.zip", una sola carpeta con las
12 fotos en JPG calidad 95 (sin submuestreo de color), numeradas 01–12 (11 foto de perfil, 12 portada), ~2 MB.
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

# carpeta para el celular: 12 JPG sueltos, numerados
from PIL import Image
import io
fotos = archivos[1:]
celu = os.path.join(HERE, 'entrega', 'Fotos WhatsApp Fernando.zip')
with zipfile.ZipFile(celu, 'w', zipfile.ZIP_STORED) as z:
    for i, (src, dst) in enumerate(fotos, 1):
        nombre = os.path.splitext(os.path.basename(dst))[0]
        if not nombre[:2].isdigit():
            nombre = f'{i:02d} - ' + ('Foto de perfil' if 'perfil' in nombre.lower() else 'Portada de WhatsApp')
        buf = io.BytesIO()
        Image.open(src).convert('RGB').save(buf, 'JPEG', quality=95, subsampling=0, optimize=True)
        z.writestr(f'Fotos WhatsApp Fernando/{nombre}.jpg', buf.getvalue())
        print(nombre + '.jpg')
print('ok', celu, os.path.getsize(celu) // 1024, 'KB')
