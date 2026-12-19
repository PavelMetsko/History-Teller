"""From the Barcids in Spain to the last days of Gaius Gracchus."""
import math

names='Ганнибал Ибер Сагунтиец Проводник Нумидиец Магон Консул Фабий Пехота Сципион Архимед Марцелл Гонец Масинисса Старейшина Эмилиан Тиберий Гай Октавий Назика Богач Земледелец Раб Евн Всадник Союзник Опимий Филократ Флакк Наместник Гражданин Римлянка'.split()
english='Hannibal Iberian Saguntine Guide Numidian Mago Consul Fabius Infantry Scipio Archimedes Marcellus Messenger Masinissa Elder Aemilianus Tiberius Gaius Octavius Nasica Landowner Farmer Slave Eunus Equestrian Ally Opimius Philocrates Flaccus Governor Citizen Woman'.split()
labels={(86,'213'):('Гасдрубал','Hasdrubal'),(80,'214'):('Фламиний','Flaminius'),(77,'210'):('Посол Сагунта','Saguntine envoy')}
def source(n,section):
 if n in (89,90):
  extra=('Ливий, периоха 44','Livy, Periocha 44') if n==89 else ('Ливий, периоха 52','Livy, Periocha 52')
  return 'Аппиан, «Пунические войны», '+section+'. '+extra[0],'Appian, Punic Wars '+section+'. '+extra[1]
 if n in (83,86,87):book=('Тит Ливий','Livy')
 elif n==84:book=('Плутарх, «Марцелл»','Plutarch, Marcellus')
 elif n<=88:book=('Полибий, «Всеобщая история»','Polybius, Histories')
 elif n<=90:book=('Аппиан, «Пунические войны»','Appian, Punic Wars')
 elif n<=92:book=('Аппиан, «Гражданские войны»','Appian, Civil Wars')
 elif n==93:book=('Диодор Сицилийский, «Историческая библиотека»','Diodorus, Library of History')
 elif n<=96:book=('Плутарх, «Тиберий Гракх»','Plutarch, Tiberius Gracchus')
 else:book=('Плутарх, «Гай Гракх»','Plutarch, Gaius Gracchus')
 return book[0]+', '+section,book[1]+' '+section

branches={}
def wrong(n,i,team,ru,en):
 branches[n,i,team]=(ru,en,[tuple(map(int,team.split(',')))])
