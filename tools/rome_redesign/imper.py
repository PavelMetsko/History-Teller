"""From the succession of Tiberius to the last Flavian emperor."""
import math

names='Тиберий Германик Сеян Калигула Преторианец Клавдий Бритт Инженер Агриппина Нерон Британник Боудикка Светоний Мать Гончар Пизон Милих Сцевин Гальба Отон Вителлий Веспасиан Тит Защитник Отец Дочка Плиний Ректина Домициан Децебал Стефан Гладиатор'.split()
english='Tiberius Germanicus Sejanus Caligula Praetorian Claudius Briton Engineer Agrippina Nero Britannicus Boudicca Suetonius Mother Potter Piso Milichus Scaevinus Galba Otho Vitellius Vespasian Titus Defender Father Daughter Pliny Rectina Domitian Decebalus Stephanus Gladiator'.split()
labels={(151,293):('Август','Augustus'),(156,308):('Херея','Chaerea'),(156,238):('Горожанин','Citizen'),(173,238):('Горожанин','Citizen')}
for n in (155,161,164,175):labels[n,308]=('Стражник','Guard')
def source(n,section):
 if n in (151,152,153,154,160,161,162,163,164,165):book=('Тацит, «Анналы»','Tacitus, Annals')
 elif n in (155,158,174):book=('Кассий Дион, «Римская история»','Cassius Dio, Roman History')
 elif n in (167,168,169):book=('Тацит, «История»','Tacitus, Histories')
 elif n==170:book=('Иосиф Флавий, «Иудейская война»','Josephus, Jewish War')
 elif n in (171,172):book=('Плиний Младший, «Письма»','Pliny the Younger, Letters')
 else:
  ru,en={156:('Калигула','Caligula'),157:('Клавдий','Claudius'),159:('Клавдий','Claudius'),166:('Нерон','Nero'),173:('Тит','Titus'),175:('Домициан','Domitian')}[n]
  book=('Светоний, «'+ru+'»','Suetonius, '+en)
 return book[0]+', '+section,book[1]+' '+section

films={
157:[('Калигулу убили. Его дядя Клавдий бежит по дворцу.','Caligula is dead. His uncle Claudius flees.'),
 ('В комнату входит солдат императорской охраны.','An imperial guard enters the room.'),
 ('Под занавеской видны чьи-то ноги.','Feet stick out below a curtain.'),
 ('Клавдий ждёт смерти. Солдат называет его императором.','Claudius expects death. The guard hails him as emperor.'),
 ('Охранник ведёт Клавдия в казармы.','The guard takes Claudius to camp.'),
 ('Остальные солдаты поддерживают выбор.','The other soldiers back the choice.')],
163:[('Загорелись лавки у Большого цирка.','Shops catch fire near the Circus Maximus.'),
 ('Мать находит дочку среди бегущих людей.','A mother finds her daughter in the crowd.'),
 ('Ветер гонит огонь по узким улицам.','Wind drives flames through the narrow streets.'),
 ('Солдат показывает семье путь из огня.','A soldier shows them a way out.'),
 ('Нерон открывает свои сады для погорельцев.','Nero opens his gardens to the homeless.'),
 ('На эту ночь у семьи есть крыша над головой.','Tonight the family has shelter.')],
171:[('Над Везувием выросло облако в форме сосны.','A cloud shaped like a pine rises above Vesuvius.'),
 ('На рынок падают лёгкие камни. Это пемза.','Light stones called pumice fall on the market.'),
 ('На крышах уже целые сугробы пемзы.','Pumice piles up on the roofs.'),
 ('Отец несёт дочку к воротам.','A father carries his daughter to the gates.'),
 ('Наша семья успела выйти из города.','Our family gets out in time.'),
 ('Позже раскалённый пепел накрыл Помпеи.','Later, burning ash engulfs Pompeii.')]}
branches={}

def wrong(n,i,team,ru,en):
 branches[n,i,team]=(ru,en,[tuple(map(int,team.split(',')))])
