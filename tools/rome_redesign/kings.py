"""Generate the shared Rome database, localised clues and board animations."""
from pathlib import Path
import json,itertools,shutil,math,random,re
from founding import write
import early as republic2
import civic
import italy
import punic
import century
import guide
import arc
import aug
import imper
import finale
guide.LABELS.update(finale.labels)
guide.LABELS.update(imper.labels)
guide.LABELS.update(aug.labels)
guide.LABELS.update(arc.labels)
from check_frames import fit,exits
C=Path('Content')
A=C/'art'
T=Path(__file__).parent
names='Тарпея Таций Нума Воин Гораций Куриации Сестра Отец'.split()+['']*8+'Тулл Меттий Альбанцы Анк Мастер Тарквиний Танаквиль Сенатор Наёмник Подручный Сервий Земледелец Богач - - Орёл'.split()
english='Tarpeia Tatius Numa Soldier Horatius Curiatii Sister Father'.split()+['']*8+'Tullus Mettius Albans Ancus Builder Tarquin Tanaquil Senator Assassin Accomplice Servius Farmer Rich - - Eagle'.split()
names.extend('Сервий Тарквиний Туллия Мастер Сивилла Брут Царевичи Жрица Лукреция Коллатин'.split())
english.extend('Servius Tarquin Tullia Builder Sibyl Brutus Princes Priestess Lucretia Collatinus'.split())
names.extend(['']*(48-len(names))+republic2.names)
english.extend(['']*(48-len(english))+republic2.english)
names.extend(['']*(80-len(names))+civic.names)
english.extend(['']*(80-len(english))+civic.english)
names.extend(['']*(128-len(names))+italy.names)
english.extend(['']*(128-len(english))+italy.english)
names.extend(['']*(160-len(names))+punic.names)
english.extend(['']*(160-len(english))+punic.english)
names.extend(['']*(208-len(names))+century.names)
english.extend(['']*(208-len(english))+century.english)
names.extend(['']*(240-len(names))+arc.names)
english.extend(['']*(240-len(english))+arc.english)
names.extend(['']*(288-len(names))+aug.names)
english.extend(['']*(288-len(english))+aug.english)
names.extend(['']*(304-len(names))+imper.names)
english.extend(['']*(304-len(english))+imper.english)
names.extend(finale.names)
english.extend(finale.english)
def asset(a):
 return 'char_rr_sab_'+a if a in ('r','s') else 'rr_k_'+('s'+str(a) if str(a).isdigit() else str(a))
def pose(a,x=320,h=209,y=339):return [asset(a),round(x),round(y),round(h)]
def line(actors,u=1):
 return [pose(a,320+(i-(len(actors)-1)/2)*(144+44*(1-u) if len(actors)==3 else 192+64*(1-u)),172 if len(actors)==3 else 205,339-5*math.sin(math.pi*u*2)**2) for i,a in enumerate(actors)]
def ease(u):
 u=min(1,max(0,u));return u*u*(3-2*u)
