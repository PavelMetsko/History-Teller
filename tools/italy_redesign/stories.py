"""Parse the six editorial files; no writes to the live content tree."""
from pathlib import Path
import collections,json,re
ROOT=Path(__file__).resolve().parents[2]
T=Path(__file__).parent
BASE=ROOT/'Content'
C=ROOT/'dist/italy-source'
A=C/'art'
languages=('ru','vi','en')
def read(p):
    return json.loads(p.read_text(encoding='utf-8'))

def write(p,v):
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')

acts=[
 (1,'После падения империи','Sau khi đế quốc sụp đổ','After the fall of the empire'),
 (20,'Лангобарды и франки','Người Lombard và người Frank','Lombards and Franks'),
 (39,'Между морем и Альпами','Giữa biển và dãy Alps','Between the sea and the Alps'),
 (56,'Замки и вольные города','Lâu đài và thành phố tự do','Castles and free cities'),
 (77,'Император и папа','Hoàng đế và giáo hoàng','Emperor and pope'),
 (94,'Кто управляет городом?','Ai cai quản thành phố?','Who governs the city?'),
 (115,'Мастера Возрождения','Các bậc thầy Phục Hưng','Masters of the Renaissance'),
 (136,'Итальянские войны','Các cuộc chiến tranh Ý','The Italian Wars'),
 (153,'Испания и Рим','Tây Ban Nha và Roma','Spain and Rome'),
 (168,'Наука и реформы','Khoa học và cải cách','Science and reform'),
 (191,'Путь к объединению','Con đường thống nhất','The road to unification'),
 (212,'Королевство Италия','Vương quốc Ý','Kingdom of Italy')]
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
                music='italy_'+music,voice='sigh' if solemn else 'wow',accuracy='legend' if year=='?' else 'simplification')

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
        yield from insert_stories(base, path, parse, 'italy')
    else:
        yield from base

if __name__=='__main__':
    data=list(stories(True))
    print(len(data),'valid episodes')
