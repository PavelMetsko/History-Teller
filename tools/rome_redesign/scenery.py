from pathlib import Path
import subprocess as sp
art=Path('Content/art')
def sheet(prefix,n,names):
 p=next(Path('generated_images').glob('exec-'+prefix+'*.png'))
 for i,group in enumerate(names):
  x=round(i%n*1254/n)+5;y=round(i//n*1254/n)+5
  w=int(1254/n)-10
  for k in group.split():
   sp.run(['cwebp','-quiet','-q','95','-crop',str(x),str(y),str(w),str(w),str(p),'-o',str(art/('scene_rr_'+k+'.webp'))],check=True)
sheet('a90ce8e3',2,['alba_snare','alba_hut','alba_court trial','alba_throne'])
sheet('39f70a84',4,['hill claim av','wall wrath','gate home','road','court rome','show guest','camp','gold','pass','war','line','hall','temple arms','arena first','loom','alba'])