# Timings for the narrative beats. Each key references an original contact drawing.
ends={5:[0,8,2],6:[4,8,5],7:[10,10,11],8:[12,12,14],9:[15,16,17],10:[18,19,20],11:[21,22,23],12:[31,25,26],13:[27,29,31],14:[33,34,35]}
ends.update({15:[36,37,38],16:[39,40,41],17:[42,43,44],18:[45,46,47],19:[48,49,50],20:[51,52,53]})
def action(n,i,actors,t):
 if n>=176:return finale.play(n,i,actors,t,pose,line,ease)
 if n>=151:return imper.play(n,i,actors,t,pose,line,ease)
 if n>=131:return aug.play(n,i,actors,t,pose,line,ease)
 if n>=101:return arc.play(n,i,actors,t,pose,line,ease)
 if n>=76:return century.play(n,i,actors,t,pose,line,ease)
 if n>=61:return punic.play(n,i,actors,t,pose,line,ease)
 if n>=46:return italy.play(n,i,actors,t,pose,line,ease)
 if n>=31:return civic.play(n,i,actors,t,pose,line,ease)
 if n>=21:return republic2.play(n,i,actors,t,pose,line,ease)
 u=ease((t-.05)/.33)
 def pair(j,h=229,x=320,y=339):return pose('p'+str(j),x,h,y)
 if (n,i)==(20,1):
  return [pose(37,225-260*ease(t*1.6),199),pair(52,188,462-142*ease(t),339-5*abs(math.sin(15*t)))]
 if (n,i)==(17,1):
  u=(2*t)%1 if t<1 else 1
  return [pose(36,218,206),pose(46,390,123),*[pose(45,253+ease(u)*138,42,197-63*math.sin(math.pi*u)+j*13) for j in range(3) if u<.88]]
 if (n,i)==(18,2):return [pose(37)] if t<.33 else [pair(47,126,320,339)]
 if (n,i)==(8,1):
  runner=pose(12,386-226*ease(t),143,337-7*abs(math.sin(15*t)))
  pursuers=[pose(13,518-210*ease(t)+j*(22+68*ease(t)),105+11*j,293+22*j-5*abs(math.sin(14*t+j))) for j in range(3)]
  return [*pursuers,runner]
 if (n,i)==(12,0):
  return [pose(21,253,189),pose(31,470-160*ease(t),94,124+45*math.sin(t*math.pi))] if t<.48 else [pair(24,222)]
 if (n,i)==(6,1):
  return [pair(6 if t<.34 else 7 if t<.73 else 8,203)]
 if t<.29:return line(actors,u)
 if (n,i)==(15,2) and t<.59:return [pose(44,320,84,310),pose(33,212,214),pose(34,427,205)]
 if (n,i)==(15,1):return [pair(37,206,320+8*math.sin(48*t)*max(0,1-t))]
 if (n,i)==(16,2):return [pair(41,193,240),pose(35,439,180)]
 if (n,i)==(18,1):return [pair(46,211,290+65*ease(t))]
 if (n,i)==(5,1):return [pose(8,233+140*ease((t-.3)/.7),221,339-5*abs(math.sin(t*16)))]
 if (n,i)==(5,2) and t<.47:return [pair(1)]
 if (n,i)==(5,2) and t<.69:return [pose(0,227),pose(9,410,222,339-16*math.sin((t-.29)*7.85))]
 if (n,i)==(6,0):return [pair(3 if t<.48 or .63<t<.76 else 4,218,320+4*math.sin(t*48)*(t<.9))]
 if (n,i)==(7,0):return [pose(10,320,219)]
 if (n,i)==(8,0):return [pair(12,213,320+6*math.sin(t*35)*(t<.85))]
 if (n,i)==(8,2) and t<.65:return [pair(13,194,392-132*ease((t-.29)/.36))]
 if (n,i)==(9,1) and t>.78:return [pose(4,421,210)]
 if (n,i)==(9,2) and t<.56:return [pose(15,235),pose(4,420)]
 if (n,i)==(10,2):return [pose(16,167,184),pair(20,201,388+58*ease(t),339-4*abs(math.sin(16*t)))]
 if (n,i)==(11,1):return [pair(22,216,320,339-8*abs(math.sin(18*t))*(t<.88))]
 if (n,i)==(12,1) and t<.58:return [pair(24)]
 if (n,i)==(13,1) and t<.66:return [pair(28,220)]
 if (n,i)==(13,2) and t<.59:return [pair(30,226)]
 if (n,i)==(14,0):return [pair(33,183,238),pose(28,467,182)]
 if n==14:return [pose(26,202,183),pair(ends[n][i],213,408)]
 return [pair(ends[n][i],221+6*math.sin(math.pi*ease((t-.29)/.24)))]
