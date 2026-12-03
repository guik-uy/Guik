import sys, subprocess, numpy as np, json
v, pal = sys.argv[1], sys.argv[2]
w, h = 135, 240
raw = subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
W = json.load(open(pal))['palabras']
med = np.median(d)
for i in np.where(d > max(6, med*6))[0]:
    t = (i+1)/60; cerca = min(W, key=lambda x: abs(x['ini']-t))
    print(f'{t:6.2f}s  dif {d[i]:5.1f}  palabra cerca: {cerca["p"]} ({cerca["ini"]:.2f})')
print('mediana', round(float(med),2), 'cuadros', len(f))