wrong(151,2,'304,244','Сенатор читает завещание. Кто даёт присягу?','Who takes a military oath?')
wrong(152,0,'304,167','Тиберий в Риме. Кто рядом с легионером?','Tiberius is in Rome. Who commands here?')
wrong(153,1,'167,305','Кому из выживших знакома дорога?','Which survivor knows the path?')
wrong(154,1,'306,304','Сеян остался в столице. Кто повезёт письмо?','Sejanus stayed in Rome. Who carries the letter?')
wrong(155,0,'306,304','Сеян не должен узнать о приказе заранее.','Sejanus must not know in advance.')
wrong(156,1,'238,307','Пароль получает только офицер охраны.','Only the guard officer gets the password.')
wrong(157,0,'308','Охранник никого не боится. Кто прячется?','The guard has no reason to hide.')
wrong(157,1,'309,167','В покои может пройти солдат личной охраны.','Who serves in the palace guard?')
wrong(158,0,'165,309','Император приедет после первых боёв.','The emperor comes after the fighting starts.')
wrong(159,1,'309,165','Моряк знает море. А кто составит план?','Who can design a harbour?')
wrong(160,2,'309,314','Британник уже сын Клавдия. Кого усыновят?','Britannicus is already his son.')
wrong(161,1,'312,313','Нерон на берегу. Кто управляет судном?','Nero is ashore. Who sails the ship?')
wrong(162,2,'316,310,315','Кто держит строй по приказу Светония?','Who holds the line for Suetonius?')
wrong(163,2,'167,317','Солдат вывел семью. Кому принадлежат сады?','Who owns the gardens?')
wrong(164,2,'317,308','Мать осталась в садах. Кто делает посуду?','Who makes pots?')
wrong(165,1,'321,319','Пизон остался на встрече. Кто работает в доме?','Who works in the house?')
wrong(166,0,'313,167','Нерон в Риме. Кто выступил в Испании?','Who rebelled in Spain?')
wrong(167,1,'308,322','Гальба уже отказался платить. Кто его соперник?','Who is Galba’s rival?')
wrong(168,0,'323,167','Отона выбрали в столице. Кто у реки?','Otho is in the capital. Who is at the Rhine?')
wrong(169,1,'165,326','Тит остался с войском. Кто поехал в Египет?','Titus stayed behind. Who sailed to Egypt?')
wrong(170,0,'167,327','Защитник за стеной. Кто командует римлянами?','Who commands the Romans outside?')
wrong(171,0,'167,329','Солдат у ворот. Кто ищет дочку?','Who is looking for his daughter?')
wrong(172,2,'331,330','Судьба Ректины неизвестна. Кто вёл корабль?','Who sailed the ship?')
wrong(173,2,'325,335','Веспасиан не дожил до открытия. Кто его сын?','Who opened the arena after Vespasian died?')
wrong(174,2,'167,332','Кто получит золото на другом берегу?','Who gets the gold across the river?')
wrong(175,1,'308','Стражник остался на посту. Кто проходит дальше?','Who walks past the guard?')

# Staging for arrival, contact and exit in each scene.
contacts={
 152:(360,0,0),153:(0,0,361),155:(0,0,362),157:(0,363,365),
 158:(0,366,0),159:(0,367,0),160:(0,368,0),161:(369,0,0),
 162:(370,0,371),163:(0,373,0),164:(0,0,374),165:(0,0,375),
 167:(376,377,0),168:(0,0,378),169:(379,0,0),170:(0,380,0),
 171:(381,382,383),173:(0,0,385),175:(0,0,386)}
props={
 151:(275,275,276),152:(0,275,275),153:(276,0,0),154:(276,275,275),
 155:(275,275,0),156:(0,275,0),158:(281,0,274),159:(280,0,280),
 160:(0,0,275),161:(0,281,0),164:(0,275,0),165:(275,273,0),
 166:(276,275,0),167:(0,0,272),168:(276,275,0),169:(0,275,280),
 170:(275,0,0),172:(275,275,281),173:(275,274,0),174:(0,275,272)}