# Optional encounters have no victory effects. Show consequences before the clue.
branches={
 (15,0,'32,34'):('Дочь промолчала при отце.','The daughter stays silent in front of her father.',[(32,34)]),
 (16,1,'33'):('«А где все мастера?»','“Where are my builders?”',[43]),
 (17,1,'33'):('Царь греет руки. Книги целы.','The king warms his hands. The books survive.',[(33,46)]),
 (18,2,'38'):('Братья бегут мимо разгадки.','The brothers run past the answer.',[38]),
 (19,0,'41'):('Муж ещё в походе.','Her husband is still away.',[41]),
 (20,2,'37,33'):('Если вернуть царя, что изменится?','What changes if the king comes back?',[(37,43)]),
 (5,1,'1'):('«Заперто. Придётся отступить».','“Locked. We must retreat.”',[9,1]),
 (5,3,'0,1'):('«Продам браслет за монету!»','“A coin for this bracelet!”',['p0']),
 (6,3,'r,1'):('Переговоры переросли в ссору.','The talks end in a quarrel.',['p3','p4']),
 (6,2,'r,s'):('Второй трон остался пуст.','The second throne stays empty.',[('r','s')]),
 (7,2,'3'):('«Я на страже. Война ещё идёт».','“I’m on duty. The war goes on.”',[11]),
 (7,3,'3,2'):('Нума отправил воина в бой.','Numa sends the soldier to war.',['p9']),
 (8,1,'5'):('С раненой ногой далеко не уйти.','A wounded leg slows him down.',[13]),
 (8,3,'4,5'):('Все трое настигли Горация.','All three catch Horatius.',['p13','p12']),
 (9,1,'6,5'):('Жених вернулся живым. Сестра счастлива.','Her fiancé returns alive. She rejoices.',['p15']),
 (9,2,'6,7'):('Отец утешает дочь. Кого судить?','He comforts his daughter. Who stands trial?',[(14,15)]),
 (10,3,'17,18'):('Меттий бежит вместе с жителями.','Mettius flees with the townspeople.',[(30,18)]),
 (10,1,'16,18'):('У горожан нет оружия для боя.','The townspeople have no weapons.',[(16,18)]),
 (11,1,'19'):('«Я царь. Кто принёс молот?»','“I’m the king. Who brought a hammer?”',[19]),
 (11,3,'19,20'):('Стена есть. А река всё ещё мешает.','A wall goes up. The river remains.',['p21']),
 (12,3,'21,22'):('Купили новую шапку. Знамение пропустили.','A new hat bought. An omen missed.',[(21,22)]),
 (12,2,'22,23'):('«Сенатор, мой муж уже в пути!»','“Senator, my husband is on his way!”',['p30']),
 (13,3,'24,25'):('Стража заметила топор и подняла тревогу.','Guards spot the axe and raise the alarm.',['p27']),
 (13,2,'21,22,23'):('Сенатор узнал о смерти царя слишком рано.','The senator hears of the death too soon.',[(21,29,23)]),
 (14,1,'26,27'):('«Мне и за год на панцирь не накопить!»','“A year’s pay won’t buy that armour!”',['p33']),
 (14,2,'26,28'):('Богач вышел в поле в полном вооружении.','The rich man arrives in full armour.',[(26,'p34')])}
branches.update(republic2.branches)
branches.update(civic.branches)
branches.update(italy.branches)
branches.update(punic.branches)
branches.update(century.branches)
branches.update(arc.branches)
branches.update(aug.branches)
branches.update(imper.branches)
def alt(team,art,t):
 if t<.24:return line(team,ease(t/.24))
 part=art[min(len(art)-1,int((t-.24)*len(art)/.76))]
 if isinstance(part,tuple):return line(part,1)
 if part==13:return [pose(13,415-ease(t)*133,189,339-6*abs(math.sin(t*10)))]
 return [pose(part,320,217)]

cover_panel = {14: 1, 57: 1, 63: 2, 82: 1, 88: 1, 108: 1, 153: 2, 184: 2, 239: 0, 240: 2}

