import json,base64,subprocess,math,random,struct
from pathlib import Path
src=Path(__file__).resolve().parent
root=src.parents[1]
out=root/'dist/rome10'
out.mkdir(parents=True,exist_ok=True)
b64=lambda b:base64.b64encode(b).decode()
assets={p.stem.split('_',1)[1]:'data:image/webp;base64,'+b64(p.read_bytes()) for p in (root/'Content/theatre').glob('*.webp')}
sounds={}
random.seed(1)
def vocal(name,hz,delta,reps,noise):
 data=bytearray()
 for n in range(reps):
    phase=0
    for i in range(8400 if reps==1 else 4500):
        t=i/(8400 if reps==1 else 4500)
        phase+=math.tau*(hz+delta*math.sin(4*t)+8*math.sin(t*35)-n*15)/22050
        pulse=sum(math.sin(phase*j)/j for j in range(1,8))
        data.extend(struct.pack('<h',int(10500*math.sin(math.pi*t)**1.4*(pulse*(1-noise)+random.uniform(-1,1)*noise))))
 return subprocess.check_output(['ffmpeg','-loglevel','error','-f','s16le','-ar','22050','-i','-','-f','mp3','-'],input=data)
for args in [('laugh',210,72,3,.12),('anger',110,-38,1,.29),('sad',362,-84,2,.22),('wow',205,155,1,.12),('sigh',180,-50,1,.54)]:
 k=args[0];file=src/'voices'/(k+'.mp3')
 sounds[k]=b64(file.read_bytes() if file.exists() else vocal(*args))
for k in ['select','error','place','accent','battle','tension']:
 file=root/'Content/audio_raw'/((('italy_' if k in ['battle','tension'] else '')+k)+'.mp3')
 sounds[k]=b64(subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(file),'-t','23','-ac','1','-b:a','80k','-f','mp3','-']))
js='const assets='+json.dumps(assets)+',sounds='+json.dumps(sounds)+';\n'+'\n'.join((src/(k+'.js')).read_text() for k in ['ru','film','game'])
(out/'Rome10.html').write_text((src/'index.html').read_text().replace('/*bundle*/',js))
