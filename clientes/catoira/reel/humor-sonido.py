"""Sonido de los reels de humor r07, r08 y r09: voces reales de ElevenLabs (una toma por personaje, audio/r0X-voz-*.mp3)
y el maullido (audio/sfx/miau.mp3); música y efectos sintetizados acá más pop y whoosh del banco. Sin derechos de terceros.
Los diálogos siguen también en globos, así se entiende sin sonido. Imprime las ventanas de boca para boca(t, …) de cada HTML.
Uso (Windows): python humor-sonido.py r07-yerba|r08-cinco-minutos|r09-vecino [--solo-audio]  ->  <nombre>-final.mp4 (-14 LUFS)"""
import numpy as np, subprocess, sys, os, json, re, wave
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NOM=sys.argv[1]; R=NOM[:3]; SR=48000; DUR={'r07':22,'r08':22.4,'r09':22.6}[R]; N=int(SR*DUR); rng=np.random.default_rng(int(R[1:]))
bus={k:np.zeros((N,2)) for k in('mus','fx','voz')}
def pon(b,t,x,g=1.,pan=0.):
    i=int(t*SR)
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n<=0:return
    a=(pan+1)*np.pi/4; bus[b][i:i+n,0]+=x[:n]*g*np.cos(a)*1.414; bus[b][i:i+n,1]+=x[:n]*g*np.sin(a)*1.414
tt=lambda d:np.arange(int(d*SR))/SR
def banda(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/np.sqrt(1+(lo/np.maximum(f,1))**6)/np.sqrt(1+(f/hi)**6); return np.fft.irfft(X,len(x))
norm=lambda x:x/np.abs(x).max()
ruido=lambda d,lo,hi:banda(rng.normal(size=int(d*SR)),lo,hi)
def cargar(f): return norm(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'audio/sfx/{f}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float))
hz=lambda m:440*2**((m-69)/12)
# --- instrumentos
cache={}
def P(m,d=.7):
    if m not in cache:
        p=SR/hz(m); n=int(d*SR); L=int(p); b=banda(rng.uniform(-1,1,4096),60,4000); y=np.zeros(n+1); y[:L+1]=b[:L+1]; fr=p-L
        for i in range(L+1,n): y[i]=.989*(.5*((1-fr)*y[i-L]+fr*y[i-L-1])+.5*((1-fr)*y[i-L+1]+fr*y[i-L]))
        y=y[:n]*np.exp(-tt(d)[:n]*4.5); k=int(.03*SR); y[-k:]*=np.linspace(1,0,k); cache[m]=norm(y)
    return cache[m]
def tuba(m,d=.26): t=tt(d); return norm(sum(np.sin(2*np.pi*hz(m)*h*t)*a for h,a in((1,1),(2,.6),(3,.35),(4,.15)))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.07))
def clari(m,d,vib=0.): # clarinete
    t=tt(d); ph=2*np.pi*np.cumsum(hz(m)*(1+vib*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.15)))/SR; return norm(sum(np.sin(h*ph)*a for h,a in((1,1),(3,.45),(5,.2),(7,.08)))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05))
def silbido(m0,m1,d): # silbido con portamento
    t=tt(d); f=hz(m0+(m1-m0)*np.minimum(1,t/.07))*(1+.012*np.sin(2*np.pi*6*t)*np.minimum(1,t/.2)); return norm((np.sin(2*np.pi*np.cumsum(f)/SR)+.05*ruido(d,1500,5000)[:len(t)])*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.05))
chas=lambda d=.04:ruido(d,5000,14000)*np.exp(-tt(d)*90)
def acorde(t,ms,g=.45,b=36):
    for m in ms: pon('mus',t,P(m),g)
    pon('mus',t,tuba(b,.5),.5)
# --- efectos
pop,who=cargar('pop'),cargar('whoosh')
def pops(*ts):
    for t in ts: pon('fx',t-int(np.argmax(np.abs(pop)))/SR+.03,pop,.32)
