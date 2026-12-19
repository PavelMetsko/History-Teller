"""Compiler for three-panel chapters, run from a country build entry point."""
from pathlib import Path
from itertools import combinations
import random,collections,json

def prepare(config):
    C,A,BASE=config.C,config.A,config.BASE
    read,write=config.read,config.write
    chapter,prefix,art_id=config.chapter,config.prefix,config.art_id
    # Keep the original chapter, purchase catalog and CDN data untouched.
    for folder in ('films','art','i18n','rome',chapter+'/levels'):
        (C/folder).mkdir(exist_ok=True,parents=True)
    for folder in ('audio','ads.json','demo.json','disabled.json'):
        if not (C/folder).exists():(C/folder).symlink_to(BASE/folder)
    for item in (BASE/'art').glob('*.webp'):
        dest=A/item.name
        if not dest.exists() and not item.name.startswith(('char_'+prefix,'scene_'+prefix,art_id)):
            dest.symlink_to(item)
    for p in (BASE/'i18n').glob('*.json'):
        if p.stem not in config.languages and not (C/'i18n'/p.name).exists():(C/'i18n'/p.name).symlink_to(p)
    for folder in BASE.glob('*/levels'):
        if folder.parent.name!=chapter and not (C/folder.parent.name/'levels').exists():
            (C/folder.parent.name).mkdir(exist_ok=True)
            (C/folder.parent.name/'levels').symlink_to(folder)
    meta=read(BASE/'chapters.json')
    record=next(c for c in meta if c['id']==chapter)
    record.update(cover=prefix+'1_s1')
    write(C/'chapters.json',meta)

def compile_chapter(config,data,logic=False):
    C,A,BASE=config.C,config.A,config.BASE
    read,write=config.read,config.write
    chapter,prefix,art_id=config.chapter,config.prefix,config.art_id
    films,languages=config.films,config.languages
    def localized(*values):return dict(zip(languages,values))
    if not logic:
        prepare(config)
        from motion import animate,failed
    captions={s['key']:s['captions'] for s in data}
    subs={k:captions[k] for k in films}
    for key in films:
        for lang,row in subs[key].items():
            for line in row:assert len(line)<=80,(key,lang,line)
    catalog={lang:read(BASE/f'i18n/{lang}.json') for lang in languages}
    for lang,d in catalog.items():
        d[f'chapter.{chapter}.subtitle']=config.subtitle[lang]
        for j in range(1,len(config.acts)+1):d[f'act.{chapter}.{j}']=config.act_name(j,lang)
    art=collections.defaultdict(list)
    db={k:[] for k in ('characters','scenes','rules')}
    levels={}
    timeline=[]
    prev_cover=None
    for number,s in enumerate(data,1):
        key=s['key']
        lid=prefix+key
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
            db['characters'].append(dict(id=cid,name=copy['ru']['names'][i],tags=[cid],emoji='👤'))
            art[art_id+'a'+str(s['cast'][i])].append('char_'+cid)
        clips={}
        for i,sid in enumerate(scenes):
            team=s['team'][i] if i<3 else []
            slots=len(team) or 2
            label=copy['ru']['scenes'][i]
            db['scenes'].append(dict(id=sid,name=label,action=label,slots=slots,tags=[sid],emoji='🏛️'))
            art[art_id+'bg'+str(s['bg'][i])].append('scene_'+sid)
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
            aliases={art_id+'a'+str(sprite):'char_'+pre+'c'+str(j) for j,sprite in enumerate(s['cast'])}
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
    folder=config.logic_dir if logic else C
    if not logic:
        for src,targets in art.items():
            for dst in targets:
                path=A/(dst+'.webp')
                if path.is_symlink() and path.readlink()!=Path(src+'.webp'):path.unlink()
                if not path.exists():path.symlink_to(src+'.webp')
                assert path.is_symlink() and path.resolve()==A/(src+'.webp'),path
    for lid,level in levels.items():write(folder/chapter/'levels'/(lid+'.json'),level)
    for k,items in db.items():
        p=BASE/'rome'/(k+'.json')
        prev=read(p)
        assert len({i['id'] for i in prev+items})==len(prev)+len(items),k
        write(folder/'rome'/p.name,prev+items)
    for lang,d in catalog.items():write(folder/'i18n'/f'{lang}.json',d)
    (folder/chapter/'timeline.tsv').write_text('order\tlevel\tyear\tru\tvi\tsource\n'+''.join('\t'.join(row)+'\n' for row in timeline))
    print(len(levels),'episodes',len(db['rules']),'rules',len(art),'distinct card images')
