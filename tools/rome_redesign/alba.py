"""Campaign prologue. Gameplay is expressed entirely in History Teller rules."""
from pathlib import Path
import json
C=Path('Content')
people={'twins':('Близнецы','Twins'),'wolf':('Волчица','She-wolf'),'shepherd':('Пастух','Shepherd')}
sets={
 'river':(2,'Тибр','Tiber','услышать плач','hear a cry','Кто услышит плач на берегу?','Who hears crying on the bank?'),
 'home':(2,'Хижина','Hut','дать приют','give shelter','Кого пастух принесёт домой?','Who comes home with the shepherd?')}
def key(k):return 'rr_alba_'+k
def flag(v,f):return dict(type='setFlag',target=v,flag=f)
def remove(v,f):return dict(type='removeFlag',target=v,flag=f)
rules=[];events={}
def rule(name,place,cast,required,absent,effects,ru,en):
 actors=[dict(var=v,tags=[key(k)],flags=required.get(v,[]),notFlags=absent.get(v,[])) for k,v in zip(cast,'ABC')]
 rules.append(dict(id=key(name),priority=5,trigger=dict(sceneTags=[key(place)],actors=actors),effects=effects))
 events['event.'+key(name)]=(ru,en)
rule('nurse','river',['twins','wolf'],{},{},[flag('A','nursed')],'Волчица согрела и накормила братьев.','The wolf fed the twins.')
rule('raise','home',['twins','shepherd'],{'A':['nursed']},{},[flag('A','safe')],'«Тише, сынки. Вы дома».','“Hush, my sons. You’re home.”')
rule('early','home',['twins','shepherd'],{},{'A':['nursed']},[flag('B','waiting')],'Как малыши выжили на берегу?','Who feeds the babies before the shepherd arrives?')
rule('late','river',['twins','shepherd'],{},{},[flag('B','waiting')],'«Я нашёл их здесь. Но кто их кормил?»','“I found them here. But who fed them?”')
rule('track','river',['shepherd','wolf'],{},{},[flag('A','waiting')],'Волчица зовёт пастуха. Кого она нашла?','The wolf calls the shepherd. Who did she find?')
rule('woods','home',['twins','wolf'],{},{},[flag('B','waiting')],'Волчица живёт в лесу. А чья это хижина?','The wolf lives in the woods. Whose hut is this?')
rule('lost','home',['shepherd','wolf'],{},{},[flag('A','waiting')],'А близнецы всё ещё у реки…','The twins are still by the river…')
def write(p,obj):p.write_text(json.dumps(obj,ensure_ascii=False,indent=1)+'\n')
def build():
 chars=[dict(id=key(k),name=v[0],emoji='🏺',tags=[key(k)]) for k,v in people.items()]
 scenes=[dict(id=key(k),slots=v[0],name=v[1],action=v[3],emoji='🏛️',tags=[key(k)]) for k,v in sets.items()]
 for kind,add in [('characters',chars),('scenes',scenes),('rules',rules)]:
  p=C/'rome'/(kind+'.json')
  old=[x for x in json.loads(p.read_text()) if not x['id'].startswith(('rr_alba_','rr_1_beat'))]
  write(p,old+add)
 l=dict(id='rr_1',epoch='rome_redesign',order=10,act='Легенды царского Рима',panels=2,cover=key('river'),music='italy_romance',
 scenes=list(map(key,sets)),characters=list(map(key,people)),
 solution=[dict(scene=key(s),characters=[key('twins'),key(c)]) for s,c in [('river','wolf'),('home','shepherd')]],
 goal={'all':[{'flag':{'char':key('twins'),'is':'safe'}}]},factCard=dict(accuracy='legend'))
 write(C/'rome_redesign/levels/rr_1.json',l)
 for j,lang in enumerate(['ru','en']):
  p=C/'i18n'/(lang+'.json')
  t={k:v for k,v in json.loads(p.read_text()).items() if not k.startswith(('level.rr_1.','event.rr_alba_','scene.rr_alba_','char.rr_alba_'))}
  t.update({'char.'+key(k):v[j] for k,v in people.items()})
  for k,v in sets.items():
   for n,s in enumerate(['','.action','.unresolved']):t['scene.'+key(k)+s]=v[1+2*n+j]
  t.update({k:v[j] for k,v in events.items()})
  t.update({'level.rr_1.'+k:v for k,v in texts[j].items()})
  t['ui.rr_intro']=['Древний Рим','Ancient Rome'][j]
  t['map.rome_redesign']=t['chapter.rome_redesign.title']
  t['chapter.rome_redesign.subtitle']=['Ромул и Рем · Первые цари','Romulus and Remus · The first kings'][j]
  write(p,t)
