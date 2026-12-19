"""Measure pose bounds using StoryMotion.kt's narrowest canvas (520 x 360)."""
import json
from pathlib import Path
from functools import lru_cache

@lru_cache(None)
def aspect(asset):
    with open('Content/art/'+asset+'.webp','rb') as f:
        b=f.read(32)
    assert b[12:16]==b'VP8X',asset
    return (1+int.from_bytes(b[24:27],'little'))/(1+int.from_bytes(b[27:30],'little'))

def inset(frames):
    return min(260-abs(x-320)-aspect(asset)*h/2
               for frame in frames for asset,x,y,h in frame[0])

def fit(frames):
    distance=260-inset(frames)
    if distance<=252:return
    scale=251/distance
    for frame in frames:
        for p in frame[0]:
            p[1]=round(320+(p[1]-320)*scale)
            p[3]=round(p[3]*scale)

# These actors leave deliberately. All remaining actors stay in view.
exits={'rr_sab_signal':'rr_sab_7','rr_k20_win1':'rr_k_s37',
       'rr_k23_win1':'rr_k_s63','rr_k27_win1':'rr_k_s59'}

def check(key,frames):
    for frame in frames:
        visible=0
        for a,x,y,h in frame[0]:
            if key=='rr_k41_win1' and a=='rr_k_s94' and 360<y<=523:
                continue  # emerge from the tunnel
            assert 0<=y-h<y<=360,(key,a,x,y,h)
            if a==exits.get(key):continue
            assert 260-abs(x-320)-aspect(a)*h/2>=0,(key,a,x,y,h)
            visible+=1
        assert visible,key

if __name__=='__main__':
    total=0
    for level in Path('Content/rome_redesign/levels').glob('rr_*.json'):
        n=int(level.stem[3:])
        if n==1:continue
        clips=json.loads(Path(f'Content/films/rr_{n}.json').read_text())
        for key,frames in clips.items():
            total+=len(frames)
            check(key,frames)
    print(total,'frames')