def gota(a=1500,b=620,d=.13): t=tt(d); f=b+(a-b)*np.minimum(1,t/d)**1.5; return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*26)*np.minimum(1,t/.002))
def gotas(a,b,per,fase,g,f=(1300,560)):
    t=per*.45+min(.378,.4*per)-fase
    while t<b:
        if t>=a: pon('fx',t,gota(f[0]+rng.uniform(-150,150),f[1]),g,rng.uniform(-.4,.1))
        t+=per
def mirada(*ts): # el gato mira a cámara
    for t in ts: pon('fx',t+.1,P(91),.3,-.3); pon('fx',t+.2,P(90),.3,-.3)
def clang(g=1): t=tt(.7); return norm(sum(np.sin(2*np.pi*f*g*t)*np.exp(-t*k) for f,k in((523,6),(1370,8),(2210,11),(3480,15))))
def golpe(d=.6,f=70): t=tt(d); return norm(np.sin(2*np.pi*np.cumsum(f*(1+2*np.exp(-t*30)))/SR)*np.exp(-t*8)+.5*ruido(d,100,2500)[:len(t)]/3*np.exp(-t*12))
def cama(a,b,g,lo,hi): t=tt(b-a); pon('fx',a,norm(ruido(b-a,lo,hi))[:len(t)]*np.minimum(1,t/.08)*np.minimum(1,(b-a-t)/.12),g)
def barrido(*ts):
    for t in ts: s=tt(.22); pon('fx',t-.02,ruido(.22,700,6000)[:len(s)]*np.sin(np.pi*s/.22)**2,.16,-.4)
def tictac(a,b,per=.5):
    k=0
    while a+k*per<b: s=tt(.03); pon('fx',a+k*per,norm(np.sin(2*np.pi*(2300 if k%2 else 1800)*s)*np.exp(-s*220)),.2,-.5); k+=1