wrong(76,0,'209,208','Ганнибал ещё ребёнок. Кто привёз его сюда?','Hannibal is a child. Who brought him?')
wrong(77,0,'222,210','Старейшина остался в Карфагене. У кого просить защиты?','The elder stayed in Carthage. Who might protect the town?')
wrong(78,0,'175,208','Слон дорогу не знает. Нужен местный житель.','The elephant needs someone local to guide it.')
wrong(79,0,'167,213','Магон выдаст засаду. Кто ускачет быстрее?','Mago would give away the trap. Who can ride away?')
wrong(80,0,'214,167','Римляне идут внизу. Кто прячется наверху?','The Romans are below. Who hides above?')
wrong(81,1,'208,167','Солдат уже рвётся в бой. Кто удержит его на холме?','The soldier is eager to fight. Who keeps him on the hill?')
wrong(82,1,'167,208','До самого Ганнибала ещё далеко. Кто держит центр?','Hannibal is far behind. Who holds the centre?')
wrong(83,0,'167,130','Рим только что проиграл. Кому открывают ворота?','Rome just lost. Who is being welcomed?')
wrong(84,1,'218,219','Марцелл командует издали. Кто у самой стены?','Marcellus commands from afar. Who is at the wall?')
wrong(85,1,'165,217','Моряк подсказал путь. Кто полезет на стену?','The sailor showed the way. Who will climb the wall?')
wrong(86,1,'220,213','Гонец уже покинул Гасдрубала. Кто патрулирует дорогу?','The messenger has left Hasdrubal. Who patrols the road?')
wrong(87,0,'212,221','Всадник верен царевичу. Но кто поможет вернуть трон?','The rider is loyal. Who can help win the throne?')
wrong(88,0,'175,167','Слон уже здесь! Кто успеет перестроить легион?','The elephant is here! Who can change the formation?')
wrong(89,2,'190','Римлянина за ворота не пустят. Кто говорит за город?','The Roman is locked out. Who speaks for the city?')
wrong(90,0,'223,167','Легионер ждёт штурма. Кто спроектирует насыпь?','The soldier awaits the assault. Who designs the mole?')
wrong(91,2,'228','У богача теперь два поля. Кто остался без земли?','The owner now has two fields. Who lost his?')
wrong(92,2,'229,228','Семья уже продала участок. Кого принудят к труду?','The family sold up. Who will be forced to work?')
wrong(93,1,'231,228','Хозяин не пойдёт за Евном. Кто хочет свободы?','The owner will not follow Eunus. Who wants freedom?')
wrong(94,2,'224,229','Земледелец только за. Кто боится потерять землю?','The farmer agrees. Who fears losing land?')
wrong(95,0,'238,224','Гражданин голосует. У кого есть право вето?','A citizen can vote. Who holds a veto?')
wrong(96,1,'227,224','Тиберий остался на площади. Кто передаст слух?','Tiberius stayed outside. Who brings news?')
wrong(97,2,'239,225','Гай провёл закон. Кто выдаёт зерно?','Gaius passed the law. Who sells the grain?')
wrong(98,2,'237,229','Пострадавший может дать показания. Кто вынесет решение?','The victim can testify. Who gives a verdict?')
wrong(99,2,'233,225','Гай поддерживает союзника. Кто возразит?','Gaius supports the ally. Who objects?')
wrong(100,2,'225,236','Флакк остался в городе. Кто последовал за Гаем?','Flaccus stayed in town. Who followed Gaius?')

def play(n,i,actors,t,pose,line,ease):
 j=225+(n-76)*3+i
 u=ease(t/.39)
 v=ease((t-.38)/.52)
 step=abs(math.sin(t*15))
 impact=math.sin(math.pi*ease((t-.53)/.28))
 def pair(k,x=320,h=213,y=338):return pose('p'+str(k),x,h,y)
 if j==249:return [pair(j,214+200*ease(t),178,299+6*math.sin(11*t))]
 if j==261:return [pose(217,320,206),pose(167,213-62*v,154),pose(167,427+62*v,154)]
 if j==262:
  return [pose(208,320,103,209),pose(167,196-52*u,169),pose(167,444+52*u,169),pose(175,320,88+111*v,225+115*v-5*step)] if t<.8 else [pair(262,320,211,338-4*step)]
 if j==245:
  return [pose(216,139+51*u,160),pose(167,320,181),pose(216,501-51*u,160)] if t<.54 else [pair(245,320,199+14*v)]
 if j==297:
  return [pose(236,156+64*u,185),pose(225,448-47*u,193)] if t<.4 else [pose(236,220,187),pose(225,401,192),pose('p304',319,55,339-52*impact)]
 if j==298:
  return [pose(225,399+108*u,154,294),pair(298,216+76*v,165+16*v,337-5*step)] if t<.76 else [pair(298,330+55*v,205)]
 if j==299:
  if t<.31:return [pair(300,171,126,287),pair(299,317+99*u,156,337-6*step)]
  if t<.68:return [pair(301,263+116*v,199,337-4*step)]
  return [pair(302,320,192+18*v)]
 if t<.38:
  return line(actors,u)
 if j in (248,257,282,283,294,295,296):
  # Keep the actual portraits present when identities matter more than the crowd.
  a,b=actors[:2]
  result=[pose(a,201+31*v,195,337-6*impact),pose(b,439-31*v,193,338)]
  if j==283:result=[pose(238,188,163),pose(226,336+40*v,162),pose(224,484+28*v,155)]
  if j==295:result.append(pose('p304',320,61,295-25*impact))
  if j==283:result.append(pose('p303',269,76))
  if j==257:result.append(pose(203,263+113*v,44,285-21*impact))
  if j==296:result.append(pose('p303',320,89))
  return result
 if j in (232,233,235,238,244,253,259,268,277,286,297):
  return [pair(j,251+134*v,184+12*v,338-6*step)]
 if j in (229,234,236,237,239,247,251,256,263,278,281,286):
  return [pair(j,283+57*v+13*impact,193+17*v+9*impact,339-9*impact)]
 if j in (227,228,231,240,243,246,249,250,255,258,261,265,267,274,279,280,285,289,292):
  return [pair(j,314+12*v,191+22*v,338-4*impact)]
 return [pair(j,320,185+26*v,338-5*impact)]

