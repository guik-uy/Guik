"""Sonido de los reels de humor r07 a r12 y de curiosidades r13 a r15 (narrador Rafi, audio/rXX-voz.json de curiosidades-voz.py): voces reales de ElevenLabs (una toma por personaje, audio/rXX-voz-*.mp3)
y el maullido (audio/sfx/miau.mp3); música y efectos sintetizados acá más pop y whoosh del banco. Sin derechos de terceros.
Los diálogos siguen también en globos, así se entiende sin sonido. Imprime las ventanas de boca para boca(t, …) de cada HTML.
Uso (Windows): python humor-sonido.py r07-yerba|r08-cinco-minutos|r09-vecino|r10-documental|r11-bajo-control|r12-humedad|r13-canilla|r14-inodoro|r15-remolino [--solo-audio]  ->  <nombre>-final.mp4 (-14 LUFS)"""
import numpy as np, subprocess, sys, os, json, re, wave
os.chdir(os.path.dirname(os.path.abspath(__file__)))
NOM=sys.argv[1]; R=NOM[:3]; SR=48000; DUR={'r07':22,'r08':22.4,'r09':22.6,'r10':23,'r11':23.6,'r12':22.5,'r13':32.8,'r14':33.4,'r15':29.2}[R]; N=int(SR*DUR); rng=np.random.default_rng(int(R[1:]))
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

