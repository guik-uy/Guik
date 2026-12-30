"""Reels de curiosidades r13-r15: arma la voz del narrador (Rafi, ElevenLabs eleven_v4, una toma por reel).
Corta la toma en frases donde hay silencio, achica las pausas y la pasa a x1,1 (regla 4 de guias/reels-que-enganchan.md).
Las palabras y sus tiempos son los que devolvió ElevenLabs con la toma (los números van juntos: "1937").
Escribe audio/rNN-voz.json (frases para humor-sonido.py) y rNN-palabras.js (palabras en tiempo del reel, para los subtítulos).
Uso: python3 curiosidades-voz.py r13|r14|r15"""
import numpy as np, subprocess, sys, os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R=sys.argv[1]; SR=16000; K=1.1; T0=.12
W={'r13':"""Este 0 .24|hombre .32 .56|se .64 .72|quemó .8 1.04|las 1.12 1.2|manos... 1.28 2.24|y 2.28 2.32|por 2.4 2.56|eso 2.72 2.88|tu 3.04 3.12|canilla 3.2 3.52|tiene 3.56 3.84|una 3.92 4.16|sola 4.32 4.56|palanca. 4.64 5.56|Año 6 6.24|1937, 6.4 8.24|Estados 8.36 8.72|Unidos. 8.8 9.28|Al 9.68 9.84|Moen 9.92 10.24|abre 10.4 10.56|una 10.64 10.72|canilla 10.8 11.2|de 11.28 11.36|dos 11.44 11.6|llaves: 11.68 12.48|una 12.6 12.72|fría 12.8 13.12|y 13.36 13.44|una 13.52 13.6|caliente. 13.68 14.24|¡Y 14.48 14.56|le 14.64 14.8|sale 14.88 15.04|un 15.12 15.28|chorro 15.4 15.68|de 15.72 15.76|agua 15.84 16|que 16.08 16.32|pela! 16.36 16.88|¡Ay! 17.2 17.92|Ahí 18.24 18.48|se 18.56 18.64|le 18.68 18.72|prendió 18.8 19.04|la 19.08 19.12|lamparita: 19.2 20.16|¿y 20.2 20.32|si 20.4 20.48|una 20.6 20.72|sola 20.88 21.12|palanca 21.2 21.68|mezclara 21.8 22.24|las 22.32 22.4|dos? 22.56 22.8|Pero 23.2 23.36|tardó 23.44 23.92|diez 24 24.32|años: 24.48 25.12|la 25.2 25.24|primera 25.28 25.68|recién 25.84 26.24|se 26.32 26.4|vendió 26.48 26.72|en 26.8 26.88|1947. 26.96 28.88|Hoy 28.92 29.2|está 29.32 29.48|en 29.52 29.6|millones 29.68 30.16|de 30.2 30.24|cocinas 30.32 30.72|y 30.8 30.84|baños. 30.88 31.52|¿Y 31.68 31.76|en 31.8 31.84|tu 31.92 32|casa? 32.04 32.6|¿Una 32.8 33.04|palanca... 33.12 34|o 34.08 34.12|dos 34.16 34.32|llaves? 34.4 35.12""",
'r14':"""El 0 .16|primer .32 .48|inodoro .56 1.04|se 1.12 1.2|lo 1.24 1.28|hicieron 1.36 1.68|a 1.72 1.76|una 1.84 2|reina... 2.08 2.96|y 3 3.04|tenía 3.12 3.36|un 3.44 3.52|problema 3.6 4.16|asqueroso. 4.32 5.2|Inglaterra, 5.76 6.72|año 6.8 7.04|1596. 7.2 9.2|John 9.32 9.44|Harington 9.52 10.08|le 10.24 10.32|instala 10.44 10.72|a 10.76 10.8|la 10.88 10.96|reina 11.04 11.28|Isabel 11.36 11.84|un 11.92 12|inodoro 12.08 12.56|con 12.64 12.72|descarga 12.84 13.2|de 13.24 13.28|agua. 13.36 14|Pero 14.053 14.16|el 14.2 14.24|olor 14.32 14.56|de 14.6 14.64|la 14.72 14.8|cloaca 14.88 15.36|volvía 15.44 16|para 16.08 16.24|arriba. 16.28 16.72|Casi 17.04 17.36|180 17.44 18.16|años 18.24 18.48|después, 18.6 19.2|Alexander 19.28 19.76|Cumming 19.84 20.32|le 20.4 20.48|agrega 20.52 20.8|una 20.88 20.96|curva 21.12 21.44|al 21.52 21.6|caño. 21.68 22.24|Esa 22.32 22.48|curva 22.64 22.96|guarda 23.12 23.44|siempre 23.6 24|un 24.08 24.16|poquito 24.2 24.48|de 24.56 24.64|agua... 24.72 25.36|y 25.4 25.44|esa 25.52 25.76|agua 25.84 26.16|tapa 26.4 26.64|el 26.68 26.72|olor. 26.8 27.36|Por 27.44 27.52|eso, 27.68 28|si 28.08 28.16|una 28.24 28.32|rejilla 28.4 28.8|que 28.88 28.96|no 29.04 29.12|usás 29.2 29.6|empieza 29.68 30.08|a 30.12 30.16|oler, 30.32 30.72|capaz 30.8 31.12|que 31.16 31.2|esa 31.32 31.44|agua 31.56 31.68|se 31.76 31.84|secó. 31.96 32.24|¿Vos 32.56 32.72|sabías 32.8 33.2|para 33.28 33.36|qué 33.52 33.6|era 33.68 33.84|la 33.88 33.92|curva? 34.08 34.72""",
'r15':"""En 0 .16|Uruguay, .24 .88|el .96 1.04|agua 1.16 1.28|de 1.32 1.36|la 1.44 1.52|pileta 1.6 2|gira 2.16 2.4|al 2.48 2.56|revés 2.64 3.04|que 3.08 3.12|en 3.16 3.2|Europa. 3.28 3.76|¿Verdad 4.08 4.56|o 4.8 4.88|mito? 4.96 5.36|La 5.92 6|culpa 6.08 6.4|sería 6.48 6.8|de 6.84 6.88|la 6.96 7|rotación 7.04 7.52|de 7.6 7.64|la 7.68 7.76|Tierra. 7.84 8.48|Y 8.56 8.64|algo 8.76 8.88|de 8.92 8.96|razón 9.04 9.36|hay: 9.48 9.92|por 10 10.08|eso 10.16 10.4|los 10.48 10.56|huracanes 10.64 11.12|giran 11.2 11.44|para 11.52 11.68|un 11.76 11.84|lado 11.92 12.16|en 12.2 12.24|el 12.28 12.32|norte... 12.4 13.12|y 13.16 13.2|para 13.28 13.44|el 13.48 13.52|otro 13.6 13.92|en 14.08 14.16|el 14.24 14.32|sur. 14.4 14.72|Pero 15.04 15.12|en 15.2 15.28|una 15.36 15.44|pileta, 15.52 16.16|esa 16.28 16.4|fuerza 16.48 16.8|es 16.88 16.96|tan 17.04 17.28|chiquita 17.36 17.84|que 18.08 18.16|ni 18.32 18.4|se 18.48 18.64|nota. 18.8 19.36|El 19.4 19.44|que 19.52 19.6|manda 19.68 20.08|es 20.16 20.32|la 20.36 20.4|forma 20.56 20.88|de 20.96 21|la 21.04 21.12|pileta... 21.24 21.92|y 21.96 22|cómo 22.16 22.48|cae 22.56 22.72|el 22.8 22.88|agua. 23.04 23.52|Así 23.6 23.76|que 23.84 24|es 24.16 24.4|mito: 24.48 25.12|acá 25.24 25.52|y 25.68 25.72|en 25.76 25.84|Europa, 25.92 26.48|puede 26.52 26.72|girar 26.8 27.04|para 27.2 27.36|cualquier 27.44 27.92|lado. 28 28.4|¿Vos 28.72 28.88|te 28.96 29.04|lo 29.08 29.12|creías? 29.24 30"""}[R]
pal=[(w.split()[0],float(w.split()[1]),float(w.split()[2])) for w in W.split('|')]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'audio/{R}-voz-narrador.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
h=SR//100; e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); db=20*np.log10(e/e.max()+1e-9)
cal=db<-48
# silencios de 150 ms o más (en centésimas)
sil=[];i=0
while i<len(cal):
    if cal[i]:
        j=i
        while j<len(cal) and cal[j]: j+=1
        if j-i>=15 or i==0 or j==len(cal): sil.append((i/100,j/100))
        i=j
    else: i+=1
