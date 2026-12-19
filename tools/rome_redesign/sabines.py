"""Livy I.9–11. The family and flower are fictional."""
import json
from pathlib import Path
from founding import write
C=Path("Content")
prefix="rr_sab_"
def key(k):return prefix+k
def build():
 people={'r':('Ромул','Romulus'),'f':('Отец','Father'),'s':('Дочь','Daughter'),'t':('Тит Таций','Titus Tatius')}
 places={'games':('Скачки','Races','дать знак','signal'),'camp':('Лагерь','Camp','собрать войско','rally troops'),'ferry':('Переправа','Ferry','уплыть','sail away'),'home':('Дом','Home','получить приглашение','receive an invitation')}
 strings={}
 rules=[]
 def meet(name,scene,pair,ru,en,need=None,give='seen',deny=None):
  actors=[dict(var=a,tags=[key(a)],flags=[need] if need and a=='f' else [],notFlags=[deny] if deny and a=='f' else []) for a in pair]
  rules.append(dict(id=key(name),priority=30 if need else 10,trigger=dict(sceneTags=[key(scene)],actors=actors),effects=[dict(type='setFlag',target='f' if 'f' in pair else pair[0],flag=give)]))
  strings['event.'+key(name)]=(ru,en)
 meet('invite','home','fs','Отец с дочерью идут в Рим.','Father and daughter set off for Rome.',give='invited')
 meet('envoy','home','rf','«Приходите всей семьёй!»','“Bring your whole family!”')
 meet('ask','home','rs','«Можно я позову отца?»','“May I bring my father?”')
 meet('refusal','home','rt','Таций отверг предложение о браках.','Tatius turns down the marriage pact.')
 meet('news','home','ft','«Царь, ты тоже едешь в Рим?»','“Are you going to Rome too, my king?”')
 meet('warn','home','st','«Будь осторожна в Риме».','“Be careful in Rome.”')
 meet('signal','games','rfs','Римляне похитили дочь.','The Romans took his daughter away.','invited','witness')
 meet('practice','games','rfs','Пока идёт подготовка к играм.','The games haven’t started yet.',deny='invited')
 meet('guard','games','fst','Семья смотрит скачки с Тацием.','The family watches with Tatius.')
 meet('empty','games','rft','«А где твоя дочь?»','“Where is your daughter?”')
 meet('escort','games','rst','Таций не сводит глаз с Ромула.','Tatius keeps an eye on Romulus.')
 meet('march','camp','ft','Таций ведёт войско на Рим.','Tatius marches on Rome.','witness','war')
 meet('quiet','camp','ft','«Что случилось? Я слушаю».','“What happened? Tell me.”',deny='witness')
 meet('plead','camp','rf','«Верни мне дочь!»','“Give me back my daughter!”','witness')
 meet('directions','camp','rf','«До скачек ещё далеко?»','“How far to the races?”',deny='witness')
 meet('safe','camp','fs','Отец и дочь вместе. Оба целы.','Father and daughter are safe together.')
 meet('rivals','camp','rt','«Зачем ты пришёл в мой лагерь?»','“Why are you in my camp?”')
 meet('leave','camp','rs','«Я хочу домой!»','“I want to go home!”')
 meet('shelter','camp','st','«Ты под моей защитой».','“You’re safe with me.”')
 meet('return','ferry','fs','Семья уплыла. Игры пройдут без них.','The family sails away and misses the games.')
 meet('pursuit','ferry','ft','«Нас двое. А за стенами целый город!»','“Two of us against a whole city?”','witness')
 meet('boat','ferry','ft','«Переправимся до заката».','“We can cross before sunset.”',deny='witness')
 meet('border','ferry','rt','Цари разошлись по своим берегам.','The kings return to opposite banks.')
 meet('way','ferry','rf','«К играм по этой дороге?»','“Is this the way to the games?”')
 meet('cross','ferry','rs','«Я подожду отца».','“I’ll wait for my father.”')
 meet('back','ferry','st','Таций провожает девушку домой.','Tatius escorts her home.')
 for k,v in people.items():strings['char.'+key(k)]=v
 for k,v in places.items():
  strings['scene.'+key(k)]=v[:2]
  strings['scene.'+key(k)+'.action']=v[2:]
 for kind,new in [('rules',rules),('characters',[dict(id=key(k),name=v[0],emoji='🏺',tags=[key(k)]) for k,v in people.items()]),('scenes',[dict(id=key(k),slots=3 if k=='games' else 2,name=v[0],action=v[2],emoji='🏛️',tags=[key(k)]) for k,v in places.items()])]:
  p=C/'rome'/(kind+'.json')
  write(p,[x for x in json.loads(p.read_text()) if not x['id'].startswith((prefix,'rr_4_beat'))]+new)
 level=dict(id='rr_4',epoch='rome_redesign',order=40,act='Легенды царского Рима',panels=3,cover=key('home'),music='italy_tension',
  scenes=list(map(key,places)),characters=list(map(key,people)),
  solution=[dict(scene=key(k),characters=list(map(key,v))) for k,v in [('home','fs'),('games','rfs'),('camp','ft')]],
  goal={'all':[{'flag':{'char':key('f'),'is':'war'}}]},factCard=dict(accuracy='legend'))
 write(C/'rome_redesign/levels/rr_4.json',level)
 lines={
 'title':('Цветок на песке','A flower in the sand'),
 'goal':('Куда пропала дочь на скачках?','Where did his daughter go at the races?'),
 'intro':('Римляне хотят жениться, но соседи отказывают им. Тогда Ромул зовёт соседей на скачки. В доме сабинян отец и дочь читают приглашение. Они ещё не знают, что задумал царь.','Rome’s neighbours refused to let their daughters marry Romans. Romulus invited them to the races. At home, a Sabine father and daughter read the invitation, unaware of his plan.'),
 'start':('Кто получил приглашение?','Who got the invitation?'),
 'second':('Кто встретил семью на играх?','Who welcomed the family at the races?'),
 'third':('У кого отец попросит помощи?','Who can help the father?'),
 'solo.home':('Кто поедет на праздник вместе?','Who will go together?'),
 'solo.games':('На трибунах ждут семью и хозяина игр.','The family and the host are expected.'),
 'solo.camp':('Кто расскажет царю сабинян о беде?','Who will bring news to the Sabine king?'),
 'solo.ferry':('Кого взять с собой в лодку?','Who else will board the boat?'),
 'duo.fs':('Семья смотрит скачки. Кто даст знак?','The family watches. Who gives the signal?'),
 'duo.fr':('«Погоди, где моя дочь?»','“Wait, where’s my daughter?”'),
 'duo.rs':('Кто пришёл с девушкой?','Who came with her?'),
 'duo.ft':('«А где наши римские хозяева?»','“Where are our Roman hosts?”'),
 'duo.rt':('Два царя на трибуне. А где гости?','Two kings. Where are the guests?'),
 'duo.st':('«Таций, где мой отец?»','“Tatius, where’s my father?”'),
 'letter':('«Нас зовут на скачки в Рим!»','“We’re invited to the races in Rome!”'),
 'hurry':('«Папа, скорее! А то опоздаем!»','“Hurry, Father! We’ll be late!”'),
 'cheer':('«Смотри, папа! Гнедой вырвался вперёд!»','“Look, Father! The bay is in the lead!”'),
 'sign':('Ромул подал условный знак.','Romulus gave the signal.'),
 'taken':('Римляне схватили сабинянок.','The Romans seized the Sabine women.'),
 'flower':('На песке остался её цветок.','Her flower lay in the sand.'),
 'cry':('«Таций! Они увели мою дочь!»','“Tatius! They took my daughter!”'),
 'listen':('«И другие отцы пришли ко мне».','“Other fathers have come to me too.”'),
 'order':('«Собирайте войско!»','“Call up the troops!”'),
 'hint':('Начни дома с отца и дочери. На скачках к ним присоединится Ромул. После его сигнала отцу придётся идти в лагерь к царю сабинян.','Start with the father and daughter at home. Add Romulus to the family at the races. After his signal the father must find the Sabine king in camp.'),
 'epilogue':('Почему сабиняне пошли на Рим?','Why did the Sabines march on Rome?'),
 'fact':('По легенде, во время скачек Ромул подал знак. Римляне похитили девушек, чтобы силой взять их в жёны. Среди них было много сабинянок. Родители попросили своего царя Тита Тация вернуть дочерей. Таций привёл войско к стенам Рима.','Rome had few women. Romulus lured the neighbours to the games and gave a signal while they watched the races. The Romans seized young women to force them into marriage. Many were Sabines.\n\nParents appealed to Titus Tatius, king of the Sabines, demanding their daughters back. Several towns attacked Rome at once. Tatius waited, gathered an army and approached the Roman citadel. How could he get past its walls?'),
 'source':('По легенде у Тита Ливия, I, 9–11. Семья, цветок и реплики придуманы для игры.','Livy I.9–11 recounts the legend. The family, flower and dialogue are fictional.')}
 tips={
 'homeFirst':('Перенеси дом в начало. Там прочли приглашение.','Move the house first. That’s where the invitation arrived.'),
 'gamesFirst':('Скачки идут сразу после приглашения.','Move the races just after the invitation.'),
 'inviteHome':('Где семья могла распечатать приглашение?','Where would the family open the invitation?'),
 'wentHome':('Так семья пропустит праздник. Где выступают всадники?','They’ll miss the games. Where are the horses racing?'),
 'races':('Ромул ждал, пока все увлекутся состязанием.','Romulus waited until all eyes were on the race.'),
 'army':('Отец ищет того, кто командует войском. Где стоят шатры?','Where are the tents of the Sabine army?'),
 'parent':('Кто прочитал приглашение вместе с дочерью?','Who read the invitation with his daughter?'),
 'daughter':('Отец взял на праздник кого-то из семьи.','The father brought a family member along.'),
 'wrongKing':('Таций остался у себя. На играх гостей встречал царь Рима.','Tatius stayed behind. The Roman king hosted the games.'),
 'host':('Пригласи на трибуну того, кто устроил скачки.','Add the man who organised the races.'),
 'missingGirl':('Чей цветок остался на песке?','Whose flower was left in the sand?'),
 'eyewitness':('Кто видел похищение дочери своими глазами?','Who saw his daughter taken away?'),
 'report':('Кто вернулся со скачек один?','Who returned from the games alone?'),
 'sabineKing':('Отцу нужен царь его народа. Ромул правит Римом.','The father needs his own king. Romulus rules Rome.')}
 strings.update({'level.rr_4.'+k:v for k,v in lines.items()})
 strings.update({'ui.story.'+k:v for k,v in tips.items()})
 for j,lang in enumerate(('ru','en')):
  p=C/'i18n'/(lang+'.json')
  t={k:v for k,v in json.loads(p.read_text()).items() if not k.startswith(('level.rr_4.','event.rr_4_beat'))}
  t.update({k:v[j] for k,v in strings.items()})
  write(p,t)
if __name__=='__main__':build()
