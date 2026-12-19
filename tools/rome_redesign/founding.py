"""The foundation legend. The engine replays relationships from left to right."""
import json
from pathlib import Path
C=Path('Content')
prefix='rr_found_'
def key(s):return prefix+s
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n')
def build():
 people={'r':('Ромул','Romulus'),'e':('Рем','Remus')}
 sets={
 'hill':('Холм','Hill','выбрать царя','choose a king'),
 'build':('Стройка','Build','заложить город','found a city'),
 'gate':('Ворота','Gate','войти','enter'),
 'wall':('Стена','Wall','перепрыгнуть','jump over')}
 rules=[];strings={}
 def event(name,scene,cast,ru,en,need='',deny='',effects='',priority=10):
  def flags(v,s):return [a[1:] for a in s.split() if a[0]==v]
  actors=[dict(var=v,tags=[key(v)],flags=flags(v,need),notFlags=flags(v,deny)) for v in cast]
  changes=[dict(type='setFlag' if a[0]=='+' else 'removeFlag',target=a[1],flag=a[2:]) for a in effects.split()]
  if not changes:changes=[dict(type='setFlag',target=cast[0],flag='observed')]
  rules.append(dict(id=key(name),priority=priority,trigger=dict(sceneTags=[key(scene)],actors=actors),effects=changes))
  strings['event.'+key(name)]=(ru,en)
 event('rivals','hill','re','«Царём буду я!» — «С чего бы?»','“I’ll be king!” “Says who?”',effects='+rrival +erival')
 event('partners','build','re','Строят вместе. Чей это город?','They build together. Whose city is it?',deny='rrival',effects='+rshared +eshared',priority=20)
 event('refuse','build','re','Два царя на стройке. Кто уступит?','Two bosses. No work gets done.',need='rrival',effects='+rstalled +estalled',priority=20)
 event('founder','build','r','«Здесь будет мой город!»','“This will be my city!”',need='rrival',deny='rshared rstalled',effects='+rclaimed +rbuilt')
 event('peace','build','r','Ромул строит. С братом пока мир.','Romulus builds. The twins are still friends.',deny='rrival rshared',effects='+rbuilt')
 event('reverse','build','e','Город Рема? А как же Рим?','A city of Remus? What about Rome?',deny='eshared estalled',effects='+ebuilt')
 event('welcome','gate','re','Рем вошёл через ворота. Оба живы.','Remus uses the gate. Both survive.',need='rbuilt')
 event('no_gate','gate','re','Сначала нужно построить город.','Build a city first.',deny='rbuilt ebuilt rshared')
 event('guest','gate','re','Ромул в гостях у Рема.','Romulus visits Remus.',need='ebuilt',deny='rbuilt')
 event('friends','gate','re','Братья входят в общий город.','The twins enter their shared city.',need='rshared',deny='rbuilt ebuilt')
 event('legend','wall','re','«Рем?..»','“Remus…?”',need='rclaimed',effects='+rsole +efallen')
 event('play','wall','re','Братья смеются. Они ещё не поссорились.','Just a game. No quarrel yet.',need='rbuilt',deny='rrival rclaimed')
 event('premature','wall','re','Стена уже стояла, когда они поссорились.','They argued after the wall was built.',need='rbuilt rrival',deny='rclaimed')
 event('empty','wall','re','Стены нет. Кто её построит?','Jump over what?',deny='rbuilt ebuilt rshared')
 event('switch','wall','re','Эту стену построил Рем.','Remus built this wall.',need='ebuilt',deny='rbuilt')
 event('team','wall','re','Своя стена. Прыгай сколько хочешь!','Their own wall. Jump away!',need='rshared',deny='rbuilt ebuilt')
 for k,ru,en in [('rivals','«А кто из нас будет царём?»','“Which of us will rule?”'),('legend','«Не смей прыгать!»','“Don’t you dare!”'),('founder','Ромул размечает границу.','Romulus marks the boundary.'),('welcome','«Входи, брат!»','“Come in, brother!”')]:
  strings['event.'+key(k)+'.start']=(ru,en)
 strings['event.'+key('legend')+'.taunt']=('«И это твоя защита?»','“You call that a defence?”')
 strings['event.'+key('legend')+'.fall']=('В гневе Ромул убил брата.','In his rage Romulus killed his brother.')
 chars=[dict(id=key(k),name=v[0],emoji='🏺',tags=[key(k)]) for k,v in people.items()]
 scenes=[dict(id=key(k),slots=2,name=v[0],action=v[2],emoji='🏛️',tags=[key(k)]) for k,v in sets.items()]
 for kind,new in [('rules',rules),('characters',chars),('scenes',scenes)]:
  p=C/'rome'/(kind+'.json')
  write(p,[x for x in json.loads(p.read_text()) if not x['id'].startswith((prefix,'rr_2_beat'))]+new)
 level=dict(id='rr_2',epoch='rome_redesign',order=20,act='Легенды царского Рима',panels=3,cover=key('hill'),music='italy_tension',
  scenes=list(map(key,['hill','gate','build','wall'])),characters=list(map(key,'re')),
  solution=[dict(scene=key(k),characters=list(map(key,v))) for k,v in [('hill','re'),('build','r'),('wall','re')]],
  goal={'all':[{'flag':{'char':key('r'),'is':'sole'}}]},factCard=dict(accuracy='legend'))
 write(C/'rome_redesign/levels/rr_2.json',level)
 for k,v in people.items():strings['char.'+key(k)]=v
 for k,v in sets.items():
  strings['scene.'+key(k)]=v[:2]
  strings['scene.'+key(k)+'.action']=v[2:]
 lines={
 'title':('Два брата, один город','Two brothers, one city'),
 'goal':('Почему у города остался один царь?','Why did Romulus rule alone?'),
 'intro':('Ромул и Рем вернулись к Тибру. На холме братья поспорили. Оба хотят править новым городом и назвать его в свою честь.','The twins returned to the Tiber to build a city on a hill. Who would name it and rule it? Each twin believed he had the right.'),
 'hint':('Поставь обоих на холм. После ссоры пусть Ромул строит один. А теперь подумай, как Рем мог показать брату, что его стена никого не остановит.','Put both on the hill. After the quarrel let Romulus build alone. How could Remus show his brother that the wall would stop no one?'),
 'start':('Где начался спор?','Where did the twins plan to build?'),
 'second':('Кто начнёт строить один?','Who will build alone?'),
 'third':('Как Рем бросит вызов?','How will Remus defy him?'),
 'solo':('С кем он спорит за власть?','Who else wants the throne?'),
 'alone':('Никто не видел прыжка.','Nobody saw the jump.'),
 'wait':('Кто посмеет нарушить границу?','Who will cross the boundary?'),
 'missing':('Без стены нечего перепрыгивать.','There is no wall to jump over.'),
 'gate':('Кто встретит его у ворот?','Who will meet him at the gate?'),
 'shot0':('Ромул и Рем хотели построить город там, где их когда-то спасла волчица.','Romulus and Remus wanted to build a city where the wolf had saved them.'),
 'shot1':('Каждый хотел править. И каждый хотел, чтобы город носил его имя.','Each wanted to rule. Each wanted the city to bear his name.'),
 'shot2':('Ромул выбрал холм Палатин и начал возводить стену. Так он обозначил границу своего города.','Romulus chose the Palatine hill. He began a wall to mark the edge of his city.'),
 'shot3':('Рем рассмеялся и перепрыгнул через стену на глазах у брата.','Remus laughed and leapt over the wall in front of his brother.'),
 'shot4':('Ромул воспринял насмешку как вызов своей власти. В ярости он убил Рема.','Romulus took the mockery as a challenge to his rule. In a rage he killed Remus.'),
 'shot5':('Ромул остался единственным царём. По преданию, в его честь город назвали Римом.','Romulus ruled alone. Legend says the city was named Rome after him.'),
 'epilogue':('Что значил прыжок Рема?','Why did the jump matter?'),
 'fact':('По легенде, Рем в насмешку перепрыгнул через стену, которую построил брат. Ромул убил его и предупредил, что так будет с каждым, кто решит перебраться через стену. Ромул стал первым царём Рима. Годом основания города принято считать 753 год до н. э.', 'A guest could enter through the gate. Remus deliberately jumped over the wall to mock his brother. Romulus killed him and warned that the same fate awaited anyone who leapt over his walls.\n\nSo the legend goes, Romulus became the first king and gave Rome his name. The traditional date of the founding is 753 BC.'),
 'source':('Тит Ливий, I, 6–7. В другой версии Рем погиб в общей драке. Реплики и альтернативные исходы придуманы для игры.','Livy I, 6–7. In another account Remus died in a brawl. Dialogue and alternate outcomes are fictional.')}
 for k,v in lines.items():strings['level.rr_2.'+k]=v
 for j,lang in enumerate(['ru','en']):
  p=C/'i18n'/(lang+'.json')
  t={k:v for k,v in json.loads(p.read_text()).items() if not k.startswith(('level.rr_2.','event.rr_found_','scene.rr_found_','char.rr_found_'))}
  t.update({k:v[j] for k,v in strings.items()})
  write(p,t)
if __name__=='__main__':build()
