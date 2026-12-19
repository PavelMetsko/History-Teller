"""Vietnam editorial sources. A stable key survives insertions between old beats."""
from pathlib import Path
import collections,json,re

ROOT=Path(__file__).resolve().parents[2]
T=Path(__file__).parent
C=ROOT/'Content'
A=C/'art'
languages=('ru','vi','en')
def read(p):
    return json.loads(p.read_text(encoding='utf-8'))

def write(p,v):
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')

old=sorted(map(read,(C/'vietnam/levels').glob('*.json')),key=lambda x:x['order'])
actors=list(dict.fromkeys(c for l in old for c in l['characters']))
order=[1,2,3,4,7,5,*range(8,49),6,*range(49,97)]
assert len(set(order))==len(order)==len(old)==96 and len(actors)==325
assert actors[0]=='lac_long_quan_vn' and actors[324]=='darles_vn'
catalog={lang:read(C/f'i18n/{lang}.json') for lang in languages}
renames={
 'char.phung_hai_vn':'Phùng Hải, em trai',
 'char.quang_so_khach_vn':'Đô hộ Quang Sở Khách',
 'char.ngot_luong_vn':'Ngột Lương Hợp Thai',
 'scene.latouche_sails_vn':'Tàu rời bến Nhà Rồng',
 'scene.cau_giay_1873_vn':'Trận Cầu Giấy năm 1873',
 'scene.cau_giay_1883_vn':'Trận Cầu Giấy năm 1883',
}
batches=[1,19,34,49,66,81]
def lines(path):
    for line in path.read_text().splitlines():
        if line.strip():
            yield [s.strip() for s in line.split('|')]

def load_base():
    goals={}
    for file in T.glob('*.goals'):
        for index,*text in lines(file):
            assert len(text)==3,(file,index)
            goals[int(index)]=dict(zip(languages,text))
    bgs=[list(map(int,l.split())) for l in (T/'base.bg').read_text().splitlines()]
    result={}
    for batch in batches:
        for index,lang,year,*text in lines(T/f'{batch}.txt'):
            n=int(index)
            assert len(text)==6,(n,lang,text)
            src=old[n-1]
            cast=[actors.index(a) for a in src['characters']]
            used=[p['scene'] for p in src['solution']]
            extra=next(s for s in src['scenes'] if s not in used)
            team=[[src['characters'].index(a) for a in p['characters']] for p in src['solution']]
            # The poet is the thread connecting his work and the later interpretation.
            if n==64:team[0].append(src['characters'].index('doan_thi_diem_vn'))
            bg=bgs[n-1].copy()
            bg.append(next(x for x in [18,23,34,6,26,12] if x not in bg))
            story=result.setdefault(n,dict(key=str(n),after=n,year=year,cast=cast,bg=bg,team=team,copy={},accuracy=src['factCard']['accuracy'],music=src['music']))
            assert year==story['year'] and lang not in story['copy'],(n,lang)
            t=catalog[lang]
            def tr(k):
                if lang=='vi' and k in renames:return renames[k]
                return t[k]
            p='level.'+src['id']+'.'
            names=[tr('char.'+a) for a in src['characters']]
            labels=[tr('scene.'+s) for s in used+[extra]]
            if n==68:labels[1]=dict(ru='Флот в дельте Меконга',vi='Thủy quân vào đồng bằng',en='Fleet in the Mekong Delta')[lang]
            if n==76:labels[2]=dict(ru='Надел и буйвол',vi='Ruộng và trâu',en='Land and a buffalo')[lang]
            if n==40:labels[0]=dict(ru='Учитель и ученик',vi='Thầy và trò',en='Teacher and pupil')[lang]
            story['copy'][lang]=dict(title=tr(p+'title'),goal=goals.get(n,{}).get(lang,tr(p+'goal')),intro=text[0],epilogue=text[1],fact=text[2],prompts=text[3:],source=tr(p+'source'),names=names,scenes=labels)
    assert set(result)==set(order)-{95,96}
    return result

def load_extra():
    extra=collections.defaultdict(list)
    for batch in batches:
        path=T/f'{batch}.extra'
        if not path.exists():continue
        for block in re.split(r'\n\s*\n',path.read_text().strip()):
            header,*translations=block.splitlines()
            index,year,source,actorspec,plan=[s.strip() for s in header.split('|')]
            n=int(index)
            key=str(n) if n in (95,96) and not extra[n] else f'{n}x{len(extra[n])+1}'
            cast=list(map(int,actorspec.split(',')))
            bg=[];team=[]
            for item in plan.split(','):
                scene,ids=item.strip().split(':')
                bg.append(int(scene))
                if ids!='x':team.append(list(map(int,ids)))
            assert len(team)==3 and len(bg)==4,header
            copy={}
            for row in translations:
                lang,title,goal,intro,epilogue,fact,names,labels,prompts=[s.strip() for s in row.split('|')]
                split=lambda s:[p.strip() for p in s.split('/')]
                copy[lang]=dict(title=title,goal=goal,intro=intro,epilogue=epilogue,fact=fact,names=split(names),scenes=split(labels),prompts=split(prompts),source=source)
            music='battle' if set(bg[:3]) & {7,15,25,29,41,48,57,73,75,78,86} else 'ceremony' if bg[-2] in {4,31,34,45,56,62,65,76,81} else 'tension'
            extra[n].append(dict(key=key,after=n,year=year,cast=cast,bg=bg,team=team,copy=copy,accuracy='legend' if key in {'3x1','3x2','7x1','57x3'} else 'simplification',music='vietnam_'+music))
    return extra

