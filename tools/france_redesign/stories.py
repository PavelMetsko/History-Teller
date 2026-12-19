"""Parse the six editorial files; no writes to the live content tree."""
from pathlib import Path
import collections,json,re
ROOT=Path(__file__).resolve().parents[2]
T=Path(__file__).parent
BASE=ROOT/'Content'
C=ROOT/'dist/france-source'
A=C/'art'
languages=('ru','vi','en')
def read(p):
    return json.loads(p.read_text(encoding='utf-8'))

def write(p,v):
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')

acts=[
 (1,'Галлия и Рим','Xứ Gaul và La Mã','Gaul and Rome'),
 (25,'Королевства франков','Các vương quốc Frank','The Frankish kingdoms'),
 (39,'Карл и его наследники','Charlemagne và những người kế vị','Charlemagne and his heirs'),
 (56,'Первые Капетинги','Các vua Capet đầu tiên','The early Capetians'),
 (77,'Власть короля','Quyền lực của nhà vua','Royal power'),
 (91,'Столетняя война','Chiến tranh Trăm Năm','The Hundred Years’ War'),
 (115,'Возрождение и вера','Phục hưng và tôn giáo','Renaissance and religion'),
 (135,'Век Бурбонов','Thế kỷ của nhà Bourbon','The Bourbon century'),
 (153,'От Версаля к революции','Từ Versailles đến cách mạng','From Versailles to revolution'),
 (174,'Республика и империя','Cộng hòa và đế chế','Republic and empire'),
 (191,'Век переворотов','Thế kỷ biến động','A century of upheaval'),
 (211,'Третья республика','Nền Cộng hòa thứ ba','The Third Republic')]
def act_name(num,lang):
    return ['Акт ','Hồi ','Act '][languages.index(lang)]+('I II III IV V VI VII VIII IX X XI XII'.split()[num-1])+' · '+acts[num-1][1+languages.index(lang)]

def parse(rows):
    key,year,source,cast,bg,team,codes=map(str.strip,rows[0].split('|'))
    cast,bg=([int(i) for i in v.split()] for v in (cast,bg))
    team=[list(map(int,q)) for q in team.split()]
    codes=codes.split()
    assert len(cast)==len(set(cast)) in (3,4) and set(cast)<=set(range(112)),cast
    assert len(bg)==len(set(bg))==4 and set(bg)<=set(range(90)),bg
    assert len(team)==len(codes)==3 and all(1<=len(x)<=3 and len(x)==len(set(x)) for x in team),team
    assert all(set(a)&set(b) for a,b in zip(team,team[1:])) and set(sum(team,[]))==set(range(len(cast))),team
    copy={}; captions={}
    for row in rows[1:]:
        lang,title,intro,goal,names,places,prompts,results,question,fact=map(str.strip,row.split('|'))
        names,places,prompts,results=([x.strip() for x in q.split('/')] for q in (names,places,prompts,results))
        assert len(set(names))==len(names)==len(cast) and len(places)==len(set(places))==4,(names,places)
        assert len(prompts)==len(results)==3 and all(names+places+prompts+results),row
        assert all([title,intro,goal,question,fact,source])
        assert len(intro)<=215,(lang,'intro',len(intro))
        assert max(map(len,results))<=79,(lang,'caption',max(map(len,results)))
        copy[lang]=dict(title=title,intro=intro,goal=goal,names=names,scenes=places,prompts=prompts,epilogue=question,fact=fact,source=source)
        captions[lang]=results
    assert set(copy)==set(languages)
    n=int(key)
    act=act_name(sum(n>=r[0] for r in acts),'ru')
    solemn=bool({'mourn','flee','fire'} & set(codes))
    music='tension' if solemn or 'argue' in codes else 'ceremony' if 'sign' in codes or 'vote' in codes else 'romance'
    return dict(key=key,year=year,act=act,cast=cast,bg=bg,team=team,codes=codes,copy=copy,captions=captions,
                music='france_'+music,voice='sigh' if solemn else 'wow',accuracy='legend' if year=='?' else 'simplification')

def original_stories(partial=False):
    prev=-1000000
    for j,ch in enumerate('abcdef'):
        p=T/(ch+'.txt')
        if partial and not p.exists():continue
        rows=[l.strip() for l in p.read_text().splitlines() if l.strip()]
        if not partial:assert len(rows)==152,(ch,len(rows))
        for i in range(len(rows)//4):
            chunk=rows[i*4:i*4+4]
            n=j*38+i+1
            try:
                s=parse(chunk)
                assert int(s['key'])==n
                if s['year']!='?':
                    assert prev<=int(s['year'])<=1913,(prev,s['year'])
                    prev=int(s['year'])
            except Exception as exc:
                if partial:
                    print('ERROR',ch,n,str(exc)[:155])
                    continue
                raise ValueError(f'{ch} #{n}') from exc
            from stage import direct
            yield direct(s)

def stories(partial=False):
    import sys
    if str(T.parent) not in sys.path:
        sys.path.insert(0, str(T.parent))
    from chapter_additions import insert_stories
    base = list(original_stories(partial))
    path = T/'additions.txt'
    if path.exists():
        yield from insert_stories(base, path, parse, 'france')
    else:
        yield from base

if __name__=='__main__':
    data=list(stories(True))
    print(len(data),'valid episodes')