def play(n,i,actors,t,pose,line,ease):
 a=ease(t/.31)
 u=ease((t-.3)/.55)
 end=ease((t-.68)/.31)
 rise=math.sin(math.pi*u)
 walk=abs(math.sin(18*t))*6
 k=n,i
 def pair(id,x=320,h=209,y=339):
  return pose('p'+str(id),x,h+7*rise,y-walk*.5)
 if k==(157,0):return [pose(309,168+296*ease(t),196,338-walk)]
 if k==(157,1):
  if t<.24:return [pose(308,132+100*a,188)]
  if t<.72:return [pair(363,318,195+33*u)]
  return [pair(364,320,228)]
 if k==(157,2) and t>.29:return [pair(365,320,221,336-30*rise)]
 if k==(163,0):return [pose(317,142+92*a,190),pose(329,506-161*ease(t),125,338-walk)]
 if k==(163,1):return [pose(329,118+139*ease(t),107,338-walk),pair(373,304+118*ease(t),167,335-walk)]
 if k==(171,2):return [pose(167,491,172),pair(383,158+191*ease(t),177,337-walk)]
 if k==(175,1):return [pose(334,175+277*ease(t),201,337-walk)]
 if k==(165,1):return [pose(321,200),pose(320,447),pose(273,223+162*u,75,273-59*rise)]
 if k==(156,2):return [pose(307,410-58*a,202,337-walk),pose(308,134+99*u,183),pose(273,205+71*u,55,289-62*u)]
 if k==(166,2):return [pose(313,468-105*a),pose(308,226-103*ease(t),175,338-walk)] if t<.79 else [pose(313,363)]
 if k==(161,2):return [pose(312,457-26*a),pose(308,140+131*ease(t),193,338-walk)]
 if k==(161,1):
  return [pose(281,305+72*u,142,219-9*rise+54*end),pose(165,162,165),pose(312,512-104*end,170,338-walk)]
 if k==(174,0) or k==(170,2) or k==(162,1):
  return [pose(actors[0],163+74*a-44*end,183,336-walk),pose(actors[1],485-89*a+45*end,188,336-walk)]
 if k==(159,2):return [pose(281,359-61*u,124,206-walk),pose(311,152+47*a,172),pose(165,468,159),pose(280,388-101*u,69,338-18*rise)]
 if k==(160,0):return [pose(309,192+36*a),pose(314,484-93*u,141,338-walk)]
 if k==(175,0):return [pose(308,445),pose(334,145+133*ease(t),187,338-walk)]
 p=contacts.get(n,(0,0,0))[i]
 if p and t>.29:
  if p==361:return [pose(211,148,136),pose(167,492,144),pair(p,321,177)]
  if p==362:return [pair(p,412-167*u,188,337-walk)]
  if p==371:return [pose(316,482,139,289),pair(p,250+34*rise,168,338-12*rise)]
  if p in (366,378,380,386):return [pair(p,303+39*rise,203,336-12*rise)]
  if p==381:return [pair(p,318,203)]
  if p==382:return [pair(p,319,197-22*u,340)]
  return [pair(p)]
 prop=props.get(n,(0,0,0))[i]
 if prop==281:return [pose(281,251+124*ease(t),155,237-walk),pose(actors[0],164+45*a,153),pose(actors[1],466-41*a,165)]
 if k==(167,2):
  return [pose(322,483+23*end,149,268),pose(323,140+51*a,193),pose(308,380-52*u,169,337-walk)]
 people=line(actors,a-.3*end)
 if prop:
  left,right=(394,239) if k in ((151,1),(151,2),(156,1),(159,0),(168,1),(172,2)) else (239,394)
  people.append(pose(prop,left+(right-left)*u,69+17*rise,288-58*rise))
 return people
