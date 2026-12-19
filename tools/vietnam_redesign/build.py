"""Generate the chapter inside the shared History Teller content database."""
from stories import *
from itertools import combinations
import random,shutil,sys

chapter='vietnam_redesign'
films={'1','3','5','10','18','23','31','37','48','6','57','66','71','73','80','90','96'}
def localized(*v):
    return dict(zip(languages,v))
def beats():
    out={}
    for path in T.glob('*.beats'):
        for k,*translations in lines(path):
            assert k not in out and len(translations)==3,(path,k)
            out[k]={lang:[p.strip() for p in row.split('/')] for lang,row in zip(languages,translations)}
            assert all(len(q)==3 and all(q) for q in out[k].values()),k
    return out

def build(data,logic=False):
    captions={s['key']:s['captions'] for s in data}
    subs={s['key']:s['subtitles'] for s in data if 'subtitles' in s}
    assert set(subs)==films and all(len(row)==3 and all(len(c)<=80 for c in row) for item in subs.values() for row in item.values())
    if not logic:
        from motion import animate,failed
        assert set(captions)=={s['key'] for s in data}
        assert len(data)==230
    meta=read(C/'chapters.json')
    meta=[c for c in meta if c['id']!=chapter]
    meta.append(dict(id=chapter,number=11,cover='vr_1_s0',icon='leaf.fill',free=False,minAppVersion='5.0.0'))
    assert len(set(m['number'] for m in meta))==len(meta)
    art=collections.defaultdict(list)
    for lang,d in catalog.items():
        for key in list(d):
            if key.startswith(('level.vr_','scene.vr_','char.vr_','event.vr_')):del d[key]
        d['chapter.vietnam_redesign.title']=localized('Вьетнам · Новая история','Việt Nam · Dòng sử Việt','Vietnam · A new telling')[lang]
        d['chapter.vietnam_redesign.subtitle']=localized('От детей дракона и феи до 1913 года','Từ con Rồng cháu Tiên đến năm 1913','From the dragon and the fairy to 1913')[lang]
        d['ui.vr_intro']=localized('Вьетнам','Việt Nam','Vietnam')[lang]
        for j in range(1,13):d['act.vietnam_redesign.'+str(j)]=d['act.vietnam.'+str(j)]
    for k,v in dict(prior='Hãy hoàn thành khung %s trước.',removeActor='Nhầm nhân vật. Bỏ “%s” ×',moveFrame='Nhấn giữ và kéo đến khung %s.',repeatScene='Cảnh này đã đúng chỗ. Hãy chọn cảnh khác.',scene='Hãy đặt cảnh trước.',full='Đã đầy. Chạm vào nhân vật để bỏ.',duplicate='Nhân vật này đã có trong khung.',wait='Chờ cảnh trước kết thúc…').items():
        catalog['vi']['ui.story.'+k]=v
    db={k:[] for k in ('characters','scenes','rules')}
    levels={}
    timeline=[]
    prev_cover=None
    for number,s in enumerate(data,1):
        key=s['key']
        lid='vr_'+key
        pre=lid+'_'
        level='level.'+lid+'.'
        copy=s['copy']
        timeline.append([str(number),lid,s['year'],copy['ru']['title'],copy['vi']['title'],copy['vi']['source'].replace('\n',' ')])
        cast=[pre+'c'+str(i) for i in range(len(s['cast']))]
        scenes=[pre+'s'+str(i) for i in range(4)]
        solution=[dict(scene=scenes[i],characters=[cast[j] for j in group]) for i,group in enumerate(s['team'])]
        for lang,d in catalog.items():
            t=copy[lang];hints=[]
            for field in ('title','goal','intro','epilogue','fact','source'):d[level+field]=t[field]
            for cid,name in zip(cast,t['names']):d['char.'+cid]=name
            for i,sid in enumerate(scenes):
                label=t['scenes'][i]
                d['scene.'+sid]=d['scene.'+sid+'.action']=label
                wrong=localized('Здесь нужна другая сцена.','Cần một cảnh khác.','Choose a different scene.')[lang]
                d['scene.'+sid+'.partial']=t['prompts'][i] if i<3 else wrong
                if i>=3:continue
                idx=str(i)
                d[level+'prompt'+idx]=t['prompts'][i]
                d[level+'place'+idx]=wrong+' '+t['prompts'][i]
                d[level+'move'+idx]=localized('Перенеси в кадр ','Kéo tới khung ','Move to frame ')[lang]+str(i+1)
                hint=label+' — '+', '.join(t['names'][j] for j in s['team'][i])+'.'
                d[level+'cast'+idx]=hint
                hints.append(hint)
                result=captions[key][lang][i] if key in captions else label
                d['event.'+pre+'win'+idx]=result
                if key in films:d[level+'shot'+idx]=subs[key][lang][i]
            d[level+'hint']=' '.join(hints)
        for i,cid in enumerate(cast):
            db['characters'].append(dict(id=cid,name=copy['ru']['names'][i],tags=[cid],emoji='🪷'))
            art['vnr_a'+str(s['cast'][i])].append('char_'+cid)
        clips={}
        for i,sid in enumerate(scenes):
            team=s['team'][i] if i<3 else []
            slots=len(team) or 2
            label=copy['ru']['scenes'][i]
            db['scenes'].append(dict(id=sid,name=label,action=label,slots=slots,tags=[sid],emoji='🏯'))
            art['vnr_bg'+str(s['bg'][i])].append('scene_'+sid)
            link=next((x for x in team if x in s['team'][i-1]),None) if i else None
            for no,group in enumerate(combinations(range(len(cast)),slots)):
                exact=set(group)==set(team)
                for win in ([True,False] if exact and i else [exact]):
                    rid=pre+(f'win{i}' if win else f'alt{i}_{no}')
                    flag=pre+f'done{i}' if win else pre+'miss'
                    bindings=[];effects=[]
                    for x in group:
                        var='v'+str(x)
                        prior=[pre+f'done{i-1}'] if exact and x==link else []
                        bindings.append(dict(var=var,tags=[cast[x]],flags=prior if win else [],notFlags=[] if win else prior))
                        effects.append(dict(type='setFlag',target=var,flag=flag))
                    db['rules'].append(dict(id=rid,priority=30 if win else 10,trigger=dict(sceneTags=[sid],actors=bindings),effects=effects))
                    if not win:
                        for lang,d in catalog.items():
                            d['event.'+rid]=d['ui.story.wait'] if exact else d['scene.'+sid+'.partial']
                    if not logic:
                        clips[rid]=animate(s,i) if win else failed(s,group,exact)
        if not logic:
            # Pose names for board hit testing also reuse the palette object.
            aliases={'vnr_a'+str(sprite):'char_'+pre+'c'+str(j) for j,sprite in enumerate(s['cast'])}
            for clip in clips.values():
                for frame in clip:
                    for part in frame[0]:
                        part[0]=aliases.get(part[0],part[0])
            (C/'films'/f'{lid}.json').write_text(json.dumps(clips,separators=(',',':')))
        rng=random.Random(lid)
        rng.shuffle(scenes)
        if scenes[0]==solution[0]['scene']:scenes.reverse()
        rng.shuffle(cast)
        cover=next(j for j in range(3) if s['bg'][j]!=prev_cover)
        prev_cover=s['bg'][cover]
        levels[lid]=dict(id=lid,epoch=chapter,order=number*10,act=s['act'],panels=3,cover=solution[cover]['scene'],music=s['music'],
             scenes=scenes,characters=cast,solution=solution,goal={'all':[{'flag':{'char':solution[2]['characters'][0],'is':pre+'done2'}}]},factCard=dict(accuracy=s['accuracy']))
    if logic:
        folder=ROOT/'dist/vn-logic'
    else:
        folder=C
        for src,targets in art.items():
            for dst in targets:shutil.copyfile(A/(src+'.webp'),A/(dst+'.webp'))
        # Keep the existing layout of the shared chapter list intact.
        manifest=C/'chapters.json'
        if read(manifest)!=meta:
            raw=manifest.read_text()
            if not any(item['id']==chapter for item in read(manifest)):
                manifest.write_text(raw.rstrip()[:-1].rstrip()+',\n '+json.dumps(meta[-1],ensure_ascii=False)+'\n]\n')
            else:write(manifest,meta)
    for lid,level in levels.items():write(folder/chapter/'levels'/(lid+'.json'),level)
    for k,items in db.items():
        p=C/'rome'/(k+'.json')
        prev=[item for item in read(p) if not item['id'].startswith('vr_')]
        assert len({i['id'] for i in prev+items})==len(prev)+len(items),k
        write(folder/'rome'/p.name,prev+items)
    for lang,d in catalog.items():write(folder/'i18n'/f'{lang}.json',d)
    (folder/chapter/'timeline.tsv').write_text('order\tlevel\tyear\tru\tvi\tsource\n'+''.join('\t'.join(row)+'\n' for row in timeline))
    print(len(levels),'episodes',len(db['rules']),'rules',len(art),'distinct card images')

if __name__=='__main__':build(list(stories()),'--logic' in sys.argv)