texts=[dict(title='Когда Рима ещё не было',goal='Кто спас Ромула и Рема?',
 intro='Рима ещё нет. По реке Тибр плывёт корзина с двумя малышами. Царь велел утопить братьев, потому что боялся потерять трон. Кто услышит их плач?',
 approach='Волчица услышала плач…',lift='«Да вас тут двое!»',cradle='«Ну-ка, кто тут за бороду хватает?»',family='Кто стал братьям отцом?',bring='Кого пастух принёс домой?',
 start='Перетащи близнецов к реке',
 alone='Кто услышал плач раньше пастуха?',
 follow='Где братья выросли?',
 hint='Сначала покажи, кто отозвался на плач у реки. Затем перенеси близнецов во второй кадр ещё раз. В чьей семье они выросли?',
 shot0='Тибр разлился. Когда вода спала, корзина с Ромулом и Ремом осталась на берегу.',
 shot1='Волчица пришла к реке напиться. Услышала плач, подошла к детям и накормила их молоком.',
 shot2='Пастух Фаустул увидел волчицу с детьми и забрал братьев к себе.',
 shot3='Фаустул с женой вырастили братьев. У той самой реки Ромул однажды заложит Рим.',
 epilogue='Почему братья вернулись к Тибру?',
 fact='По легенде, волчица накормила малышей, а пастух принёс их домой и вырастил. Позже братья узнали, что царь отнял трон у их деда. Они вернули деду власть, а сами решили построить город там, где их нашла волчица.',
 source='Легенда об основании Рима · Тит Ливий, книга I, главы 3–6. Реплики придуманы для игры.'),
 dict(title='Before there was a Rome',goal='Who saved Romulus and Remus?',
 intro='Long before Rome, a basket drifted down the Tiber. A king had ordered the twins inside drowned, fearing they would take his throne. How did Romulus and Remus survive?',
 approach='The wolf hears a cry…',lift='“There are two of you!”',cradle='“Hey, who’s pulling my beard?”',family='Who raised the twins as his sons?',bring='Who did the shepherd bring home?',
 start='Drag the twins to the river',alone='Who heard the cries before the shepherd?',follow='Where did the twins grow up?',
 hint='The shepherd is far away. Put the animal that came to drink beside the twins. Use the twins again in the hut.',
 shot0='The Tiber flooded. As the water receded, the basket carrying Romulus and Remus came to rest on the bank.',
 shot1='A she-wolf came to drink. She heard the cries, approached the babies and nursed them.',
 shot2='That’s how Faustulus, a shepherd, found them. He picked up their basket and carried them home.',
 shot3='Faustulus and his wife raised the boys. One day Romulus would found Rome by that very river.',
 epilogue='Why did the twins return to the Tiber?',
 fact='Romulus and Remus grew up in a shepherd’s hut. Years later they learned that their grandfather Numitor had once ruled Alba Longa. His own brother Amulius had seized the throne and ordered the twins drowned.\n\nThe twins overthrew Amulius and restored their grandfather to the throne. They chose the spot where the wolf had found them for a city of their own. One question divided them. Which brother would be king?',
 source='Foundation legend · Livy, Book I, 3–6. Dialogue is dramatised.')]
if __name__=='__main__':build()
