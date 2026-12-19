from pathlib import Path
import math,random,subprocess,struct
root=Path('Content/films')
for n,events in enumerate(['anger wow sigh anger','sigh laugh anger','sigh wow sigh','wow sad anger','wow laugh sad','anger sad sigh','sigh sigh sigh','anger wow anger','sigh sad sigh','anger sad sigh'],1):
 if n<=2:continue # render.sh already mixed the river sequence
 movie=root/f'rr_{n}.mp4'
 if not all((Path('prototype/rome10/voices')/(key+'.mp3')).exists() for key in events.split()) and subprocess.check_output(['ffprobe','-v','error','-select_streams','a','-show_entries','stream=codec_name',str(movie)]).strip():continue
 sounds=[]
 for key in events.split():
  audio=Path('prototype/rome10/voices')/(key+'.mp3')
  if audio.exists():sounds.append(audio.read_bytes())
  else:
   hz,delta,reps,noise={'laugh':(210,72,3,.12),'anger':(110,-38,1,.29),'sad':(362,-84,2,.22),'wow':(205,155,1,.12),'sigh':(180,-50,1,.54)}[key]
   random.seed(n)
   buf=bytearray()
   for rep in range(reps):
    phase=0
    size=9000 if reps==1 else 4300
    for j in range(size):
     t=j/size
     phase+=math.tau*(hz+delta*math.sin(4*t)+8*math.sin(t*35)-rep*15)/22050
     pulse=sum(math.sin(phase*k)/k for k in range(1,8))
     buf.extend(struct.pack('<h',int(4300*math.sin(math.pi*t)**1.4*(pulse*(1-noise)+random.uniform(-1,1)*noise))))
   sounds.append(subprocess.check_output(['ffmpeg','-loglevel','error','-f','s16le','-ar','22050','-i','-','-f','mp3','-'],input=buf))
 cmd=['ffmpeg','-loglevel','error','-y','-i',str(movie)]
 for j,data in enumerate(sounds):
  p=Path('/tmp')/f'rrvoice{j}.mp3';p.write_bytes(data);cmd+=['-i',str(p)]
 temp=movie.with_suffix('.mix.mp4')
 subprocess.run(cmd+['-filter_complex',''.join(f'[{i+1}:a]adelay={2200+i*4800}[a{i}];' for i in range(len(sounds)))+''.join(f'[a{i}]' for i in range(len(sounds)))+f'amix=inputs={len(sounds)}:normalize=0,apad=whole_dur={4.8*len(sounds)}[m]','-map','0:v','-map','[m]','-c:v','copy','-c:a','aac','-movflags','+faststart',str(temp)],check=True)
 temp.replace(movie)
