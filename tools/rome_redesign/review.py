"""Audit the playable chapter and its packaged movies, independent of authoring batches."""
from pathlib import Path
import json, subprocess, sys
from collections import Counter
from check_frames import check
from chronology import check_timeline

def read(path):
    return json.loads(Path(path).read_text())

m=read('dist/rr-preview/manifest.json')
langs=[read(f'Content/i18n/{lang}.json') for lang in ('ru','en')]
levels=next(c['levels'] for c in m['chapters'] if c['id']=='rome_redesign')
assert levels == [f'rr_{i}' for i in range(1,241)]
check_timeline(levels, langs)
titles=[Counter(),Counter()]
films=frames=0
for number,lid in enumerate(levels,1):
    level=read(f'Content/rome_redesign/levels/{lid}.json')
    prefix='level.'+lid+'.'
    files=m['levelFiles'][lid]
    movie='films/'+lid+'.mp4'
    for j,catalog in enumerate(langs):
        titles[j][catalog[prefix+'title']]+=1
        for key in ('title','intro','goal','fact','epilogue','hint','source'):
            assert catalog.get(prefix+key,'').strip(),(lid,j,key)
        subs={k[len(prefix):] for k,v in catalog.items() if k.startswith(prefix+'shot') and v.strip()}
        count=(4 if number==1 else 6) if movie in files else 0
        assert subs == {f'shot{i}' for i in range(count)},(lid,j,subs)
        for i,panel in enumerate(level['solution']):
            for key in (('prompt','place','move') if number>=5 else ('place',)):
                assert catalog.get(prefix+key+str(i)),(lid,j,key,i)
            for actor in panel['characters']:
                assert catalog.get('char.'+actor),actor
            assert catalog.get('scene.'+panel['scene']),panel['scene']
    timeline='films/'+lid+'.json'
    if timeline in files:
        for name,clip in read('Content/'+timeline).items():
            frames+=len(clip)
            check(name,clip)
    if movie in files:
        films+=1
        if '--decode' in sys.argv:
            path='Content/'+movie
            types=subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type','-of','csv=p=0',path]).decode().split()
            assert 'video' in types and 'audio' in types,path
            subprocess.run(['ffmpeg','-threads','2','-v','error','-xerror','-i',path,'-f','null','-'],check=True)
            print('Decoded',lid,flush=True)
for title in titles:
    assert len(title)==len(levels),[(s,n) for s,n in title.items() if n>1]
print(len(levels),'levels',films,'movies',frames,'frames')
