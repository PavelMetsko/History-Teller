from pathlib import Path
import json,subprocess,shutil
data=json.loads(subprocess.check_output(['node','tools/rome_redesign/render.js','json']))
art=Path('Content/art')
def export(n,name,filter):
 crop,scale=filter.split(',')
 w,h,x,y=crop[5:].split(':')
 subprocess.run(['cwebp','-quiet','-q','94','-crop',x,y,w,h,'-resize',*scale[6:].split(':'),'/tmp/rr%02d.png'%n,'-o',str(art/(name+'.webp'))],check=True)
for n,k in enumerate(data['cast'],1):
 export(n,'char_rr_'+k,'crop=480:720:120:0,scale=512:768')
import tiber
for k in ["v","f"]:shutil.copy(art/"char_rr_n.webp",art/f"char_rr_{k}.webp")
import scenery
