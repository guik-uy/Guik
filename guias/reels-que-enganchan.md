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

## Reglas que suman las skills instaladas (30/12)

Sacadas de `hyperframes` (`references/types/vertical.md`, `motion.md`, `captions.md`, `types/explainer.md`) y de
`motion-design`. Se aplicaron en los reels 13–15 de Catoira (motor `clientes/catoira/reel/curio.js`).

- **Cuadro 0 = gancho.** Nunca arranca en negro ni con un fundido: el primer cuadro ya muestra el problema.
- **Zona segura del celular:** el texto va entre y 288 y y 1248 y entre x 120 y x 960; abajo de y 1248 lo tapan
  la descripción y los botones de Instagram.
- **Subtítulos de 1–3 palabras** que cortan en las pausas de 150 ms o más; las palabras clave en otro color.
- **Transiciones con motivo, 3–5 tipos por video:** barrido (0,2 s con desenfoque horizontal), iris (de un objeto
  al plano nuevo), corte con asentado (el plano nuevo entra un 7 % más grande y se acomoda) y barrido vertical.
- **Entradas que desaceleran con un rebote chico** (10–20 %) y **salidas más cortas** que las entradas (40–50 %).
- **El título que ya llegó queda quieto** (sin latir ni respirar); lo que se mueve es el fondo y la cámara.
- **Silencio antes del remate:** la música se corta 0,15–0,5 s y vuelve con el golpe.
- **Tres capas de movimiento:** principal (lo que cuenta la historia), secundaria (etiquetas, flechas) y ambiente
  (rayos que giran, vapor, moscas).
- **Cierre en una sola idea** y con una acción: votar en comentarios ("Comentá") y seguir la cuenta.
