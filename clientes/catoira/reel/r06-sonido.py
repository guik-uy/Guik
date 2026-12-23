"""Sonido del reel 06 "Eso aguanta": voz de ElevenLabs y el resto sintetizado acá (música de pizzicato y tuba, gotas, cinta,
sorbo del mate, pato) más pop, whoosh y lluvia del banco. Sin derechos de terceros.
Uso (Windows): python r06-sonido.py [--solo-audio]  ->  r06-eso-aguanta-final.mp4 (-14 LUFS)"""
import numpy as np, subprocess, sys, os, json, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
SR=48000; DUR=22.4; N=int(SR*DUR); rng=np.random.default_rng(6)
C=[0,3.4,6.9,10,13.2,18.1]
bus={k:np.zeros((N,2)) for k in('mus','voz','fx')}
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
def cargar(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'audio/sfx/{f}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return norm(np.frombuffer(r,np.float32).astype(float))
# --- instrumentos
def pizz(m,d=.7,bri=.5):
    f=440*2**((m-69)/12); p=SR/f; n=int(d*SR); L=int(p); b=banda(rng.uniform(-1,1,4096),60,1500+bri*5000)[:L+1]; y=np.zeros(n+1); y[:L+1]=b[:L+1]; fr=p-L
    for i in range(L+1,n): y[i]=.989*(.5*((1-fr)*y[i-L]+fr*y[i-L-1])+.5*((1-fr)*y[i-L+1 if L>1 else i-1]+fr*y[i-L]))
    y=y[:n]*np.exp(-tt(d)[:n]*4.5); k=int(.03*SR); y[-k:]*=np.linspace(1,0,k); return norm(y)
def tuba(m,d=.26):
    f=440*2**((m-69)/12); t=tt(d); y=sum(np.sin(2*np.pi*f*h*t)*a for h,a in((1,1),(2,.6),(3,.35),(4,.15))); return norm(y*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.07))
cache={}
def P(m):
    if m not in cache: cache[m]=pizz(m)
    return cache[m]
