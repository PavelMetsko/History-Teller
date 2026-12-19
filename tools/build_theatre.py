"""Pack equal-cell cut-paper atlases into History Teller's transparent sprite format."""
from pathlib import Path
import argparse
from PIL import Image

OUT = Path(__file__).resolve().parents[1] / 'Content' / 'theatre'
def pack(src, names, cols, actors):
    assert cols > 0 and len(names) % cols == 0
    rows = len(names) // cols
    sheet = Image.open(src).convert('RGBA' if actors else 'RGB')
    w, h = sheet.size
    OUT.mkdir(exist_ok=True)
    for i, name in enumerate(names):
        if name == '-':
            continue
        assert name.replace('_','').isalnum()
        y, x = divmod(i, cols)
        tile = sheet.crop((round(x*w/cols),round(y*h/rows),round((x+1)*w/cols),round((y+1)*h/rows)))
        if actors:
            box = tile.getchannel('A').point(lambda a: 255 if a>90 else 0).getbbox()
            assert box and box[0]>0 and box[2]<tile.width, (name,box,tile.size)
            cut = tile.crop(box)
            scale = min(592/cut.height,490/cut.width)
            cut = cut.resize((round(cut.width*scale),round(cut.height*scale)), Image.LANCZOS)
            tile = Image.new('RGBA',(512,768))
            tile.alpha_composite(cut,((512-cut.width)//2,752-cut.height))
        else:
            tile = tile.crop((3,3,tile.width-3,tile.height-3))
        tile.save(OUT / (('char_' if actors else 'scene_')+name+'.webp'),quality=92,method=4)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('sheet')
    p.add_argument('cols',type=int)
    p.add_argument('names',nargs='+')
    p.add_argument('--actors',action='store_true')
    a = p.parse_args()
    pack(a.sheet, a.names, a.cols, a.actors)