# --- curiosidades (r13-r15): pizzicato curioso, barridos en cada transición, golpe en los sellos, la música se corta antes del remate
MUTE=[]
def groove(a,b,CH,B,g=.2,tres=0):
    k=int(np.ceil(a/B)); n=6 if tres else 8
    while k*B<b-.05:
        t=k*B; ba,ac=CH[k//n%len(CH)]; i=k%n
        if tres:
            if i in(0,): pon('mus',t,tuba(ba,.3),g*1.6)
            if i in(2,4): [pon('mus',t,P(m,.5),g*.55,(-.3,0,.3)[j]) for j,m in enumerate(ac)]
            if i==5: pon('mus',t,P(ac[-1]+2,.4),g*.6,.3)
        else:
            if i==0: pon('mus',t,tuba(ba,.24),g*1.6)
            if i==4: pon('mus',t,tuba(ba+7,.24),g*1.4)
            if i in(2,6): [pon('mus',t,P(m,.45),g*.5,(-.3,0,.3)[j]) for j,m in enumerate(ac)]
            if i==7: pon('mus',t,P(ac[0]+(2 if k//8%2 else -1),.35),g*.55,.35)
            if i%2: pon('mus',t,chas(),g*.18,.4)
        k+=1
def golpes(*ts): [pon('fx',t-.01,golpe(.45,62),.5) for t in ts]
def boing(t,g=.3): d=.5; s=tt(d); pon('fx',t,norm(np.sin(2*np.pi*np.cumsum(220*(1+.5*np.sin(2*np.pi*14*s)*np.exp(-s*5))*(1+.6*s))/SR)*np.exp(-s*5)),g)
def buzzer(t,g=.22): d=.38; s=tt(d); w=np.sign(np.sin(2*np.pi*150*s))+np.sign(np.sin(2*np.pi*156*s)); pon('fx',t,norm(banda(w,80,2500))*np.minimum(1,s/.01)*np.minimum(1,(d-s)/.03),g)
def ding(t,ms=(84,91),g=.3): [pon('fx',t+j*.07,P(m,.9),g) for j,m in enumerate(ms)]
def zumbido(a,b,g=.06):
    s=tt(b-a); f=210*(1+.06*np.sin(2*np.pi*3.1*s)+.04*np.sin(2*np.pi*7.3*s)); w=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*1.3*s)**2)
    pon('fx',a,norm(banda(w,150,3000))*np.minimum(1,s/.15)*np.minimum(1,(b-a-s)/.2),g,.3)
def agua(a,b,g=.1,lo=250,hi=4000):
    s=tt(b-a); x=norm(ruido(b-a,lo,hi))[:len(s)]*(1+.35*np.sin(2*np.pi*6.5*s+rng.uniform(0,6)))
    pon('fx',a,x*np.minimum(1,s/.1)*np.minimum(1,(b-a-s)/.2),g)
def burbujas(a,b,g=.13,dens=14):
    for _ in range(int((b-a)*dens)): f=rng.uniform(380,900); pon('fx',rng.uniform(a,b),gota(f*1.8,f,.07),g,rng.uniform(-.5,.5))
def hojas(a,b,per=.12,g=.12):
    t=a
    while t<b: s=tt(.05); pon('fx',t,ruido(.05,1500,7000)[:len(s)]*np.exp(-s*70),g,rng.uniform(-.3,.3)); t+=per
def sube(t,m0=70,m1=84,d=.45,g=.12): pon('fx',t,silbido(m0,m1,d),g)
def baja(t,g=.3): [pon('mus',t+j*.22,tuba(m,.3 if j<2 else .7),g) for j,m in enumerate((46,45,44,43))]
def chispas_s(a,b,g=.12):
    for _ in range(int((b-a)*5)): pon('fx',rng.uniform(a,b),P(int(rng.choice([91,93,96,98])),.5),g,rng.uniform(-.6,.6))
def iris(*ts): [pon('fx',t,silbido(76,88,.18),.07) for t in ts]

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
    barrido(*C[1:]); pops(.05,4.22,7.52,10.62,15.42); mirada(2.2,5.6,9.0,12.3,15.0)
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
elif R=='r09': # vals de ducha: el vecino silba y cada día se pone más insistente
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
elif R=='r10': # documental: arpa y clarinete de naturaleza, lluvia en la ventana; las gotas terminan tocando la melodía
    B=.3; O=.12; CH=[(53,(65,69,72,76)),(52,(64,67,71,76)),(50,(62,65,69,74)),(55,(62,67,71,74))]
    def pad(m,d): t=tt(d); return norm((np.sin(2*np.pi*hz(m)*t)+.35*np.sin(4*np.pi*hz(m)*t))*np.minimum(1,t/.35)*np.minimum(1,(d-t)/.45))
    def arpa(a,b,g=.22):
        k=int(np.ceil((a-O)/B))
        while O+k*B<b-.1:
            t=O+k*B; ba,ac=CH[k//8%4]
            if k%8==0: pon('mus',t,pad(ba-12,8*B),.45)
            pon('mus',t,P(ac[(0,1,2,3,2,1,0,1)[k%8]],.9),g,.2 if k%2 else -.2); k+=1
    arpa(0,13.3)
    for m,a,d in((76,.12,1.2),(74,1.32,.6),(72,1.92,.6),(79,2.52,1.5),(77,4.32,.6),(76,4.92,1.8),(72,9.72,.6),(74,10.32,.6),(76,10.92,1.8)): pon('mus',a,clari(m,d,.008),.16,-.25)
    cama(0,18.8,.05,1500,8000); pops(.1); barrido(.9,3.5)
    for t in(3.72,4.92,6.12): pon('fx',t,gota(1250,520),.5); pon('fx',t,golpe(.08,320),.18)   # gotas en la cabeza
    mirada(3.75,6.65,12.4); pon('fx',7.32,golpe(.16,110),.25)                                 # cae en el sillón
    barrido(6.35); [pon('mus',6.4+k*.06,P(m),.22) for k,m in enumerate((72,76,79,84))]
    for t,c in((8.45,.9),(10.35,1.4),(11.25,1.65),(12.2,2.0)): pops(t+.02); pon('fx',t+.04,clang(c)[:int(.4*SR)]*np.linspace(1,0,int(.4*SR)),.2,.2)
    pon('fx',12.25,golpe(.12,260),.25)                                                        # la olla en la cabeza del gato
    # cada recipiente suena distinto; entre 13,3 y 17,3 las gotas tocan la melodía (mismos tiempos que goteo() del HTML)
    PL=[(8.52,(900,420)),(11.22,(1300,650)),(11.52,(1500,760)),(13.02,(1800,900))]; MEL=[(72,76,79,84),(72,77,81,84),(71,74,79,83),(72,76,79,84)]
    for i,(t,f) in enumerate(PL):
        while t<18.8:
            c=int(round((t-13.32-.3*i)/1.2)) if t>=13.3 else -1; pan=(-.4,-.1,.2,.45)[i]
            if 0<=c<4 and t<17.3: pon('fx',t,P(MEL[c][i],.7),.42,pan); pon('fx',t,gota(*f,.09),.12,pan)
            else: pon('fx',t,gota(f[0]+rng.uniform(-80,80),f[1]),.32,pan)
            t+=1.2
    for c in range(4): pon('mus',13.32+c*1.2,pad((53,48,55,53)[c]-12,1.2),.35)
    pops(17.32); subida(18.75); fin(19.75); arpa(19.8,22.0,.24); acorde(22.1,(60,64,67,72,84))
elif R=='r11': # chat de la familia: ukelele tranquilo que se corta en seco cuando llega la foto
    B=.25; LO=[(48,(64,67,72)),(45,(64,69,72)),(41,(65,69,72)),(43,(62,67,71))]
    def loop(a,b,g=.22,hat=0):
        k=0
        while a+k*B<b-.1:
            t=a+k*B; ba,ac=LO[k//4%4]
            if k%4==0: pon('mus',t,tuba(ba-12,.22),.28)
            else: pon('mus',t,P(ac[k%4-1]+12*(k%8>4),.6),g,-.25 if k%2 else .25)
            if hat and k%2: pon('mus',t,chas(),.08,.4)
            k+=1
    def recibe(t): s=tt(.07); [pon('fx',t+.075*j,norm(np.sin(2*np.pi*f*s)*np.sin(np.pi*s/.07)),.2) for j,f in enumerate((988,1319))]
    def envia(t): s=tt(.12); pon('fx',t-.1,ruido(.12,900,7000)[:len(s)]*np.sin(np.pi*s/.12)**2*(s/.12),.25,.3); pops(t)
    def tipea(a,b):
        t=a
        while t<b: s=tt(.02); pon('fx',t,ruido(.02,2500,9000)[:len(s)]*np.exp(-s*260),.09,rng.uniform(-.3,.3)); t+=rng.uniform(.07,.14)
    def parada(t,ms=(64,67,72),d=.55): s=tt(d); pon('mus',t,norm(sum(np.sin(2*np.pi*np.cumsum(hz(m)*(1-.85*(s/d)**1.4))/SR) for m in ms)*(1-s/d)),.3)
    loop(0,7.3); loop(7.3,13.95,.24,1); parada(13.95); pops(.1)
    for t,yo in((.9,0),(3.3,1),(4.5,1),(6.2,0),(7.3,1),(8.3,1),(9.8,1),(12.9,0),(14.0,1),(15.6,0),(19.0,0)): (envia if yo else recibe)(t)
    for a,b in((.3,.9),(5.6,6.2),(12.3,12.9),(18.3,19.0)): tipea(a,b)
    s=tt(2.3); n=banda(banda(rng.normal(size=len(s)),300,3400),300,3400); pon('voz',10.25,norm(n)*np.minimum(1,s/.15)*np.minimum(1,(2.3-s)/.2),.2) # agua a chorros en el audio
    for k in range(3): s=tt(.2); pon('fx',8.55+k*.32,norm(np.sin(2*np.pi*np.cumsum(900+500*k+700*s/.2+150*np.sin(2*np.pi*38*s))/SR)*np.sin(np.pi*s/.2)),.16,.25) # la pinza: ñic, ñic, ñic
    pon('fx',9.2,golpe(.12,420),.25)
    pon('fx',14.05,golpe(.5,80),.4); s=tt(1.); pon('fx',14.05,norm(ruido(1.,200,5000)[:len(s)]*np.exp(-s*3)),.35)
    for k in range(4): pon('mus',14.4+k*.22,tuba((43,42,41,36)[k],.2 if k<3 else .7),.32)   # trombón triste
    gotas(15.0,19.4,.8,.2,.25); subida(19.45); fin(20.4); loop(20.45,23.0,.24,1); acorde(23.05,(60,64,67,72,84))
elif R=='r12': # programa de concursos: tema saltarín que sube por tipo, cortina con "ta-dá" y canción de cuna en el 4
    B=.2; ME=[72,None,76,79,81,None,79,76,77,None,74,77,76,None,72,None]; BA=[41,48,46,48,41,48,43,48]; TB=[2.8,6.6,10.4,14.6]
    def tema(a,b,tr,capas,g=.42):
        k=0
        while a+k*B<b-.1:
            t=a+k*B; m=ME[k%16]
            if m: pon('mus',t,P(m+tr),g,.25)
            if m and capas>1: pon('mus',t,clari(m+tr,.15),.1,-.3)
            if k%2==0: pon('mus',t,tuba(BA[k//2%8]+tr-12,.17),.28)
            else: [pon('mus',t,P(q+tr),.15,-.3) for q in(65,69)]
            if capas and k%2: pon('mus',t,chas(),.09,.4)
            k+=1
    def bloop(t,g=.35): s=tt(.3); f=170+380*(s/.3)**.8; pon('fx',t,norm(np.sin(2*np.pi*np.cumsum(f*(1+.06*np.sin(2*np.pi*18*s)))/SR)*np.exp(-s*6)*np.minimum(1,s/.01)),g)
    def garabato(a,b): s=tt(b-a); pon('fx',a,norm(ruido(b-a,1500,6500)[:len(s)])*(.5+.5*np.sin(2*np.pi*11*s))**2*np.minimum(1,s/.05)*np.minimum(1,(b-a-s)/.05),.16,-.2)
    tema(0,2.8,0,0); tema(2.8,6.6,0,1); tema(6.6,10.4,2,1); tema(10.4,13.75,3,2)
    for t in TB: pon('fx',t-.3,who,.5); acorde(t+.05,(65,69,72,77),.32,41)
    pops(.1,*[t+.15 for t in TB])
    pon('fx',3.3,golpe(.2,190),.35); pon('fx',3.3,clang(1.9)[:int(.3*SR)]*np.linspace(1,0,int(.3*SR)),.15)   # el cuadro en el clavo
    bloop(5.8); mirada(5.8)                                                                                  # la mancha crece
    garabato(6.75,7.6); pon('fx',9.42,P(100,.2),.15); pon('fx',9.5,P(103,.2),.15); mirada(9.6)               # Carlos parpadea y mira
    for k in range(7): s=tt(.17); pon('fx',10.65+k*.17,norm(ruido(.17,250,3000)[:len(s)])*np.sin(np.pi*s/.17),.28,(-.4,-.2)[k%2]) # rodillo
    [pon('fx',11.95+.07*k,P(m,.5),.25,.3) for k,m in enumerate((91,96,100))]
    bloop(13.75); pon('fx',13.8,silbido(84,70,.7),.18); pon('fx',13.95,golpe(.6,60),.6); pon('mus',13.95,tuba(36,.6),.4)  # vuelve
    for k,m in enumerate((72,76,79,76,74,77,72)): pon('mus',14.9+k*.45,P(m,.9),.26); pon('mus',14.9+k*.45,clari(m-12,.42),.08)
    for k in range(2): pon('mus',14.9+k*1.8,tuba((41,46)[k]-12,.5),.25)
    mirada(15.95); subida(18.15); fin(19.15); tema(19.2,22.0,0,2); acorde(22.05,(65,69,72,77,89),.45,41)
# --- voces reales (ElevenLabs, eleven_v4, 29/12): cada frase va en su lugar, x1,1 como en el 06
# (archivo, desde, hasta en la toma original, cuándo entra en el reel, ganancia, semitonos: 0 = igual, None = sin acelerar)
elif R=='r13': # canilla: pizzicato en Do, chorro hirviendo, lamparita, calendario y sello
    CH=[(48,(64,67,72)),(45,(64,69,72)),(41,(65,69,72)),(43,(62,67,71))]; B=.3
    groove(0,14.95,CH,B); groove(15.3,32.0,CH,B); acorde(32.05,(60,64,67,72,84)); MUTE.append((14.7,14.95))
    agua(0,2.1,.07,2500,9000); pops(.15,1.28)                                            # manos que chisporrotean
    barrido(2.09,8.2,17.41,25.12); barrido(20.02); pon('fx',2.55,chas(.03),.4); agua(2.75,4.95,.08)   # la monocomando
    pops(3.65,4.31); iris(4.99,15.8,27.61); golpes(5.42); pops(5.45); pon('fx',7.12,who,.25); pops(7.18)
    pops(8.5,11.0,11.74); pon('fx',11.74,chas(.05),.3)                                 # Al Moen, fría y caliente
    pon('fx',12.4,golpe(.3,90),.35); agua(12.6,15.7,.1,300,5000); agua(12.6,15.7,.05,3000,9000); sube(13.3,62,86,1.0,.08)
    golpes(14.95); boing(14.97,.26)                                                    # ¡AY!
    ding(16.74); pon('fx',17.48,who,.2); burbujas(18.92,19.9); pops(18.09,18.2,19.61)  # plano: una palanca que mezcla
    hojas(20.3,21.6); tictac(20.3,21.7,.25); pops(20.8)                                # diez años
    pon('fx',21.85,golpe(.3,80),.35); golpes(23.47); pops(23.5,23.62,23.74,23.9)       # sale a la venta en 1947
    for j,t in enumerate(np.linspace(25.9,27.2,9)): pon('fx',t,P(72+(0,2,4,7,9,12,14,16,19)[j],.5),.2,rng.uniform(-.5,.5))
    pops(26.46,26.97,28.6,28.84,29.75,30.02,30.3); pon('fx',30.95,who,.3); pops(31.0)
elif R=='r14': # inodoro: minué en Re menor, fanfarria de la reina, moscas, descarga, curva y tapón de agua
    CH=[(38,(62,65,69)),(36,(60,64,67)),(34,(58,62,65)),(33,(61,64,69))]; B=.32
    for j,(m,d) in enumerate(((67,.16),(72,.16),(76,.16),(79,.6))): pon('mus',.05+j*.17,clari(m,d),.2); pon('mus',.05+j*.17,P(m,.6),.2)
    groove(.8,14.4,CH,B,tres=1); groove(14.9,32.6,CH,B,tres=1); acorde(32.65,(62,65,69,74,86),b=38); MUTE.append((14.4,14.65))
    chispas_s(0,2.7); pon('fx',2.74,golpe(.3,90),.35); zumbido(2.8,5.0); baja(4.03,.28)
    barrido(5.04,8.24,17.31,24.73); barrido(15.28); pon('fx',5.1,who,.2); golpes(6.43); pops(5.2)
    barrido(8.35,10.05); pon('fx',11.51,chas(.04),.45); agua(11.6,12.5,.16,200,3500); burbujas(11.7,12.4,.12,20)    # cadena y descarga
    iris(12.55,20.08,29.3); pops(13.37); sube(13.88,64,80,.6,.11); buzzer(14.65)                                  # el olor vuelve
    hojas(15.45,16.8,.1); tictac(15.45,16.8,.2); pops(15.71)
    barrido(17.4); sube(18.95,74,62,.45,.08); pon('fx',19.05,clang(1.2)[:int(.5*SR)]*np.linspace(1,0,int(.5*SR)),.25); pops(20.0)
    pops(20.44); agua(21.9,22.8,.08,300,3000); burbujas(21.9,22.8,.1); barrido(22.3); boing(23.82,.18); ding(24.18,(84,88))
    agua(26.4,28.9,.03,2000,8000); zumbido(27.4,29.2,.045); pops(28.88); baja(28.95,.22)
    pops(30.0,30.73,31.0); pon('fx',31.6,who,.3); pops(31.65)
elif R=='r15': # remolino: pizzicato misterioso en La menor, agua girando, globo, huracanes, sello de MITO
    CH=[(45,(64,69,72)),(41,(65,69,72)),(38,(62,65,69)),(40,(64,68,71))]; B=.3
    groove(0,21.75,CH,B); groove(22.04,28.4,CH,B); acorde(28.45,(57,60,64,69,81),b=33); MUTE.append((21.75,22.04))
    agua(0,3.8,.09,120,1200); burbujas(.2,3.7,.08,6); pops(.12,3.05,3.12)
    pon('fx',3.77,golpe(.3,90),.35); pops(3.82,3.86,4.6); tictac(3.9,5.15,.25)
    barrido(5.18,8.77,17.28,22.63); barrido(8.77); pon('fx',6.27,who,.18); pops(6.3)
    pon('fx',7.58,golpe(.3,90),.35); golpes(8.11)
    pon('fx',9.42,who,.28); pon('fx',9.6,who,.22); agua(9.42,13.3,.05,300,2500); pops(11.02,12.94); barrido(11.02,12.94)
    iris(13.4,25.76); pops(14.6); pon('fx',15.54,P(96,.4),.25); pops(16.85); baja(16.9,.2)
    ding(17.62,(79,84,88)); pon('fx',17.9,golpe(.2,140),.25); barrido(18.41); agua(19.85,21.1,.12,250,3500); burbujas(19.9,21.0,.1)
    pon('fx',21.16,golpe(.3,90),.3); barrido(21.9); golpes(22.04); buzzer(22.06,.18)
    for k in range(6): barrido(24.7+k*.55)
    pops(26.0,26.27,26.6); pon('fx',27.2,who,.3); pops(27.25)
# Bigote: Claudiio Antoci (hVXoK5zuQfMOQB7NrIFY). Abuela: Gladys (eTpsK4oNOlqbgrysCAFj). Nene: Delfina (1109HrZokF5kFYLOwVM4),
# subida 4 semitonos para que suene a nene. Gato: efecto de sonido (eleven_text_to_sound_v3).
VOCES={'r07':[('r07-voz-abuela',0,1.2,5.75,1,0),('r07-voz-nene',.06,1.45,8.2,1,4),('sfx/miau',.18,1.2,11.45,.75,None),
              ('r07-voz-bigote',.40,1.42,12.95,1,0),('r07-voz-bigote',2.94,3.95,15.95,1,0)],
       'r08':[('r08-voz-bigote',0,1.45,.45,1,0),('r08-voz-bigote',2.38,4.05,4.3,1,0),('r08-voz-bigote',4.85,6.72,7.6,1,0),
              ('r08-voz-bigote',7.38,9.36,10.7,1,0),('r08-voz-creer',.42,2.28,15.5,1,0)],
       'r09':[('r09-voz-abuela',.04,1.22,1.6,1,0),('r09-voz-abuela',2.55,4.95,4.6,1,0),('r09-voz-abuela',5.7,7.0,8.2,1.15,0),
              ('r09-voz-bigote',.05,1.1,16.15,1,0)],
       # r10: el narrador va a velocidad real (tempo 1); r11: los audios del chat suenan por teléfono (tel)
       'r10':[('r10-voz-narrador',.11,2.87,.3,1,0,{'tempo':1}),('r10-voz-narrador',3.97,5.43,4.05,1,0,{'tempo':1}),
              ('r10-voz-narrador',6.4,9.15,6.27,1,0,{'tempo':1}),('r10-voz-narrador',9.56,12.81,9.53,1,0,{'tempo':1}),
              ('r10-voz-narrador',13.41,16.98,13.45,1,0,{'tempo':1}),('r10-voz-bigote',.07,1.58,17.35,1,0)],
       'r11':[('r11-r12-voz-bigote',.1,2.42,10.3,1,0,{'tel':1}),('r11-r12-voz-abuela',.05,2.5,16.0,1,0,{'tel':1}),('sfx/miau',.18,1.2,19.05,.7,None)],
       'r12':[('r11-r12-voz-bigote',3.72,4.94,4.3,1,0),('r12-voz-nene',.06,1.53,7.9,1,4),('r11-r12-voz-abuela',4.23,5.93,12.1,1,0),
              ('sfx/miau',.18,1.2,16.36,.75,None)]}
for _r in('r13','r14','r15'):
    if os.path.exists(f'audio/{_r}-voz.json'): VOCES[_r]=[tuple(x) for x in json.load(open(f'audio/{_r}-voz.json'))]   # narrador Rafi (txi9LWuE8tUdrmjnPriY)
def toma(f,st,o):
    tp=o.get('tempo',1.1)
    if st is None: af='anull'
    elif st==0: af=(f'atempo={tp},' if tp!=1 else '')+'highpass=f=70'
    else: r=2**(st/12); af=f'aresample={SR},asetrate={SR*r:.0f},aresample={SR},atempo={tp/r:.4f},highpass=f=90'
    if o.get('tel'): af+=',highpass=f=300,highpass=f=300,lowpass=f=3400,lowpass=f=3400'
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'audio/{f}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
FRASES=[]
for f,a,b,t0,g,st,*o in VOCES[R]:
    o=o[0] if o else {}; k=1 if st is None else o.get('tempo',1.1); y=toma(f,st,o)[int(a/k*SR):int(b/k*SR)].copy(); q=int(.012*SR); y[:q]*=np.linspace(0,1,q); y[-3*q:]*=np.linspace(1,0,3*q)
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
for a,b in MUTE: i,j=int(a*SR),int(b*SR); q=int(.03*SR); bus['mus'][i:j]*=0; bus['mus'][i-q:i]*=np.linspace(1,0,q)[:,None]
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
