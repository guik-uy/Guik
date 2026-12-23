# Claridad de la voz del reel 05: compara la voz con los efectos y la lluvia en 1–4 kHz, palabra por palabra.
# Uso (desde clientes/catoira/reel): python3 claridad.py
import sys; sys.argv=['x']; sys.path.insert(0,'.'); import sonido, json, subprocess, numpy as np
SR=16000; REEL=sys.argv[1] if len(sys.argv)>1 else 'r05-tormentas'
def load(f, af=None):
    cmd=['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','1','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,dtype=np.float32).copy()
BP='highpass=f=1000,highpass=f=1000,lowpass=f=4000,lowpass=f=4000'
pal=json.load(open('audio/r05-tormentas-palabras.json'))['palabras']
T=lambda p,v:[w for w in pal if w['p']==p][v]['ini']
D=26.4; N=int(D*SR); vb=np.zeros(N); v=load('audio/r05-tormentas-voz.wav',BP); vb[:len(v)]=v[:N]
bb=np.zeros(N)
for k,p,vez,dt,db in sonido.CUES_PAL['r05-tormentas']:
    x=load(sonido.BANCO[k][0][1:],BP)*10**(db/20); st=max(0,int((T(p,vez)+dt-sonido.BANCO[k][2])*SR)); e=min(N,st+len(x)); bb[st:e]+=x[:e-st]
arch,pts=sonido.CAMAS['r05-tormentas'][0]; r=load(arch,BP); r=np.tile(r,3)[:N]
pts=[((0 if p is None else T(p,vez))+dt,db) for p,vez,dt,db in pts]; t=np.arange(N)/SR
bb+=r*10**(np.interp(t,[a for a,_ in pts],[b for _,b in pts])/20)
w=int(.2*SR); evs=[(np.mean(vb[i:i+w]**2),np.mean(bb[i:i+w]**2),i/SR) for i in range(0,N-w,w//2)]
mx=max(e for e,_,_ in evs); res=sorted((10*np.log10(ev/(eb+1e-12)),tt) for ev,eb,tt in evs if ev>mx*0.03)
print('palabras con menos voz sobre fondo (1-4 kHz):'); [print(f'  {s:5.1f} dB a {tt:5.2f} s') for s,tt in res[:6]]
print('mediana', round(float(np.median([s for s,_ in res])),1))
