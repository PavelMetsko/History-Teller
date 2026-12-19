"""Render story vignettes from the same artwork, blocking and feet as the board."""
from stories import *
from build import films
from motion import animate,aspect,pose,ease
import subprocess as sp
import tempfile,sys,math,struct
from math import sin,cos,pi

voices={1:'wow',3:'anger',5:'sigh',10:'anger',18:'wow',23:'wow',31:'sigh',37:'anger',48:'wow',6:'wow',57:'sigh',66:'anger',71:'anger',73:'sigh',80:'anger',90:'wow',96:'wow'}
def render(story,tmp):
    key=story['key']
    lid='vr_'+key
    scenes=[animate(story,i) for i in range(3)]
    frames=[]
    for i,clip in enumerate(scenes):
        bg='vnr_bg'+str(story['bg'][i])
        for f in range(120):
            t=f/119
            # Hold the outcome briefly before cutting in the next shot.
            row,_,flash=clip[min(95,round(t*107))]
            frames.append((bg,t,row,flash))
    assets=sorted(set(a for bg,t,row,flash in frames for a in [bg,*[p[0] for p in row]]))
    assert len(assets)<=32
    pngs=[];sizes={}
    for name in assets:
        path=tmp/(name+'.png')
        if not path.exists():
            sp.run(['dwebp','-quiet',str(A/(name+'.webp')),'-o',str(path)],check=True)
        pngs.append(str(path))
        sizes[name]=struct.unpack('>II',path.read_bytes()[16:24])
    seq=[]
    def put(*v):seq.append(' '.join(map(str,v)))
    def image(a,x,y,w,h):
        put('I',assets.index(a),0,0,*sizes[a],x,y,w,h)
    for num,(bg,t,row,flash) in enumerate(frames):
        put('T',2)
        zoom=1.04+.095*ease(t)
        if num//120%2:zoom=1.14-.093*ease(t)
        dx=9*(t-.5)
        image(bg,320-320*zoom+dx,180-180*zoom,640*zoom,360*zoom)
        # Drifting pollen or embers behind the cast.
        for j in range(24):
            x=(71*j+53*t+7*sin(j+t*4))%640
            y=(57*j-59*t+11*cos(j+4*t))%350
            put('B E',x,y,1+j%2,1.3,'F ffe9a979')
        for a,x,y,h,d,angle in row:
            # Pan less than the distant background. Feet stay on the ground.
            w=h*aspect(int(a[5:]))
            if y>=318:put('B E',x,y-6,.39*w,7,'F 29181266')
            put('S t',x,y,'r',angle*pi/180,'s',d,1)
            image(a,-w/2,-h,w,h)
            put('R')
        if flash:put('B A 0 0 640 360 F fff3bc%02x'%round(2.55*flash))
        fade=max(0,1-min(t,1-t)*21)
        if fade:put('B A 0 0 640 360 F 24172b%02x'%int(255*fade))
        put('X')
    target=C/'films'/(lid+'.mp4')
    track=C/'audio'/(story['music']+'.m4a')
    voice=ROOT/'prototype/rome10/voices'/(voices[int(key)]+'.mp3')
    end='accent' if int(key) in (5,10,37,80) else 'win'
    mix='[1:a]volume=.38,atrim=duration=14.4,afade=t=in:d=.4,afade=t=out:st=12.4:d=2[m];[2:a]volume=.27,adelay=6810:all=1[v];[3:a]volume=.28,adelay=2280:all=1[a];[4:a]volume=.29,adelay=11800:all=1[w];[m][v][a][w]amix=inputs=4:normalize=0,apad=whole_dur=14.4[s]'.replace('d=.4','d=0.4')
    with tempfile.TemporaryFile() as instructions:
        instructions.write(('\n'.join(seq)+'\n').encode())
        instructions.seek(0)
        with sp.Popen([str(tmp/'frame'),*pngs],stdin=instructions,stdout=sp.PIPE) as painter:
            sp.run(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgra','-s','1280x720','-r','25','-i','-','-i',str(track),'-i',str(voice),'-i',str(C/'audio/accent.m4a'),'-i',str(C/'audio'/(end+'.m4a')),'-filter_complex',mix,'-map','0:v','-map','[s]','-t','14.4','-vf','scale=960:540','-c:v','libx264','-threads','3','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart','-y',str(target)],stdin=painter.stdout,check=True)
            assert painter.wait()==0
    print(lid,target.stat().st_size,flush=True)
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as d:
        tmp=Path(d)
        sp.run(['clang',str(T.parent/'rome_redesign/frame.c'),*sp.check_output(['pkg-config','--cflags','--libs','cairo']).decode().split(),'-o',str(tmp/'frame')],check=True)
        for story in stories():
            if story['key'] in (sys.argv[1:] or films):render(story,tmp)