# frases: entre silencios; cada una arranca 30 ms antes de la voz y termina 60 ms después
fr=[];
for (a0,a1),(b0,b1) in zip(sil[:-1],sil[1:]): fr.append([max(0,a1-.03),b0+.06])
if sil[0][0]>0: fr.insert(0,[0,sil[0][0]+.06])
# pausa después de cada frase según cómo termina la última palabra que cae adentro
# cada palabra va en la última frase que arrancó antes de ella (ElevenLabs marca algunas un poco antes de que suenen)
dueña=lambda s:max(i for i,(a,b) in enumerate(fr) if a<=s+.12 or i==0)
def ultima(i):
    ws=[w for w in pal if dueña(w[1])==i]; return ws[-1][0] if ws else ''
def pausa(w):
    if w.endswith('...'): return .26
    if w.endswith(('.','?','!')): return .2
    if w.endswith((':',',')): return .13
    return .06
t=T0; seg=[]; out=[]
for i,(a,b) in enumerate(fr):
    seg.append([f'{R}-voz-narrador',round(a,3),round(b,3),round(t,3),1,0]); d=(b-a)/K
    for w,s,f in pal:
        if dueña(s)==i: out.append([round(t+max(0,s-a)/K,3),round(min(t+(f-a)/K,t+d-.04),3),w])
    t+=d+pausa(ultima(i))
fin=out[-1][1]
json.dump(seg,open(f'audio/{R}-voz.json','w'))
open(f'{R}-palabras.js','w').write(f'// generado por curiosidades-voz.py: [desde, hasta, palabra] en segundos del reel\nconst PAL={json.dumps(out,ensure_ascii=False)};\nconst VOZ_FIN={fin};\n')
print(f'{R}: {len(fr)} frases, {len(out)} palabras de {len(pal)}, la voz termina en {fin:.2f} s')
for i,(a,b) in enumerate(fr): print(f'  {a:6.2f}-{b:6.2f}  {" ".join(w for w,s,f in pal if dueña(s)==i)}')