def cuac(f=900,d=.16): t=tt(d); ph=2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/d)))/SR; return norm((np.sin(ph)+.6*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(np.pi*t/d)**.5)
def subida(t,pato=1): # sube el líquido, entran los textos del cierre
    pon('fx',t+.05,who,.55); s=tt(1.3); pon('fx',t,norm(ruido(1.3,80,1400)[:len(s)]*np.sin(np.pi*s/1.3)**1.5),.55)
    for _ in range(26): f=rng.uniform(250,700); pon('fx',t+.4+rng.uniform(0,1.4),gota(f*2,f,.09),.17,rng.uniform(-.7,.7))
def fin(t0,pato=1):
    pops(t0+.1,t0+.22,t0+.34,t0+.85)
    if pato: pon('fx',t0+1.6,cuac(),.24,-.2); pon('fx',t0+1.8,cuac(1050,.2),.24,-.2)

if R=='r07': # detective: bajo caminante en la menor, clarinete y chasquido
    B=.3; BA=[45,48,52,51,50,53,57,56]; ME={0:69,3:72,4:71,6:68,8:69,11:76,12:75,14:71}
    def tema(a,b,capas):
        k=0
        while a+k*B<b-.15:
            t=a+k*B
            if k%2==0: pon('mus',t,P(BA[k//2%8]),.6); pon('mus',t,tuba(BA[k//2%8]-12,.22),.22)
            if k%4==2: pon('mus',t,chas(.07),.3,.3); 
            if capas and k%16 in ME: pon('mus',t+(.04 if k%2 else 0),clari(ME[k%16],.34,.006),.2,-.25)
            if capas>1 and k%4==3: [pon('mus',t,P(q),.22,.35) for q in(64,69)]
            k+=1
    tema(0,3.1,0); tema(3.1,12.55,2)
    acorde(3.55,(57,60,64,69),.4,33); barrido(3.1)
    for k in range(4): pops(3.22+.12*k)
    for t in(5.3,7.7,10.2,12.6): pon('fx',t,who,.3)
    pops(5.62,8.07,11.52,12.87,15.87); mirada(10.6)
    gotas(0,3.0,1.1,.3,.5,(900,300))
    for k in range(9): f=rng.uniform(140,260); pon('fx',.4+k*.3+rng.uniform(0,.1),gota(f*1.8,f,.16),.3) # burbujeo de la pileta
    # silencio incómodo, todos lo miran; redoble bajito y la mentira
    pon('fx',13.97,P(84),.35); pon('fx',14.05,P(83),.35)
    for k in range(16): pon('mus',14.4+k*.09,tuba(33,.08),.10+.012*k)
    for t in(14.75,15.15,15.6,16.2,16.8): pon('fx',t,gota(2600,1700,.05),.16,.2)
    for k,m in enumerate((64,63,62,61)): pon('mus',16.9+k*.17,clari(m,.17 if k<3 else .4,.02 if k==3 else 0),.32)
    subida(17.55); fin(18.6); tema(18.6,21.2,2); acorde(21.2,(57,60,64,69,81),.4,33)
elif R=='r08': # polca apurada que sube un tono por escena
    C=[0,3.3,6.5,9.7,13.1]; B=.2; ME=[76,None,79,76,72,None,67,None,74,76,77,74,71,None,67,None]; BA=[48,55,52,55,50,55,47,55]
    def tema(a,b,tr,capas):
        k=0
        while a+k*B<b-.12:
            t=a+k*B; m=ME[k%16]
            if m: pon('mus',t,P(m+tr),.5,.25)
            if m and capas>1: pon('mus',t,clari(m+tr,.16),.12,-.3)
            if k%2==0: pon('mus',t,tuba(BA[k//2%8]+tr-12,.18),.3)
            else: [pon('mus',t,P(q+tr),.18,-.3) for q in(64,67)]
            if capas>0 and k%2: pon('mus',t,chas(),.1,.4)
            k+=1
    tema(0,3.3,0,0); tema(3.3,6.5,2,1); tema(6.5,9.7,4,2)
    # la noche: la misma melodía, lenta y con sueño
    for k,m in enumerate((76,79,76,72,67,74)): pon('mus',9.9+k*.5,clari(m-12,.46,.01),.2); pon('mus',9.9+k*.5,tuba(BA[k%8]-12,.3),.22)
    tictac(0,3.2); gotas(0,3.2,1,.5,.42)
    for c in C[1:4]:
        for k in range(14): s=tt(.03); pon('fx',c+k*.05,norm(np.sin(2*np.pi*(1500+k*60)*s)*np.exp(-s*200)),.2,-.5) # el reloj corre
    barrido(*C[1:]); pops(.05,4.22,7.52,10.62,16.12); mirada(2.2,5.6,9.0,12.3,15.0)
    for k in range(8): pon('fx',3.6+k*.07,clang(rng.uniform(1.4,2.6))[:int(.25*SR)]*np.linspace(1,0,int(.25*SR)),.13,rng.uniform(-.6,.2))
    pon('fx',6.6,golpe(.7,60),.75); s=tt(.8); pon('fx',6.65,norm(ruido(.8,200,3500)[:len(s)]*np.exp(-s*5)),.3)
    for k in range(9): pon('fx',7.0+k*.07,golpe(.12,rng.uniform(150,320)),.16,rng.uniform(-.6,.3))
    pon('fx',10.0,clang(2.2),.2,-.2)
    # abre la canilla: chirrido, foquito, y el agua por la lámpara
    s=tt(.24); pon('fx',13.68,norm(np.sin(2*np.pi*np.cumsum(1300+900*s/.24+120*np.sin(2*np.pi*40*s))/SR)*np.sin(np.pi*s/.24)),.22,-.3)
    [pon('fx',13.92+.05*k,P(m),.35,-.3) for k,m in enumerate((84,88,91))]
    cama(14.15,16.3,.34,400,9000); cama(16.1,17.9,.15,400,9000) # el agua baja para que se oiga "Anda."
    for k in range(4): pon('mus',15.25+k*.2,tuba((43,42,41,36)[k],.18 if k<3 else .5),.3)
    subida(17.4); pon('fx',17.42,clang(),.25); fin(18.5,0); tema(18.6,21.6,0,2); acorde(21.6,(60,64,67,72,84))
else: # vals de ducha: el vecino silba y cada día se pone más insistente
    B=.24; VA=[(48,(64,67)),(43,(62,67)),(45,(60,64)),(43,(59,65))]; SI=[(0,76,2),(2,79,1),(3,77,2),(5,74,1),(6,72,2),(8,76,1),(9,74,3)]
    def vals(a,b,tr,sil,fondo=1.):
        k=0
        while a+k*B<b-.12:
            t=a+k*B; ba,ac=VA[k//3%4]
            if k%3==0: pon('mus',t,tuba(ba+tr-12,.24),.3*fondo)
            else: [pon('mus',t,P(q+tr),.24*fondo,-.3) for q in ac]
            k+=1
        prev=72; n=0
        while a+n*12*B<b:
            for q,m,l in SI:
                t=a+(n*12+q)*B; d=min(l*B*.95,b-t)
                if d>.08: pon('mus',t,silbido(prev+tr,m+tr,d),sil,-.2); prev=m
            n+=1
    vals(0,3.5,0,.2); vals(3.5,7,1,.24); vals(7,10.6,2,.28); vals(10.6,12.3,4,.34)
    cama(0,12.35,.07,1200,9000); barrido(3.5,7,10.6); pops(1.47,4.47,8.07,16.07); mirada(2.5,6.0,9.5,11.3,14.6)
    gotas(3.6,6.95,.62,0,.45,(1700,850))
    for k,p in enumerate((.4,.47,.54,.61,.68)): gotas(7.05,10.5,p,k*.13,.2,(1500+k*90,700))
    for k in range(6): gotas(10.6,12.3,.3+.04*k,k*.11,.15,(1500,650))
    for t in(8.9,10.9,11.35,11.6,11.8,11.95,12.1,12.2): s=tt(.09); pon('fx',t,norm(ruido(.09,300,3500)[:len(s)]*np.exp(-s*50)),.4,-.2) # cruje la losa
    s=tt(.36); pon('fx',12.35,silbido(96,60,.36)*np.linspace(1,.6,len(s)),.3)
    pon('fx',12.35,golpe(.5,90),.5); pon('fx',12.71,golpe(1.1,48),1.); s=tt(1.4); pon('fx',12.71,norm(ruido(1.4,80,3000)[:len(s)]*np.exp(-s*3.6)),.55); pon('fx',12.74,clang(.7),.35)
    for k in range(12): pon('fx',12.95+rng.uniform(0,1.1),golpe(.1,rng.uniform(160,420)),.15,rng.uniform(-.7,.7))
    gotas(13.8,16.9,.9,0,.35)                           # silencio incómodo
    [pon('mus',16.98+.0*k,tuba(m,.14),.2) for k,m in enumerate((36,43))]
    subida(17.1); fin(18.25); vals(18.3,21.7,0,.2); acorde(21.75,(60,64,67,72,84))
# --- voces reales (ElevenLabs, eleven_v4, 29/12): cada frase va en su lugar, x1,1 como en el 06
# (archivo, desde, hasta en la toma original, cuándo entra en el reel, ganancia, semitonos: 0 = igual, None = sin acelerar)
# Bigote: Claudiio Antoci (hVXoK5zuQfMOQB7NrIFY). Abuela: Gladys (eTpsK4oNOlqbgrysCAFj). Nene: Delfina (1109HrZokF5kFYLOwVM4),
# subida 4 semitonos para que suene a nene. Gato: efecto de sonido (eleven_text_to_sound_v3).
VOCES={'r07':[('r07-voz-abuela',0,1.2,5.75,1,0),('r07-voz-nene',.06,1.45,8.2,1,4),('sfx/miau',.18,1.2,11.45,.75,None),
              ('r07-voz-bigote',.40,1.42,12.95,1,0),('r07-voz-bigote',2.94,3.95,15.95,1,0)],
       'r08':[('r08-voz-bigote',0,1.45,.45,1,0),('r08-voz-bigote',2.38,4.05,4.3,1,0),('r08-voz-bigote',4.85,6.72,7.6,1,0),
              ('r08-voz-bigote',7.38,9.36,10.7,1,0),('r08-voz-bigote',10.05,10.85,16.2,1,0)],
       'r09':[('r09-voz-abuela',.04,1.22,1.6,1,0),('r09-voz-abuela',2.55,4.95,4.6,1,0),('r09-voz-abuela',5.7,7.0,8.2,1.15,0),
              ('r09-voz-bigote',.05,1.1,16.15,1,0)]}
def toma(f,st):
    if st is None: af='anull'
    elif st==0: af='atempo=1.1,highpass=f=70'
    else: r=2**(st/12); af=f'aresample={SR},asetrate={SR*r:.0f},aresample={SR},atempo={1.1/r:.4f},highpass=f=90'
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'audio/{f}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
FRASES=[]
for f,a,b,t0,g,st in VOCES[R]:
    k=1 if st is None else 1.1; y=toma(f,st)[int(a/k*SR):int(b/k*SR)].copy(); q=int(.012*SR); y[:q]*=np.linspace(0,1,q); y[-3*q:]*=np.linspace(1,0,3*q)
    y*=.17/np.sqrt((y[np.abs(y)>.02]**2).mean())*g; pon('voz',t0,y,1.)
    h=int(.01*SR); e=np.array([np.sqrt((y[i:i+h]**2).mean()) for i in range(0,len(y)-h,h)]); on=20*np.log10(e/e.max()+1e-9)>-30; v=[]; i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+12].any(): j+=1
            if j-i>=8: v.append([round(t0+i*.01,2),round(t0+j*.01,2)])
            i=j
        else: i+=1
    FRASES.append((f,t0,t0+len(y)/SR)); print('boca',f.split('-')[-1],v)
# --- mezcla: la música (y un poco los efectos) bajan solos cuando hablan
env=np.abs(bus['voz']).max(1); q=int(.2*SR); env=np.convolve(env,np.ones(q)/q,'same'); duck=1-.82*np.clip(env/.05,0,1); duckfx=1-.65*np.clip(env/.05,0,1)
resto=bus['mus']*.62*duck[:,None]+bus['fx']*.9*duckfx[:,None]
def bnd(x): return banda(x.mean(1),1000,4000)
for f,a,b in FRASES:
    i,j=int(a*SR),int(b*SR); vv,rr=bnd(bus['voz'][i:j]*1.7),bnd(resto[i:j])
    print(f'voz/resto 1-4 kHz {f} {a:.2f}s: {20*np.log10(np.sqrt((vv**2).mean())/max(np.sqrt((rr**2).mean()),1e-9)):.1f} dB')
m=resto+bus['voz']*1.7; m=m/np.abs(m).max()*.9; f=int(.08*SR); m[-f:]*=np.linspace(1,0,f)[:,None]; os.makedirs('.video-out',exist_ok=True); W=f'.video-out/{R}-mezcla.wav'
with wave.open(W,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes())
AC='acompressor=threshold=-22dB:ratio=3:attack=4:release=120,alimiter=limit=0.6:level=false,loudnorm=I=-14:TP=-1.5:LRA=11'
r=subprocess.run(['ffmpeg','-hide_banner','-i',W,'-af',AC+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(re.search(r'\{[^{}]*\}\s*$',r[:r.rindex('}')+1]).group())
subprocess.run(['ffmpeg','-v','error','-y','-i',W,'-af',AC+f":measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},aresample=48000",f'audio/{R}-sonido.wav'],check=True)
print('ok',R,'entrada',j['input_i'],j['input_tp'])
if '--solo-audio' not in sys.argv:
    subprocess.run(['ffmpeg','-v','error','-y','-i',NOM+'.mp4','-i',f'audio/{R}-sonido.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',NOM+'-final.mp4'],check=True); print('ok',NOM+'-final.mp4')
