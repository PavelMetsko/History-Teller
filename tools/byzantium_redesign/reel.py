"""Small subtitled sampler of three real cutscenes, outside the delivery bundle."""
from stories import *
from tempfile import TemporaryDirectory
import subprocess as sp
import sys
from build import films
selected=sorted(films,key=int)
lang=sys.argv[1] if len(sys.argv)>1 else 'ru'
assert lang in languages
d=read(C/"i18n"/(lang+".json"))
with TemporaryDirectory() as tmp:
    path=Path(tmp)
    sp.run(['clang',str(T.parent/'vietnam_redesign/reel.c'),*sp.check_output(['pkg-config','--cflags','--libs','cairo']).decode().split(),'-o',str(path/'caption')],check=True)
    titles=[]
    captions=[]
    for n,s in enumerate(stories(),1):
        if s['key'] not in (selected[0],selected[len(selected)//2],selected[-1]):continue
        lid='bz_'+s['key']
        titles.append("file '"+str(C/'films'/f'{lid}.mp4')+"'")
        p='level.'+lid+'.'
        title=f"{n:03}   ·   "+d[p+'title']
        for j in range(3):
            text=d[p+'shot'+str(j)]
            cuts=[i for i,c in enumerate(text) if c==' ']
            mid=min(cuts,key=lambda i:abs(i-len(text)/2)) if len(text)>55 else len(text)
            captions.append(sp.check_output([str(path/'caption'),title,text[:mid],text[mid+1:]]))
    (path/'clips.txt').write_text('\n'.join(titles)+'\n')
    sp.run(['ffmpeg','-v','error','-f','concat','-safe','0','-i',str(path/'clips.txt'),'-f','rawvideo','-pix_fmt','bgra','-s','960x110','-framerate','5/24','-i','-','-filter_complex','[1:v]tpad=stop_mode=clone:stop_duration=5,fps=25[bar];[0:v]fps=25[movie];[bar][movie]vstack=shortest=1[screen]','-map','[screen]','-map','0:a','-t','43.2','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-threads','3','-crf','20','-c:a','aac','-movflags','+faststart','-y',str(ROOT/'dist'/f'HistoryTeller-Byzantium-{lang}.mp4')],input=b''.join(captions),check=True)
