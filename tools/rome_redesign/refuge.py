"""Livy I.8. The encounter at the gate is a fictional framing device."""
import json
from pathlib import Path
from founding import write
C=Path("Content")
prefix="rr_ref_"
def key(k):return prefix+k
def build():
 people={'r':('Ромул','Romulus'),'v':('Старейшина','Elder'),'p':('Беглец','Fugitive')}
 places={'market':('Рынок','Market','торговать','trade'),'gate':('Ворота','Gate','впустить','admit'),'hall':('Совет','Council','совещаться','advise'),'grove':('Роща','Grove','укрыть','shelter')}
 strings={}
 rules=[]
 def meet(name,scene,pair,ru,en,require=None,give=None):
  actors=[dict(var=a,tags=[key(a)],flags=[require[1]] if require and a==require[0] else []) for a in pair]
  who,flag=give or (pair[0],'seen')
  rules.append(dict(id=key(name),priority=30 if require else 10,trigger=dict(sceneTags=[key(scene)],actors=actors),effects=[dict(type='setFlag',target=who,flag=flag)]))
  strings['event.'+key(name)]=(ru,en)
 meet('refused','gate','vp','«Чужих не пускаем!»','“No strangers allowed!”',give=('p','refused'))
 meet('guest','gate','rp','«Входи, гость!»','“Welcome, traveller!”')
 meet('watch','gate','rv','«Кого мы тут ждём?»','“Who are we waiting for?”')
 meet('asylum','grove','rp','«Здесь тебя никто не тронет».','“You’re safe here.”',('p','refused'),('r','sheltered'))
 meet('rest','grove','rp','«Присядь с дороги».','“Rest here a while.”')
 meet('lost','grove','vp','«Тебе нужен сам царь».','“You need the king himself.”')
 meet('scout','grove','rv','«Тут хватит места для домов».','“There’s room for houses here.”')
 meet('senate','hall','rv','Старейшина вошёл в сенат.','The elder joins the Senate.',('r','sheltered'),('r','senate'))
 meet('early','hall','rv','«А кто будет жить в городе?»','“Who will live in our city?”')
 meet('petition','hall','rp','«Мне бы крышу над головой…»','“I just need a place to stay…”')
 meet('wait','hall','vp','«Без царя мы не решим».','“Only the king can decide.”')
 meet('meal','market','rp','«Спасибо за обед! А где мне спать?»','“Thanks for lunch! Where can I sleep?”')
 meet('poor','market','vp','«А денег у меня нет…»','“But I have no money…”')
 meet('price','market','rv','«Зерна хватит на всех?»','“Do we have enough grain?”')
 for k,v in people.items():strings['char.'+key(k)]=v
 for k,v in places.items():
  strings['scene.'+key(k)]=v[:2]
  strings['scene.'+key(k)+'.action']=v[2:]
 for kind,new in [('rules',rules),('characters',[dict(id=key(k),name=v[0],emoji='🏺',tags=[key(k)]) for k,v in people.items()]),('scenes',[dict(id=key(k),slots=2,name=v[0],action=v[2],emoji='🏛️',tags=[key(k)]) for k,v in places.items()])]:
  p=C/'rome'/(kind+'.json')
  write(p,[x for x in json.loads(p.read_text()) if not x['id'].startswith((prefix,'rr_3_beat'))]+new)
 level=dict(id='rr_3',epoch='rome_redesign',order=30,act='Легенды царского Рима',panels=3,cover=key('gate'),music='italy_tension',
  scenes=list(map(key,places)),characters=list(map(key,people)),
  solution=[dict(scene=key(k),characters=list(map(key,v))) for k,v in [('gate','vp'),('grove','rp'),('hall','rv')]],
  goal={'all':[{'flag':{'char':key('r'),'is':'senate'}}]},factCard=dict(accuracy='legend'))
 write(C/'rome_redesign/levels/rr_3.json',level)
 lines={
 'title':('Чужак у ворот','A stranger at the gate'),
 'goal':('Кого Ромул приютил, а с кем стал советоваться?','Who was turned away? Who joined the Senate?'),
 'intro':('У Рима уже есть стены, но почти нет жителей. У ворот стоит беглец. Старейшина боится впускать чужака. А Ромул хочет, чтобы в городе стало больше людей.','Rome had walls but hardly any people. One day a fugitive came to the gate. The elder feared strangers. Romulus wanted more people to settle in Rome.'),
 'start':('Кто отказал путнику у ворот?','Who turned the stranger away?'),
 'second':('Где царь укроет беглеца?','Where can the king shelter him?'),
 'third':('Кого царь попросит о совете?','Who will advise the king?'),
 'solo.gate':('Кто по другую сторону ворот?','Who’s on the other side?'),
 'solo.grove':('Кто здесь ищет защиты? Кто её даст?','Who needs protection? Who can offer it?'),
 'solo.hall':('Кто с кем решает судьбу Рима?','Who will discuss Rome’s future?'),
 'solo.market':('Кто с кем торгуется?','Who’s bargaining with whom?'),
 'plea':('«Пустите хоть на одну ночь!»','“Just for one night, please!”'),
 'denied':('«А если за тобой погоня?»','“What if someone’s after you?”'),
 'appeal':('«Царь, мне некуда идти».','“My king, I have nowhere to go.”'),
 'hand':('«Вставай. Оставайся с нами».','“Get up. Stay with us.”'),
 'question':('«Где поселим новых римлян?»','“Where can our newcomers live?”'),
 'answer':('«У реки. Там и вода, и земля».','“By the river. Water and farmland.”'),
 'invite':('«Мне нужен твой совет. Войдёшь в сенат?»','“Will you advise me in the Senate?”'),
 'hint':('Пусть старейшина остановит беглеца у ворот. В роще за него вступится Ромул. А в совет царь пригласит того, с кем был не согласен.','Have the elder turn the fugitive away. Let Romulus shelter him in the grove. The king then seeks advice from the man who disagreed with him.'),
 'epilogue':('Как в Риме появились первые сенаторы?','Who were Rome’s first senators?'),
 'fact':('По легенде, Ромул разрешил беглецам укрываться в роще. Так в Риме появились новые жители. А чтобы решать дела города, царь собрал совет из ста человек. Этот совет назвали сенатом. Царей потом изгнали, а сенат остался.','Legend says Romulus opened a refuge between two groves. People fled there from nearby towns. It made no difference whether they were free or had escaped slavery. Rome gained new inhabitants.\n\nTo help him govern the growing city, Romulus chose a hundred men as advisers. That was how the Romans explained the birth of the Senate. Long after Rome expelled its kings, the Senate remained.'),
 'source':('Тит Ливий, I, 8. Беглец, старейшина и их разговоры придуманы для игры.','Livy I.8. The fugitive, the elder and their conversations are fictional.')}
 tips={
 'gateFirst':('Начни с ворот. Там путнику отказали.','Start at the gate, where the traveller was turned away.'),
 'groveFirst':('Перенеси рощу во второй кадр. Беглец всё ещё в опасности.','Move the grove to the second panel. The fugitive is still in danger.'),
 'atGate':('Где чужаку могли преградить вход в город?','Where could someone bar his way into town?'),
 'trade':('Обед закончится. А где беглец будет в безопасности?','Lunch won’t last. Where will the fugitive be safe?'),
 'trees':('Убежище было среди деревьев.','Look for shelter among the trees.'),
 'seats':('Где собирались советники царя?','Where did the king’s advisers meet?'),
 'traveller':('Кому пришлось просить впустить его в Рим?','Who had to ask to enter Rome?'),
 'refusal':('Ромул рад новым людям. Кто боялся чужих?','Romulus welcomes newcomers. Who fears strangers?'),
 'homeless':('За воротами остался человек. Приведи его в рощу.','Someone was left outside. Bring him to the grove.'),
 'protection':('Кто может отменить отказ старейшины?','Who can overrule the elder?'),
 'appoint':('Кто выбирает себе советника?','Who chooses his adviser?'),
 'adviser':('Царь хочет услышать того, кто с ним спорил.','The king wants advice from the man who disagreed with him.')}
 strings.update({'level.rr_3.'+k:v for k,v in lines.items()})
 strings.update({'ui.story.'+k:v for k,v in tips.items()})
 for j,lang in enumerate(('ru','en')):
  p=C/'i18n'/(lang+'.json')
  t={k:v for k,v in json.loads(p.read_text()).items() if not k.startswith(('level.rr_3.','event.rr_3_beat'))}
  t.update({k:v[j] for k,v in strings.items()})
  write(p,t)
if __name__=='__main__':build()