def validate(s):
    k=s['key']
    assert s['year']=='?' or 0!=int(s['year'])<=1913,k
    assert len(set(s['bg']))==4 and all(0<=i<117 for i in s['bg']),k
    assert len(set(s['cast']))==len(s['cast']) and all(0<=i<325 or i in range(412,416) or i in range(428,432) for i in s['cast']),k
    for i,team in enumerate(s['team']):
        assert 1<=len(team)<=3 and len(set(team))==len(team) and min(team)>=0 and max(team)<len(s['cast']),(k,team)
        if i:assert set(team)&set(s['team'][i-1]),(k,s['team'])
    assert set(s['copy'])==set(languages),k
    for lang,t in s['copy'].items():
        for key,count in [('names',len(s['cast'])),('scenes',4),('prompts',3)]:
            assert len(t[key])==count and all(t[key]) and len(set(t[key]))==count,(k,lang,key,t[key])
        assert all(t.values()),(k,lang,t)

def stories():
    from build import beats
    from importlib import import_module
    from bisect import bisect_left
    captions=beats()
    subs={k:{lang:[c.strip() for c in line.split('/')] for lang,line in zip(languages,rows)} for k,*rows in lines(T/'subtitles.txt')}
    # Freeze the original review numbers so inserting a story cannot retarget edits.
    reviewed=(T/'review-order.txt').read_text().splitlines()
    assert len(reviewed)==len(set(reviewed))==230
    numbers={key:i for i,key in enumerate(reviewed,1)}
    from motion import directions
    base=load_base()
    extra=load_extra()
    assert set(extra).issubset(order)
    for n in order:
        for s in ([base[n]] if n in base else []) + extra[n]:
            # The sword legend belongs with Lam Son, not with the Hung kings.
            act=old[47 if n==6 else 6 if n==5 else n-1]['act']
            s['act']=act
            number=numbers.get(s["key"])
            if number is not None:
                module='fix_'+'abcdef'[bisect_left([39,78,116,154,192,230],number)]
                import_module(module).apply(number,s,captions,subs,directions)
            s['captions']=captions[s['key']]
            if s['key'] in subs:s['subtitles']=subs[s['key']]
            # Avoid assigning a new identity to the same face on consecutive boards.
            replacements={
                '15x1':{49:412,51:413},
                '93x1':{314:414,313:415,315:428},
                '94x1':{314:298,315:297},
                '95':{314:430,227:429},
                '96':{227:429,300:431},
            }
            swap=replacements.get(s['key'],{})
            s['cast']=[swap.get(c,c) for c in s['cast']]
            # A waterline fills the foreground in the staged boat scenes.
            water={'18':{1:99,2:100},'37':{0:99,1:100,2:101},'23':{2:103},
                   '6':{0:106,2:102},'80':{0:104},'73':{0:105}}
            for slot,bg in water.get(s['key'],{}).items():s['bg'][slot]=bg
            for i,code in enumerate(directions[s['key']]):
                if code not in ('sail','ship','fire','steam') or s['bg'][i]>=99:continue
                if (s['key'],i) in {('85x1',1),('3x2',2),('50x2',2),('78x3',2)}:continue
                water_choices={'sail':[106,102,107],'ship':[100,104,107],'steam':[104,107,106],'fire':[105,101]}
                target=next(b for b in water_choices[code] if b not in s['bg'])
                s['bg'][i]=target
            # Dedicated art keeps the island, riverbank, bridge and stage distinct.
            setting={'3x2':{2:108},'50x2':{2:109},'78x3':{2:110},'70':{1:111},
                     '94x1':{1:112,2:113},'96':{2:114},'63x1':{1:115},
                     '6x1':{2:116},'71x1':{2:116},'21x1':{1:116}}
            for slot,bg in setting.get(s['key'],{}).items():s['bg'][slot]=bg
            validate(s)
            yield s
    assert set(numbers).issubset(captions), "missing reviewed captions"

if __name__=='__main__':
    data=list(stories())
    print(len(data),'stories')
