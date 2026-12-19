"""Audit the local delivery objects, including timelines as decoded by Android."""
import math,hashlib,subprocess
from stories import *
from build import chapter,films
from motion import directions

pack=ROOT/'dist/vn-preview'
m=read(pack/'manifest.json')
data=list(stories())
levels=['vr_'+s['key'] for s in data]
assert len(levels)==len(set(levels))==230
assert len(m['chapters'])==1 and m['chapters'][0]['levels']==levels
assert not set(levels).intersection(m['disabled'])
assert set(directions)=={s['key'] for s in data}
assert levels[-1]=='vr_96' and data[-1]['year']=='1913'
assert len(list((C/chapter/'levels').glob('*.json')))==len(levels)
anchors={'55x1':('пять лет назад','năm năm trước','five years'),'83':('1863',)*3,'91':('до открытия','trước khi','before the bridge')}
previous=None
for s in data:
    if s['year']=='?':continue
    year=int(s['year'])
    if previous and year<previous:
        for l,cue in zip(languages,anchors[s['key']]):
            assert cue in s['copy'][l]['intro'].lower(),(s['key'],l,cue)
    previous=year
acts=[a['act'] for a in data]
assert len(set(acts))==12 and sum(a!=b for a,b in zip(acts,acts[1:]))==11
def file(k):return pack/'f'/m['files'][k]['h']
def fetch(k):return read(file(k))
for path,ref in m['files'].items():
    raw=file(path).read_bytes()
    assert len(raw)==ref['s'] and hashlib.sha256(raw).hexdigest()==ref['h'],path
    if path.startswith('art/'):assert raw[8:12]==b'WEBP',path
for name in ('characters','rules','scenes'):
    assert fetch('content/'+name+'.json')==read(C/'rome'/(name+'.json'))
texts=[fetch(f'content/i18n/{lang}.json') for lang in languages]
for lang,d in zip(languages,texts):
    assert d==catalog[lang]
    assert len({d[f'level.{k}.title'] for k in levels})==230
    assert all(d['ui.story.'+field] for field in ('prior','removeActor','moveFrame','repeatScene','scene','full','duplicate','wait'))
index=fetch('content/index/'+chapter+'.json')
assert list(index)==['content/levels/'+k+'.json' for k in levels]
rules=collections.defaultdict(set)
for rule in fetch('content/rules.json'):
    if rule['id'].startswith('vr_'):
        rules[rule['id'].rsplit('_',1)[0] if '_win' in rule['id'] else rule['id'].split('_alt')[0]].add(rule['id'])
covers=[m['files'][key]['h'] for key in m['chapterCovers'][chapter]]
assert len(covers)==230 and all(a!=b for a,b in zip(covers,covers[1:]))
dims={}
def ratio(a):
    if a not in dims:
        b=file(a).read_bytes()
        assert b[12:16]==b'VP8X',a
        w,h=[int.from_bytes(b[i:i+3],'little')+1 for i in (24,27)]
        dims[a]=w/h
    return dims[a]
frames=0
movies=0
for n,lid in enumerate(levels,1):
    lv=fetch(f'content/levels/{lid}.json')
    assert lv==json.loads(index[f'content/levels/{lid}.json'])==read(C/chapter/'levels'/f'{lid}.json')
    assert lv['order']==10*n and len(lv['solution'])==3
    keys=set(m['levelFiles'][lid])
    for actor in lv['characters']:assert f'art/char_{actor}.webp' in keys
    for scene in lv['scenes']:assert f'art/scene_{scene}.webp' in keys
    clips=fetch('films/'+lid+'.json')
    assert set(clips)==rules[lid],lid
    for rid,clip in clips.items():
        assert clip and all(d['event.'+rid] for d in texts)
        frames+=len(clip)
        for frame in clip:
            assert frame[0]
            for a,x,y,h,sign,angle in frame[0]:
                asset=f'art/{a}.webp'
                assert asset in keys and sign in (-1,1) and h>0
                half=h*ratio(asset)*.5
                t=math.radians(angle)
                for u,v in ((-half,0),(half,0),(-half,-h),(half,-h)):
                    X=x+math.cos(t)*u-math.sin(t)*v
                    Y=y+math.sin(t)*u+math.cos(t)*v
                    assert 60<=X<=580 and 0<=Y<=360,(rid,a,X,Y)
    movie='films/'+lid+'.mp4'
    assert (movie in keys)==(lid[3:] in films)
    for d in texts:
        p='level.'+lid+'.'
        for field in ('intro','goal','fact','epilogue','title','hint','source','prompt','place','cast','move'):
            for j in ('0','1','2') if field in ('prompt','place','cast','move') else ('',):
                assert d[p+field+j].strip()
        for j in range(3):
            assert (p+'shot'+str(j) in d)==(movie in keys)
        for field in ('intro','fact','goal'):
            assert not re.search(r'\b(191[4-9]|19[2-9]\d|20\d\d)\b',d[p+field]),(lid,field)
    if movie in keys:
        movies+=1
        info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type:format=duration','-of','json',file(movie)]))
        assert {k['codec_type'] for k in info['streams']}=={'audio','video'}
        assert abs(float(info['format']['duration'])-14.4)<.1
        subprocess.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',file(movie),'-f','null','-'],check=True)
assert movies==len(films)
def size(paths):
    return sum({m['files'][k]['h']:m['files'][k]['s'] for k in paths}.values())
print(len(levels),'levels,',len(levels)-1,'transitions,',movies,'movies,',frames,'frames')
print('Unique chapter bytes',size(m['chapterFiles'][chapter]),'core',size(m['core']),'map',file('content/index/'+chapter+'.json').stat().st_size)