films={
78:[
('Ганнибал выбрал путь в Италию через Альпы.','Hannibal chose a route across the Alps into Italy.'),
('На узких тропах войско растянулось на много миль.','On narrow trails the army stretched for miles.'),
('Следом за людьми на перевал поднимались слоны.','Elephants climbed the pass behind the men.'),
('На спуске под свежим снегом скрывался лёд.','On the descent fresh snow hid sheets of ice.'),
('Многие так и остались в горах.','Many never made it out of the mountains.'),
('Через пятнадцать дней перед уцелевшими открылась Италия.','After fifteen days the survivors looked out over Italy.')],
82:[
('У Канн римляне поставили пехоту тесными рядами.','At Cannae Roman infantry packed into deep ranks.'),
('Ганнибал выдвинул середину строя навстречу римлянам.','Hannibal pushed his centre forward to meet them.'),
('Под натиском легионов центр стал отступать.','The centre fell back under Roman pressure.'),
('Легионы оказались между двумя крыльями вражеской армии.','The legions pushed between the enemy wings.'),
('Сзади дорогу перекрыла конница Ганнибала.','Hannibal’s cavalry sealed off the rear.'),
('В окружении погибли десятки тысяч римлян.','Tens of thousands of Romans died inside the ring.')],
88:[
('У Замы Ганнибал выставил впереди слонов.','At Zama Hannibal put his elephants in front.'),
('Сципион заранее изменил строй легионов.','Scipio had changed his formation in advance.'),
('Между отрядами он оставил прямые проходы.','He left straight lanes between units.'),
('Часть слонов промчалась по этим коридорам.','Some elephants charged straight down the lanes.'),
('Тем временем из погони вернулась конница Сципиона.','Meanwhile Scipio’s cavalry returned from pursuit.'),
('Всадники ударили с тыла. Ганнибал проиграл войну.','The riders struck from behind. Hannibal lost the war.')],
90:[
('Эмилиан решил закрыть карфагенянам выход в море.','Aemilianus decided to cut Carthage off from the sea.'),
('Римляне перегородили вход в порт насыпью.','The Romans built a barrier across the harbour mouth.'),
('Горожане тайно прорыли другой выход и вывели корабли.','The defenders secretly dug another exit and sailed out.'),
('Но римляне прорвались в город. Бои шли шесть дней.','But Rome broke into the city. Fighting lasted six days.'),
('Те, кто укрылся в крепости, стали сдаваться.','People sheltering in the citadel began to surrender.'),
('В 146 году до н. э. римляне разрушили Карфаген.','In 146 BC Rome destroyed Carthage.')],
96:[
('На выборах Тиберия предупредили о нападении.','At the election Tiberius was warned of an attack.'),
('В шуме он показал на голову. Его жизнь в опасности!','Unable to shout over the crowd, he pointed to his head.'),
('В сенат передали, будто Тиберий просит корону.','Word reached the Senate that he wanted a crown.'),
('Сенатор Назика повёл толпу на Капитолий.','Senator Nasica led a mob to the Capitol.'),
('Тиберия убили. Вместе с ним погибли сотни людей.','Tiberius was killed along with hundreds of others.'),
('Через десять лет трибуном станет его брат Гай.','Ten years later his brother Gaius would become tribune.')]}
