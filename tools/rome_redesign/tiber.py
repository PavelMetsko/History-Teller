"""Export the same hand-contact frames used by the film into the game's pose slots."""
import json,subprocess
from pathlib import Path
def crop(sheet, name, *rect):
 src=next(Path('generated_images').glob('exec-'+sheet+'*.png'))
 subprocess.run(['cwebp','-quiet','-q','95','-crop',*map(str,rect),str(src),'-o','Content/art/'+name+'.webp'],check=True)
for k,(i,*rect) in json.loads(Path(__file__).with_suffix('.json').read_text()).items():
 crop({9:'b4dae28f',10:'0562ef56',13:'a7d56b9a'}[i],'char_rr_alba_'+k,*rect)
for i,k in enumerate(['river','home']):
 crop('3ad89588','scene_rr_alba_'+k,2,4+628*i,1250,618)
