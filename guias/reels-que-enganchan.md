# Reels que enganchan: la lógica (aprendida de la plantilla «Curiosidades Animadas»)

La plantilla está instalada fuera del repo, en `/home/user/curiosidades-animadas` (su licencia no permite redistribuirla:
no se copia al repo). Acá va **la lógica**, que es lo que sirve para los reels de clientes. El diseño de cada cliente
sigue siendo el suyo.

## Las 12 reglas

1. **Gancho en la primera frase.** Un dato que sorprende o un problema que el que mira tiene, sin introducción:
   «En la Inglaterra de 1900 casi nadie tenía despertador». Nada de logo ni presentación al principio.
2. **Frases cortas y con ritmo.** Una idea por frase. Onomatopeyas cuando hay acción («Toc, toc, toc»).
3. **Un giro antes del final** («Pero había un problema») y **cierre con pregunta abierta** («¿Y a él? ¿Quién le
   despertaba?»): deja la duda y hace que lo vuelvan a ver o comenten.
4. **20–30 segundos.** La voz va un **10 % más rápida** (ffmpeg `atempo=1.1`, sin cambiar el tono): ritmo de short.
5. **Todo atado a palabras, no a segundos.** La voz se transcribe palabra por palabra (Whisper, con el guion como
   pista) y cada cosa se ancla a una palabra: los planos, los sonidos y los subtítulos. Si cambia la voz, todo se
   re-sincroniza solo.
6. **Un plano nuevo cada 2–3 s.** El corte entra 2 cuadros antes de la palabra que lo nombra (7 planos en 19 s).
7. **Transiciones rápidas.** «Barrido»: desenfoque lateral fuerte en 10 cuadros, el plano nuevo aparece en el pico
   del desenfoque, con un *whoosh*. «Fundido»: 10 cuadros. Nunca fundidos largos.
8. **Acercón de golpe.** En cada plano de más de 2,2 s, un zoom instantáneo del 10 % en la palabra más cercana a la
   mitad del plano (crece desde arriba de los subtítulos). Rompe la monotonía sin cortar.
9. **La cámara nunca está quieta.** Empuje lento y continuo en cada plano (zoom 1,04 → 1,34) más paralaje. Y el
   ambiente vivo: partículas, niebla, luces que titilan, personajes que respiran y parpadean.
10. **Subtítulos de 1–2 palabras**, enormes (Montserrat 900, 76 px, blanco con contorno negro de 11 px y sombra), que
    cambian con cada palabra, en el tercio de abajo (y ≈ 1290 de 1920). Las palabras de 1–2 letras van con la siguiente.
11. **Sonidos anclados a palabras.** Un efecto en cada palabra que se puede «oír» (toc, monedas, pop en la pregunta
    final) más un *whoosh* en cada barrido.
12. **Música baja debajo de la voz, y sube (×4) cuando la voz termina**, para el cierre. Mezcla final a −14 LUFS.

## Cómo aplicarlo a los reels de clientes (Catoira y los que vengan)

- **Guion:** gancho con el problema del que mira («Si tu pileta hace esto, tu grasera está por taparse»), frases
  cortas, un giro y cierre con pregunta o con el CTA. Pasarlo por la regla 4 (voz ×1,1).
- **Sincronía por palabra:** `faster-whisper` ya está instalado en la plantilla (`.venv`, modelo `small`); con eso
  `sonido.py` puede anclar cada escena y cada efecto a una palabra, en vez de a las pausas entre frases.
- **Ritmo visual:** partir cada escena larga en 2 planos o meter un acercón de golpe en la palabra clave; cada
  cambio de escena con barrido + whoosh.
- **Subtítulos de 1–2 palabras** además de los titulares (mucha gente mira sin sonido), sin tapar la ilustración.
- **Efectos en las palabras clave** (gota en «lento», burbujas en «gorgotea», tilde en «limpieza»).
- **Música:** lo decide Guille por reel (en el reel 01 de Catoira pidió sin música).

## Cómo usar la plantilla en sí (sus 5 ideas)

```
cd /home/user/curiosidades-animadas
HF_HUB_DISABLE_XET=1 ./curiosidades voz N     # toma el MP3 más nuevo de «Pon aquí tu voz»
./curiosidades montar N                       # el short queda en «Vídeos listos» con su .txt
```
Instalada a mano para Linux (el instalador es de Mac/Windows): `npm ci`, Python en `.venv` con
`instalar/requirements.txt`, `remotion.config.ts` apuntando al Chromium de `/opt/pw-browsers` y el atajo
`./curiosidades`. La red del entorno permite Hugging Face (modelo Whisper) y `yss.ale-ferr.com`.
La música de la plantilla es CC BY 4.0: el crédito va en la descripción (lo pone el `.txt`).
