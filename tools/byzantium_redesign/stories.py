"""Parse the six editorial files; no writes to the live content tree."""
from pathlib import Path
import collections,json,re
ROOT=Path(__file__).resolve().parents[2]
T=Path(__file__).parent
BASE=ROOT/'Content'
C=ROOT/'dist/byzantium-source'
A=C/'art'
languages=('ru','vi','en')
def read(p):
    return json.loads(p.read_text(encoding='utf-8'))

def write(p,v):
    p.parent.mkdir(exist_ok=True,parents=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')

acts=[
 (324,'Новый Рим','La Mã mới','New Rome'),
 (395,'Два двора','Hai triều đình','Two courts'),
 (492,'Казна и границы','Quốc khố và biên giới','Treasury and frontiers'),
 (532,'Цена могущества','Cái giá của quyền lực','The price of power'),
 (611,'Столица в осаде','Kinh thành bị vây','A city under siege'),
 (717,'Спор об иконах','Tranh cãi về thánh tượng','The icon dispute'),
 (844,'Книги и посольства','Sách và sứ đoàn','Books and envoys'),
 (963,'Кто наследует трон?','Ai sẽ nối ngôi?','Who inherits the throne?'),
 (1057,'Союзники с Запада','Đồng minh phương Tây','Allies from the West'),
 (1143,'Цена союза','Cái giá của liên minh','The price of alliance'),
 (1205,'Империя в изгнании','Đế quốc lưu vong','An empire in exile'),
 (1321,'Последние поколения','Những thế hệ cuối cùng','The last generations')]
def act_name(num,lang):
    return ['Акт ','Hồi ','Act '][languages.index(lang)]+('I II III IV V VI VII VIII IX X XI XII'.split()[num-1])+' · '+acts[num-1][1+languages.index(lang)]

def parse(rows):
    key,year,source,cast,bg,team,codes=map(str.strip,rows[0].split('|'))
    cast,bg=([int(i) for i in v.split()] for v in (cast,bg))
    team=[list(map(int,q)) for q in team.split()]
    codes=codes.split()
    assert len(cast)==len(set(cast)) in (3,4) and set(cast)<=set(range(64)),cast
    assert len(bg)==len(set(bg))==4 and set(bg)<=set(range(63)),bg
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
    act=act_name(sum(int(year)>=r[0] for r in acts),'ru')
    solemn=bool({'mourn','flee','fire','sword','bow'} & set(codes))
    music='tension' if solemn or 'argue' in codes else 'ceremony' if 'sign' in codes or 'vote' in codes else 'romance'
    return dict(key=key,year=year,act=act,cast=cast,bg=bg,team=team,codes=codes,copy=copy,captions=captions,
                music='italy_'+music,voice='sigh' if solemn else 'wow',accuracy='legend' if year=='?' else 'simplification')

def uid(ch,number):
    # The number in the author file is permanent. Position comes from file order.
    assert 0<number<1000
    return str('abcdef'.index(ch)*1000+number)

def stories(partial=False,blocks='abcdef'):
    prev=324
    for ch in blocks:
        p=T/(ch+'.txt')
        if partial and not p.exists():continue
        rows=[l.strip() for l in p.read_text().splitlines() if l.strip()]
        if not partial:assert rows and len(rows)%4==0,ch
        seen=set()
        for i in range(len(rows)//4):
            chunk=rows[i*4:i*4+4]
            try:
                s=parse(chunk)
                k=uid(ch,int(s['key']))
                assert k not in seen
                seen.add(k)
                s['key']=k
                if ch=='f' and s['year']=='1204':s['act']=act_name(11,'ru')
                assert prev<=int(s['year'])<=1453,(prev,s['year'])
                prev=int(s['year'])
            except Exception as exc:
                if partial:
                    print('ERROR',ch,i+1,str(exc)[:155])
                    continue
                raise ValueError(f'{ch} #{i+1}') from exc
            from stage import direct
            yield direct(s)

if __name__=='__main__':
    data=list(stories(True))
    print(len(data),'valid episodes')
