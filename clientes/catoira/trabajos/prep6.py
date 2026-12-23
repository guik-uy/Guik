# Uso: python3 clientes/catoira/trabajos/prep6.py <carpeta con las fotos de WhatsApp> clientes/catoira/trabajos/06-grasera-abono/fotos
# Trabajo 06: fotos de Fernando (WhatsApp, 738×1600) → autocontraste suave, ×1,5 lanczos y enfoque suave
import sys, os
from PIL import Image, ImageOps, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
fs = sorted(os.listdir(src))
nombres = {4: 'antes-grasera', 10: 'antes-grasa', 3: 'antes-registro', 5: 'aspiradora', 7: 'limpiando',
           8: 'aspirando-adentro', 11: 'aspirando-arriba', 12: 'cerrada'}
os.makedirs(dst, exist_ok=True)
for i, n in nombres.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(src, fs[i]))).convert('RGB')
    im = Image.blend(im, ImageOps.autocontrast(im, cutoff=1), .5)
    im = im.resize((round(im.width * 1.5), round(im.height * 1.5)), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=55, threshold=2))
    im.save(os.path.join(dst, n + '.jpg'), quality=92)
    print(n, fs[i], im.size)