B=.25 # corchea (120 bpm)
MEL=[72,None,76,79,None,76,72,None,74,None,77,81,79,77,74,71]; BAJO=[48,55,48,55,50,57,43,50]
def musica(a,b,tr,capas):
    k=0
    while a+k*B<b-.12:
        t=a+k*B; m=MEL[k%16]
        if m: pon('mus',t,P(m+tr),.5,.25)
        if m and capas>1: pon('mus',t+.012,P(m+tr+12),.22,-.35)
        if k%2==0: pon('mus',t,tuba(BAJO[k//2%8]+tr-12),.3)
        elif capas>0:
            for q in(64,67): pon('mus',t,P(q+tr),.2,-.3)
        if capas>1: pon('mus',t,banda(rng.normal(size=int(.04*SR)),5000,14000)*np.exp(-tt(.04)*90),.10,.4)
        k+=1
for i in range(4): musica(C[i],C[i+1],i,min(i,2))
# día 30: silencio incómodo; el cierre retoma con todo
musica(18.4,21.6,0,2)
for m in(60,64,67,72,84): pon('mus',21.65,P(m),.45)
pon('mus',21.65,tuba(36,.5),.5)
# --- voz real (ElevenLabs, "Claudiio Antoci", eleven_v4, una toma): cada frase va en su escena, x1,1
raw=subprocess.run(['ffmpeg','-v','error','-i','audio/r06-voz-original.mp3','-af','atempo=1.1,highpass=f=70','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
VOZ=norm(np.frombuffer(raw,np.float32).astype(float))
for t0,a,b in((.45,.0,.98),(4.65,1.08,2.38),(5.84,2.47,3.6),(8.15,3.72,5.02),(11.0,5.17,6.42),(15.7,6.5,6.95),(16.35,7.03,7.88)):
    y=VOZ[int(a/1.1*SR):int(b/1.1*SR)].copy(); k=int(.012*SR); y[:k]*=np.linspace(0,1,k); y[-3*k:]*=np.linspace(1,0,3*k)
    y*=.17/np.sqrt((y[np.abs(y)>.02]**2).mean()); pon('voz',t0,y,1.)
# --- efectos
def gota(a=1500,b=620,d=.13):
    t=tt(d); f=b+(a-b)*np.minimum(1,t/d)**1.5; return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*26)*np.minimum(1,t/.002))
def gotas(a,b,per,fase,g,cubo=False):
    t=per*.45+min(.378,.4*per)-fase
    while t<b:
        if t>=a: pon('fx',t,gota(*( (1900,900) if cubo else (1300+rng.uniform(-150,150),560))),g,-.25)
        t+=per
gotas(0,3.35,1.15,.62,.5); gotas(4.7,6.85,.8,0,.45); gotas(6.95,9.95,.42,0,.3,True); gotas(6.95,9.95,.36,.2,.24,True)
def rip(d):
    n=int(d*SR); t=tt(d); x=banda(rng.normal(size=n),1200,8500); tren=(rng.random(n)<.02).astype(float); y=x*(.35+np.convolve(tren,np.exp(-np.arange(300)/60),'same')); return norm(y*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.03)*np.linspace(.6,1,n))
for k in range(1,6): pon('fx',3.5+k*.158,rip(.11),.26,-.1)
for k in range(1,12): pon('fx',6.95+k*.071,rip(.07),.26,rng.uniform(-.4,.4))
for c in C[1:5]: pon('fx',c-.02,banda(rng.normal(size=int(.22*SR)),700,6000)*np.sin(np.pi*np.minimum(1,tt(.22)/.22))**2,.16,-.5)
pop,who,llu=cargar('pop'),cargar('whoosh'),cargar('lluvia')
for t in(4.62,8.02,10.88,15.66,16.24,18.27,18.39,18.51,19.02): pon('fx',t-int(np.argmax(np.abs(pop)))/SR+.03,pop,.32)
llu=np.tile(llu,3)
def cama(a,b,g,lo,hi):
    x=norm(banda(llu[:int((b-a)*SR)],lo,hi)); t=tt(b-a)[:len(x)]; pon('fx',a,x*np.minimum(1,t/.05)*np.minimum(1,(t[-1]-t)/.08),g)
cama(10,13.2,.3,300,9000); cama(13.2,18.2,.10,150,1100)
for t in(2.3,5.9,8.9,12.1,14.2): # el gato mira a cámara
    pon('fx',t+.1,P(91),.3,-.3); pon('fx',t+.2,P(90),.3,-.3)
s=tt(.75); y=banda(rng.normal(size=len(s)),900,4500)*(.35+.65*(np.sin(2*np.pi*(17+14*s)*s)>0))*np.sin(np.pi*s/.75)**.6; y+=.5*np.sin(2*np.pi*np.cumsum(500+500*s+200*np.sin(2*np.pi*27*s))/SR)*np.abs(y)
pon('fx',14.5,norm(y),.42)                               # sorbo largo del mate
def clang(): t=tt(.7); return norm(sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((523,6),(1370,8),(2210,11),(3480,15))))
pon('fx',17.02,clang(),.3)
pon('fx',17.25,who,.55); s=tt(1.3); pon('fx',17.2,norm(banda(rng.normal(size=len(s)),80,1400)*np.sin(np.pi*s/1.3)**1.5),.55)
for k in range(26): f=rng.uniform(250,700); pon('fx',17.6+rng.uniform(0,1.5),gota(f*2,f,.09),.17,rng.uniform(-.7,.7))
def cuac(f=900,d=.16): t=tt(d); g=f*(1+.35*np.sin(np.pi*t/d)); ph=2*np.pi*np.cumsum(g)/SR; return norm((np.sin(ph)+.6*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(np.pi*t/d)**.5)
pon('fx',15.35,cuac(),.2,-.2); pon('fx',19.75,cuac(),.24,-.4); pon('fx',19.95,cuac(1050,.2),.24,-.4)
# --- mezcla: la música baja sola cuando habla
env=np.abs(bus['voz']).max(1); k=int(.12*SR); env=np.convolve(env,np.ones(k)/k,'same'); duck=1-.68*np.clip(env/.05,0,1)
m=bus['mus']*.5*duck[:,None]+bus['voz']*1.5+bus['fx']*.9
import wave
m=m/np.abs(m).max()*.9; f=int(.08*SR); m[-f:]*=np.linspace(1,0,f)[:,None]; os.makedirs('.video-out',exist_ok=True)
with wave.open('.video-out/r06-mezcla.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes())
r=subprocess.run(['ffmpeg','-hide_banner','-i','.video-out/r06-mezcla.wav','-af','acompressor=threshold=-20dB:ratio=3:attack=4:release=90,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(re.search(r'\{[^{}]*\}\s*$',r[:r.rindex('}')+1]).group())
af=f"acompressor=threshold=-20dB:ratio=3:attack=4:release=90,loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},aresample=48000"
subprocess.run(['ffmpeg','-v','error','-y','-i','.video-out/r06-mezcla.wav','-af',af,'audio/r06-sonido.wav'],check=True)
print('voz/resto dB por frase:',[round(20*np.log10(np.sqrt((bus['voz'][int(a*SR):int(b*SR)]**2).mean())*1.5/np.sqrt(((bus['mus']*.5*duck[:,None]+bus['fx']*.9)[int(a*SR):int(b*SR)]**2).mean())),1) for a,b in((.45,1.35),(4.65,6.78),(8.15,9.15),(11,12.2),(15.72,16),(16.35,17.15))])
if '--solo-audio' not in sys.argv:
    subprocess.run(['ffmpeg','-v','error','-y','-i','r06-eso-aguanta.mp4','-i','audio/r06-sonido.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart','r06-eso-aguanta-final.mp4'],check=True); print('ok r06-eso-aguanta-final.mp4')
