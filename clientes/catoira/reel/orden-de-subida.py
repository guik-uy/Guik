#!/usr/bin/env python3
"""Lámina y textos de los reels elegidos por Guille, en orden de subida.
Uso (desde clientes/catoira): python3 reel/orden-de-subida.py -> entrega/reels-orden-de-subida.png y .txt"""
from PIL import Image, ImageDraw, ImageFont
import re
# (reel, nombre corto, tipo). La serie "Curiosidades de tu casa" sale en orden (#1 a #6) y se alterna con humor.
ORDEN = [(12, 'Tipos con humedad', 'Humor'), (13, 'La canilla', 'Curiosidad #1'), (6, 'Eso aguanta', 'Humor'), (14, 'Inodoro de la reina', 'Curiosidad #2'),
         (9, 'El vecino', 'Humor'), (15, 'El remolino', 'Curiosidad #3'), (10, 'Documental', 'Humor'), (20, 'La culpa es del gato', 'Curiosidad #4'),
         (16, 'Humedad que sube', 'Curiosidad #5'), (18, 'Una gota por segundo', 'Curiosidad #6')]
VIDEO = {6: 'reel/r06-eso-aguanta-final', 9: 'reel/r09-vecino-final', 10: 'reel/r10-documental-final', 12: 'reel/r12-humedad-final', 13: 'reel/r13-canilla-final',
         14: 'reel/r14-inodoro-final', 15: 'reel/r15-remolino-final', 16: 'hf/videos/r16-humedad', 18: 'hf/videos/r18-gota', 20: 'hf/videos/r20-gato'}
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
C, w, h, g, th = 5, 324, 576, 26, 92
im = Image.new('RGB', (C * (w + g) + g, 2 * (h + th + g) + g), '#04141C'); d = ImageDraw.Draw(im); T = []
for i, (n, nom, tipo) in enumerate(ORDEN):
    b = 'hf' if n > 15 else 'reel'; x = g + (i % C) * (w + g); y = g + (i // C) * (h + th + g)
    im.paste(Image.open(f'{b}/portadas/portada-reel-{n}.png').convert('RGB').resize((w, h), Image.LANCZOS), (x, y))
    t = str(i + 1); q = d.textlength(t, font=F(68)); d.rounded_rectangle([x, y + h - 88, x + q + 38, y + h], 18, fill='#FFD93B'); d.text((x + 19, y + h - 44), t, font=F(68), fill='#1C2233', anchor='lm')
    d.text((x + w / 2, y + h + 30), nom, font=F(23), fill='#EEF3F1', anchor='mm'); d.text((x + w / 2, y + h + 63), tipo, font=F(19), fill='#5FD0C1', anchor='mm')
    s = open(f'{"hf/textos" if n > 15 else "reel"}/r{n:02d}-descripcion.txt').read(); D = re.findall(r'COPIÁ DESDE ACÁ -+\n(.*?)\n-+ HASTA ACÁ', s, re.S); assert len(D) == 2, n
    T.append(f'{"=" * 60}\n{i + 1}. {nom.upper()} · {tipo}\nVideo: {VIDEO[n]}.mp4 · Portada: {b}/portadas/portada-reel-{n}.png\n{"=" * 60}\n\n--- DESCRIPCIÓN ---\n{D[0]}\n\n--- COMENTARIO PARA FIJAR ---\n{D[1]}\n')
im.save('entrega/reels-orden-de-subida.png'); open('entrega/reels-orden-de-subida.txt', 'w').write('\n\n'.join(T)); print(im.size, len(T))
