# Uso: python3 -I clientes/catoira/trabajos/prep7.py <carpeta con las fotos de WhatsApp> clientes/catoira/trabajos/07-revestimiento-piedra/fotos
# Trabajo 07: fotos de Fernando (WhatsApp) → recorte, autocontraste suave, lanczos y enfoque suave.
# antes-pared: sin la marca "Galaxy A54 5G" de abajo a la izquierda ni la vista de la ventana (se veía gente afuera).
# antes-ambiente: es una captura con franjas negras a los costados; se recorta al contenido y se agranda ×2.
import sys, os
from PIL import Image, ImageOps, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
fs = sorted(os.listdir(src))
#        índice: (nombre, recorte o None, escala)
fotos = {0: ('antes-pared', (64, 70, 2040, 830), 1.5),
         1: ('antes-ambiente', (311, 2, 1289, 736), 2.0),
         2: ('despues-ventanas', None, 1.5),
         3: ('despues-vertical', None, 1.5),
         4: ('despues-ambiente', None, 1.5)}
os.makedirs(dst, exist_ok=True)
for i, (n, caja, k) in fotos.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(src, fs[i]))).convert('RGB')
    if caja: im = im.crop(caja)
    im = Image.blend(im, ImageOps.autocontrast(im, cutoff=1), .5)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6 if k < 2 else 2.2, percent=55 if k < 2 else 70, threshold=2))
    im.save(os.path.join(dst, n + '.jpg'), quality=92)
    print(n, fs[i], im.size)
