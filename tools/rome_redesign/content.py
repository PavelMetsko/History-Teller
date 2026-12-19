import json,subprocess,random
from pathlib import Path
C=Path('Content')
data=json.loads(subprocess.check_output(['node','tools/rome_redesign/render.js','json']))
def dump(obj):return json.dumps(obj,ensure_ascii=False,indent=1)
def extend(path,rows):
 s=path.read_text().rstrip()
 old=json.loads(s)
 if path.name!='chapters.json':
  s=dump([x for x in old if not x['id'].startswith('rr_')])
  old=json.loads(s)
 rows=[r for r in rows if r['id'] not in {x['id'] for x in old}]
 if rows:path.write_text(s[:-1].rstrip()+',\n'+dump(rows)[2:]+'\n')
def catalog(lang,add):
 path=C/'i18n'/(lang+'.json')
 s=path.read_text().rstrip()
 old=json.loads(s)
 for k in add:old.pop(k,None)
 s=dump(old);new=add
 if new:path.write_text(s[:-1].rstrip()+',\n'+dump(new)[2:]+'\n')
epoch='rome_redesign'
extend(C/'chapters.json',[dict(id=epoch,number=10,cover='rr_hill',icon='building.columns.fill',free=True,minAppVersion='4.0.4')])
act='Легенды царского Рима'
ru={'chapter.rome_redesign.title':'Древний Рим — редизайн','chapter.rome_redesign.subtitle':'От основания города до падения Альбы','act.rome_redesign.1':act}
chars=[];scenes=[];rules=[]
aliases={'claim':('Спор','hill','оспорить'), 'wrath':('Расправа','wall','покарать'), 'guest':('Гости','show','прийти'), 'arms':('Оружие','temple','сложить меч'), 'first':('Схватка','arena','вступить в бой')}
for alias,(name,base,verb) in aliases.items():
 key='rr_'+alias
 scenes.append(dict(id=key,name=name,tags=[key],slots=2,emoji='🏛️',action=verb))
 ru['scene.'+key]=name;ru['scene.'+key+'.action']=verb
data['cast']['v']=['Старейшина','']
data['cast']['f']=['Отец','']
for k,(name,_) in data['cast'].items():
 key='rr_'+k
 chars.append(dict(id=key,name=name,tags=[key],emoji='🏺'))
 ru['char.'+key]=name
verbs='основать|увидеть знак|перепрыгнуть|открыть|пригласить|собрать войско|разделить власть|сразиться|сторговаться|расплатиться|остановить бой|закрыть двери|избрать|победить|бежать|подарить|вернуться|обжаловать|разрушить|переселиться'.split('|')
for (k,(name,_)),verb in zip(data['places'].items(),verbs):
 key='rr_'+k
 scenes.append(dict(id=key,name=name,tags=[key],slots=2,emoji='🏛️',action=verb))
 ru['scene.'+key]=name;ru['scene.'+key+'.action']=verb
