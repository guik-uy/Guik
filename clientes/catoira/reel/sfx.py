"""Efectos de sonido para los reels de Catoira (earshot, sin red) y versión "con efectos" del MP4.
Uso: python3 clientes/catoira/reel/sfx.py r01-grasera
  -> .video-out/<reel>-efectos.wav  +  <reel>-con-efectos.mp4 (el video sin tocar, con la pista de efectos en AAC).
Los efectos van bajos (cama para la voz y la música, que se suman después). Cada cue: (efecto, segundo en que suena, dB).
"""
import os, sys, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
# efecto -> (id del banco de earshot, opciones de render, segundos desde el inicio hasta el golpe)
BANCO = {
    'hit': ('cut_hit/air', [], 0.04), 'wh': ('swipe/velvet', ['--apex', '0.3'], 0.3),
    'pop': ('ui_pop/soft', [], 0.04), 'drip': ('drip/plink', [], 0.03), 'bub': ('drip/bubble', [], 0.02),
    'ok': ('notify/mid_tine', [], 0.04), 'big': ('whoosh_big/swell', ['--apex', '0.6'], 0.6), 'cta': ('notify/m1', [], 0.0),
}
CUES = {
    'r01-grasera': [('hit', .15, -12),
        *[('wh', t, -9) for t in (3.15, 6.6, 10.0, 13.4)],
        *[('pop', t, -11) for t in (3.35, 6.8, 10.2)],
        *[('drip', t, -15) for t in (7.6, 8.5, 9.4)],
        *[('bub', t, -15) for t in (11.0, 11.6, 12.3)],
        ('ok', 15.0, -9), ('big', 17.2, -8), ('cta', 18.35, -11)],
}

reel = sys.argv[1]
cues = CUES[reel]
video = os.path.join(HERE, reel + '.mp4')
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', video],
                           capture_output=True, text=True, check=True).stdout)
tmp = tempfile.mkdtemp()
wav = {}
for k in {c[0] for c in cues}:
    sid, opts, _ = BANCO[k]
    wav[k] = os.path.join(tmp, k + '.wav')
    subprocess.run(['earshot', 'sfx', 'render', sid, '-o', wav[k], '--sr', '48000', *opts], check=True, capture_output=True)
ins, fil = [], []
for i, (k, t, db) in enumerate(cues):
    ins += ['-i', wav[k]]
    ms = max(0, round((t - BANCO[k][2]) * 1000))
    fil.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[a{i}]')
mix = ''.join(f'[a{i}]' for i in range(len(cues)))
fil.append(f'{mix}amix=inputs={len(cues)}:normalize=0,apad,atrim=0:{dur:.3f},alimiter=limit=0.7[out]')
os.makedirs(os.path.join(HERE, '.video-out'), exist_ok=True)
out_wav = os.path.join(HERE, '.video-out', reel + '-efectos.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', ';'.join(fil), '-map', '[out]', '-c:a', 'pcm_s24le', out_wav], check=True)
out_mp4 = os.path.join(HERE, reel + '-con-efectos.mp4')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', video, '-i', out_wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', out_mp4], check=True)
print('ok', out_mp4, os.path.getsize(out_mp4) // 1024 // 1024, 'MB')