def build():
 catalog={}
 data={k:[] for k in ('characters','scenes','rules')}
 for block in ('\n\n'.join((T/file).read_text().strip() for file in ('kings.txt','early.txt','civic.txt','italy.txt','punic.txt','century.txt','arc.txt','aug.txt','imper.txt','finale.txt'))).split('\n\n'):
  head,*rows=block.splitlines()
  number,section,cast,*places=head.split()
  n=int(number);lid='rr_'+number;pre='rr_k'+number+'_'
  level='level.'+lid+'.'
  def person(x):return pre+'c'+x
  def put(k,a,b):catalog[k]=(a.strip(),b.strip())
  def fields(row):return list(zip(*(x.strip().split('/') for x in rows[row].split('|'))))
  for j,k in [(0,'title'),(1,'goal'),(2,'intro'),(7,'epilogue'),(8,'fact')]:put(level+k,*fields(j)[0])
  source=('Авл Геллий, «Аттические ночи», I, 19','Gellius, Attic Nights I.19') if n==17 else ('Тит Ливий, I, '+section,'Livy I.'+section)
  if n>=21:source=('Тит Ливий, II, '+section,'Livy II.'+section)
  if n>=31:source=('Тит Ливий, '+section.replace('.',', '),'Livy '+section)
  if n>=46:
   source=finale.source(n,section) if n>=176 else imper.source(n,section) if n>=151 else aug.source(n,section) if n>=131 else arc.source(n,section) if n>=101 else century.source(n,section) if n>=76 else punic.source(n,section) if n>=61 else italy.source(section)
   put(level+'source',source[0]+'. Диалоги и отдельные сцены придуманы для игры.',source[1]+'. Dialogue and some scenes are fictionalised.')
  else:put(level+'source',source[0]+'. Предание. Диалоги и варианты исхода придуманы для игры.',source[1]+'. Legend. Dialogue and alternate outcomes are fictional.')
  actors=cast.split(',')
  for x in actors:
   labels={'r':('Ромул','Romulus'),'s':('Сабинянка','Sabine')}.get(x)
   if labels is None:labels=guide.LABELS.get((n,int(x))) if x.isdigit() else None
   if labels is None:labels=century.labels.get((n,x),(names[int(x)],english[int(x)]))
   cid=person(x);put('char.'+cid,*labels)
   data['characters'].append(dict(id=cid,name=labels[0],tags=[cid],emoji='🏺'))
   shutil.copyfile(A/(asset(x)+'.webp'),A/('char_'+cid+'.webp'))
  sol=[];ids=[];clips={};prior=None;hints=[]
  for i,spec in enumerate(places):
   bg,group=spec.split(':');members=(group.split(",") if n>=10 else list(group)) if i<3 else []
   count=len(members) if i<3 else int(group)
   sid=pre+'s'+str(i);ids.append(sid)
   info=fields(3+i)
   put('scene.'+sid,*info[0])
   put('scene.'+sid+'.action',*info[0])
   data['scenes'].append(dict(id=sid,name=info[0][0],action=info[0][0],slots=count,tags=[sid],emoji='🏛️'))
   shutil.copyfile(A/(('rr_k_bg'+bg if bg.isdigit() else 'scene_rr_'+bg)+'.webp'),A/('scene_'+sid+'.webp'))
   if i<3:
    sol.append(dict(scene=sid,characters=list(map(person,members))))
    put(level+'prompt'+str(i),*info[1])
    put(level+'cast'+str(i),*info[2])
    put(level+'move'+str(i),f'«{info[0][0]}» — кадр №{i+1}. Удерживай сцену и перетащи её.',f'Move {info[0][1]} to panel {i+1}. Hold and drag.')
    hints.append(info[2])
    put('scene.'+sid+'.partial',*info[1])
    if i:
     link=next(a for a in members if a in previous)
    else:link=None
    flag=pre+'done'+str(i)
   else:put('scene.'+sid+'.partial',*info[1])
   for groupNo,team in enumerate(itertools.combinations(actors,count)):
    exact=set(team)==set(members)
    for ok in ([True,False] if exact and i else [exact]):
     suffix='win'+str(i) if ok else 'alt'+str(i)+'_'+str(groupNo)
     rid=pre+suffix
     binding=[]
     for x in team:
      dep=exact and i and x==link
      binding.append(dict(var='v'+x,tags=[person(x)],flags=[prior] if dep and ok else [],notFlags=[prior] if dep and not ok else []))
     effects=[dict(type='setFlag',target='v'+x,flag=flag if ok else pre+'seen') for x in team]
     data['rules'].append(dict(id=rid,priority=30 if ok else 10,trigger=dict(sceneTags=[sid],actors=binding),effects=effects))
     if ok:
      put('event.'+rid,*info[4]);put('event.'+rid+'.start',*info[3])
      duration=114 if n==24 else 100 if n>=21 else 96 if (n,i) in [(6,1),(13,1),(9,1)] else 78
      frames=[]
      for f in range(duration):
       t=f/(duration-1)
       flash=round(58*max(0,1-abs(t-.68)*16)) if (n,i) in [(157,1),(158,1),(162,2),(170,1),(175,2),(131,1),(135,2),(140,0),(142,2),(144,1),(150,2),(104,1),(106,1),(111,1),(112,2),(121,1),(126,2),(128,2),(79,2),(80,2),(82,2),(84,1),(88,2),(90,1),(61,1),(66,1),(69,1),(70,1),(72,2),(48,2),(50,1),(53,1),(56,2),(59,2),(33,2),(41,1),(43,2),(44,2),(24,0),(24,1),(27,2),(28,1),(5,2),(6,0),(8,2),(13,1),(9,1)] else 0
       frames.append([action(n,i,members,t),'event.'+rid+'.start' if t<.65 else '',flash])
     else:
      branch=branches.get((n,i,','.join(team)))
      early=fields(2+i)[1] if exact else info[1] if n>=176 else info[2] if i<3 else info[1]
      if branch:
       put('event.'+rid,*branch[:2])
       clips[rid]=[[alt(team,branch[2],f/54)] for f in range(55)]
       continue
      put('event.'+rid,*early)
      frames=[[line(team,ease(f/18)-.44*ease((f-21)/12))] for f in range(36)]
     clips[rid]=frames
   if i<3:previous=members;prior=flag
  put(level+'hint',*[' '.join(x[j] for x in hints) for j in range(2)])
  random.Random(n).shuffle(ids)
  if ids[0].endswith('s0'):ids=ids[1:]+ids[:1]
  lv=dict(id=lid,epoch='rome_redesign',order=n*10,act='Легенды царского Рима' if n<21 else 'Ранняя республика' if n<46 else 'Борьба за Италию' if n<61 else 'Рим и Карфаген' if n<91 else 'Кризис республики' if n<111 else 'От Спартака до мартовских ид' if n<136 else 'Октавиан и Август' if n<151 else 'От Тиберия до Домициана' if n<176 else finale.act(n),panels=3,cover=sol[cover_panel.get(n,0)]['scene'],music='italy_battle' if n in [6,8,10,13,23,24,27,33,34,41,42,43,48,53,56,57,59,64,66,67,69,72,74,79,80,82,84,86,88,90,93,104,106,109,112,113,121,123,126,129,131,140,142,144,150,158,162,168,170,174,178,182,186,189,193,196,199,202,211,217,219,222,226,232,237] else 'italy_ceremony' if n in [7,11,12] else 'italy_tension',scenes=ids,characters=list(map(person,actors)),solution=sol,goal={'all':[{'flag':{'char':person(previous[0]),'is':prior}}]},factCard=dict(accuracy='fact' if n>=46 and n not in (47,48,50,58,71) else 'legend'))
  write(C/'rome_redesign/levels'/(lid+'.json'),lv)
  for key,frames in clips.items():
   if key not in exits:fit(frames)
  (C/'films'/(lid+'.json')).write_text(json.dumps(clips,separators=(',',':')))
 for k,items in data.items():
  p=C/'rome'/(k+'.json')
  write(p,[x for x in json.loads(p.read_text()) if not re.match(r'rr_(k\d+_|(?:[5-9]|10)_beat)',x['id'])]+items)
 shots=[
 ('Родители пришли за дочерьми. Сабиняне уже заняли римскую крепость.','Parents came for their daughters. The Sabines had taken Rome’s citadel.'),
 ('В долине сошлись войска Ромула и Тита Тация.','The armies of Romulus and Titus Tatius met in the valley.'),
 ('Между мечами выбежали сабинянки. За время разлуки у многих родились дети.','Sabine women ran between the swords. Many now had children.'),
 ('«Вы же наши отцы и мужья! Кого из вас нам хоронить?»','“Our fathers, our husbands! Which of you should we bury?”'),
 ('Воины остановились. Два народа договорились жить в одном городе.','The fighting stopped. The two peoples agreed to live in one city.'),
 ('Так, по легенде, у Рима стало сразу два царя.','Legend says Rome now had two kings.')]
 for i,v in enumerate(shots):put('level.rr_6.shot'+str(i),*v)
 from republic import films
 for number,subs in {**films,**republic2.films,**civic.films,**italy.films,**punic.films,**century.films,**arc.films,**aug.films,**imper.films,**finale.films}.items():
  for i,v in enumerate(subs):put(f'level.rr_{number}.shot{i}',*v)
 put('act.rome_redesign.2','Ранняя республика','The early Republic')
 put('act.rome_redesign.3','Борьба за Италию','The struggle for Italy')
 put('act.rome_redesign.4','Рим и Карфаген','Rome and Carthage')
 put('act.rome_redesign.5','Кризис республики','Crisis of the Republic')
 put('act.rome_redesign.6','От Спартака до мартовских ид','From Spartacus to the Ides of March')
 put('act.rome_redesign.7','Октавиан и Август','Octavian and Augustus')
 put('act.rome_redesign.8','От Тиберия до Домициана','From Tiberius to Domitian')
 for i,v in enumerate(finale.acts,9):put(f'act.rome_redesign.{i}',*v)
 put('chapter.rome_redesign.subtitle','От волчицы до падения Западной империи','From the she-wolf to the fall of the West')
 for j,lang in enumerate(('ru','en')):
  p=C/'i18n'/(lang+'.json')
  t={k:v for k,v in json.loads(p.read_text()).items() if not re.match(r'(level\.rr_(?:[5-9]|[1-9][0-9]|1[0-9]{2}|2[0-3][0-9]|240)\.|event\.rr_(?:[5-9]|10)_beat|(?:event|char|scene)\.rr_k\d+_)',k)}
  t.update({k:v[j] for k,v in catalog.items()})
  guide.apply(t,j)
  write(p,t)
if __name__=='__main__':build()