# Each encounter passes a state to a participant in the next panel.
stories=[
('Рем видит птиц первым, но Ромул оспаривает его победу','av:e hill:re claim:er','honored honored at_war','Рем выбрал Авентин. Ромул следил за небом на Палатине. Для спора нужны оба брата.','Римляне традиционно датировали основание города 21 апреля 753 года до н. э.'),
('Рем нарушает границу, и Ромул остаётся единственным царём','hill:r wall:er wrath:re','crowned plotting dead','Сначала обозначь границу на Палатине. Рем прыгает через стену на глазах брата. Расправа последует за прыжком.','Ливий сохранил сразу два рассказа о смерти Рема.'),
('Дай беглецу убежище и собери первый сенат','gate:r road:pr court:rv','honored settled backed','Открой ворота, встреть беглеца на дороге и пригласи старейшину на совет.','Слово «сенат» родственно латинскому senex — «старик».'),
('Пусть праздник Ромула приведёт к походу Тация','guest:s show:rs camp:ts','honored grieving at_war','Сабинянка идёт на игры. После встречи с Ромулом её судьба заставит Тация собрать войско.','Праздник Консуалии римляне связывали с конными состязаниями.'),
('Впусти Тация в крепость ценой жизни Тарпеи','gold:at gate:at pass:ta','plotting backed dead','Сначала договорись о золоте. За воротами Таций заплатит за сделку.','Слева воины носили и золотые браслеты, и тяжёлые щиты.'),
('Останови битву и сделай Тация соправителем Ромула','war:rt line:st hall:tr','at_war backed crowned','Пусть цари сойдутся на поле боя. Сабинянка должна остановить Тация между армиями.','По Ливию, после примирения тридцать римских курий получили имена сабинянок.'),
('Избери Нуму и закрой двери Януса в знак мира','court:n arms:wn temple:n','crowned backed honored','После совета приведи к новому царю воина. Последний обряд Нума совершает один.','Сабинянин Нума, по преданию, жил в городе Куры.'),
('Раздели трёх Куриациев и приведи Горация к победе','first:ch road:h arena:hc','at_war fugitive defeated','В первом поединке участвуют обе семьи. Для ложного бегства нужен только Гораций.','Оба рода, согласно преданию, выставили на бой братьев-тройняшек.'),
('Сестра узнаёт плащ жениха, а Горация оправдывают','loom:dc home:hd trial:hf','beloved dead honored','В ткацкой встречаются жених и невеста. У ворот брат встретит сестру, а на суде — отца.','Звезда на плаще — деталь мультфильма. Ливий пишет о плаще, который девушка соткала сама.'),
('Покажи измену Меттия и переселение альбанцев в Рим','war:mu alba:ub rome:b','at_war exiled settled','Меттий покидает Тулла в бою. Царь высылает жительницу Альбы, ей предстоит найти новый дом.','Среди родов, которые Ливий выводит из Альбы, были Юлии — род Юлия Цезаря.')]
for num,(L,(goal,seq,effects,hint,extra)) in enumerate(zip(data['levels'],stories),1):
 lid='rr_'+str(num)
 labels=['title','period','source','intro','outcome','legacy','next']
 txt=dict(zip(labels,L))
 txt.update(goal=goal,hint=hint,extra=extra,source='Тит Ливий, «История Рима», I, '+L[2],intro=L[1]+' · Легенда\n\n'+L[3],fact='Что произошло?\n'+L[4]+'\n\nНа что это повлияло?\n'+L[5]+'\n\nЛюбопытная деталь\n'+extra+'\n\n'+L[6])
 if num==9:txt['fact']=txt['fact'].replace(' Звезда на плаще придумана для нашей сцены.','')
 for j,f in enumerate(L[7:]):txt['shot'+str(j)]=f[3]
 if num in [3,9]:
  for key in ('goal','hint','intro','fact'):txt[key]=txt[key].replace('старейшину','старейшину')
 ru.update({'level.'+lid+'.'+k:v for k,v in txt.items()})
 sol=[];flags=[];prev={}
 for j,(step,flag) in enumerate(zip(seq.split(),effects.split())):
  place,people=step.split(':')
  sid='rr_'+place
  ids=['rr_'+x for x in people]
  sol.append(dict(scene=sid,characters=ids))
  actors=[dict(var='AB'[i],tags=[k],flags=[lid]+([prev[k]] if k in prev else [])) for i,k in enumerate(ids)]
  mark=lid+'_beat'+str(j)
  eff=[dict(type='setFlag',target=a['var'],flag=mark) for a in actors]
  target='B' if flag in ('dead','exiled','defeated','grieving') else 'A'
  eff.append(dict(type='setFlag',target=target,flag=flag))
  rules.append(dict(id=mark,priority=10-j,trigger=dict(sceneTags=[sid],actors=actors),effects=eff))
  prev.update(dict.fromkeys(ids,mark))
  flags.append(dict(flag={'char':ids[0],'is':mark}))
 rng=random.Random(num)
 def tray(items):
  a=sorted(set(items));rng.shuffle(a);return a
 level=dict(id=lid,initialState={'flags':{x:[lid] for x in sorted(set(c for f in sol for c in f['characters']))}},epoch=epoch,order=num*10,act=act,panels=3,cover=sol[0]['scene'],music='italy_battle' if num in [4,6,8,10] else 'italy_tension',scenes=tray([x['scene'] for x in sol]+['rr_camp' if num!=4 else 'rr_hall']),characters=tray([c for x in sol for c in x['characters']]),solution=sol,goal=dict(all=flags),factCard=dict(accuracy='legend'))
 (C/epoch/'levels'/(lid+'.json')).write_text(dump(level)+'\n')
for k,v in [('characters',chars),('scenes',scenes),('rules',rules)]:extend(C/'rome'/(k+'.json'),v)
catalog('ru',ru)

import alba
alba.build()

import founding
founding.build()

import feedback
feedback.build()

import refuge
refuge.build()

import sabines
sabines.build()

import kings
kings.build()
