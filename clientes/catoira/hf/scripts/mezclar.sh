#!/bin/bash
# mezclar.sh rNN: voz a -15 LUFS y música de fondo a -33 LUFS (conserva la forma de la automatización)
set -e; cd "$(dirname "$0")/../$1"
sed -i -E '/id="voz"/s/data-volume="[^"]*"/data-volume="1"/' index.html
HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_NO_UPDATE_CHECK=1 node /home/user/Guik/.claude/skills/hyperframes/scripts/plugin-cli.mjs --cli-version 0.10.82 normalize-audio --target voz --lufs -15 --write 2>&1 | grep -iE "gain|volume|lufs|error" | head -5
python3 - <<'P'
import json,re,subprocess
o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','assets/bgm/track.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
L=float(re.findall(r'I:\s+(-[\d.]+) LUFS',o)[-1]); cama=10**((-33-L)/20)
h=open('index.html').read(); m=re.search(r"(id=\"musica\".*?data-automation=')([^']*)'",h,re.S); a=json.loads(m.group(2)); P=a['lanes'][0]['points']
base=sorted(p['v'] for p in P)[len(P)//2]; print('cama antes',base,'→',round(cama,3))
for p in P: p['v']=round(p['v']*cama/base,3)
h=h[:m.start(2)]+json.dumps(a,separators=(',',':'))+h[m.end(2):]; open('index.html','w').write(h)
P
grep -oE 'id="voz".*' index.html | grep -oE 'data-volume="[^"]*"'
