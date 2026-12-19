"""Last years of Caesar and the rise of Augustus."""
import math
names='Фарнак Астроном Антоний Брут Кассий Октавиан Лепид Цицерон Секст Агриппа Цезарион Галл Фраат Вар Арминий Ливия'.split()
english='Pharnaces Astronomer Antony Brutus Cassius Octavian Lepidus Cicero Sextus Agrippa Caesarion Gallus Phraates Varus Arminius Livia'.split()
labels={(135,292):('Требоний','Trebonius'), (149,262):('Мастер','Sculptor')}
for n in range(148,151):labels[n,293]=('Август','Augustus')
for n in (134,136,137,138,147):labels[n,238]=('Горожанин','Citizen')
def source(n,section):
 if n==135:return ("Плутарх, «Брут», 17","Plutarch, Brutus 17")
 if n<=135:book=('Плутарх, «Цезарь»','Plutarch, Caesar')
 elif n==136:book=('Светоний, «Божественный Юлий»','Suetonius, Julius Caesar')
 elif n==139:book=('Плутарх, «Цицерон»','Plutarch, Cicero')
 elif n in (137,138,140,142):book=('Аппиан, «Гражданские войны»','Appian, Civil Wars')
 elif n<=146:book=('Плутарх, «Антоний»','Plutarch, Antony')
 elif n<=149:book=('«Деяния божественного Августа»','Res Gestae Divi Augusti')
 else:book=('Кассий Дион, «Римская история»','Cassius Dio, Roman History')
 return book[0]+', '+section,book[1]+' '+section

films={
135:[('Брут и Требоний договариваются, как разделить друзей.','Brutus and Trebonius plan to separate the friends.'),
 ('Цезарь идёт на заседание. С ним Антоний.','Caesar arrives at the meeting with Antony.'),
 ('У входа Требоний заводит с Антонием разговор.','Trebonius stops Antony for a word at the door.'),
 ('Цезарь входит один. К нему подходит Брут.','Caesar enters alone. Brutus approaches.'),
 ('Заговорщики убивают Цезаря.','The conspirators kill Caesar.'),
 ('Кто теперь будет править Римом?','Who will govern Rome now?')],
140:[('Антоний проложил путь через болото.','Antony has built a path across the marsh.'),
 ('Кассий теряет свой лагерь.','Cassius loses his camp.'),
 ('А на другом краю поля Брут побеждает Октавиана.','Across the field Brutus defeats Octavian.'),
 ('Кассий видит только своё поражение.','Cassius sees only his own defeat.'),
 ('Кассий погиб. Бруту придётся сражаться одному.','Cassius is dead. Brutus must fight alone.'),
 ('Через три недели союзники побеждают Брута.','Three weeks later the allies defeat Brutus.')],
144:[('Агриппа перекрыл выход из залива.','Agrippa blocks the way out.'),
 ('В разгар боя между кораблями открылся проход.','A gap opens between the ships.'),
 ('Клеопатра выводит свои корабли в море.','Cleopatra leads her ships out to sea.'),
 ('Антоний покидает бой вслед за ней.','Antony leaves the battle to follow her.'),
 ('Вдвоём они возвращаются в Египет.','The pair return to Egypt.'),
 ('У Акция оставшийся флот проиграл Октавиану.','At Actium Octavian defeats the remaining fleet.')],
150:[('Арминий давно служит Риму. Вар ему доверяет.','Arminius has served Rome. Varus trusts him.'),
 ('По совету Арминия Вар поворачивает в лес.','Varus takes the forest route on his advice.'),
 ('По узкой тропе идут три легиона.','Three legions file down the narrow path.'),
 ('Арминий уже на другой стороне. Он ждёт у вала.','Arminius now waits with his men at the rampart.'),
 ('Воины Арминия бьют по частям длинной колонны.','His warriors attack sections of the long column.'),
 ('Рим потерял все три легиона.','Rome has lost all three legions.')]
}
branches={}

def wrong(n,i,team,ru,en):
 branches[n,i,team]=(ru,en,[tuple(map(int,team.split(',')))])
wrong(131,2,'167,256','Письмо готово. Кто повезёт его в Рим?','Who takes the letter to Rome?')
wrong(132,0,'289','Астроном измеряет год. Кто работает на земле?','Who works the soil?')
wrong(133,2,'291,256','Цезарь уже получил власть. Кто её передал?','Who gave Caesar power?')
wrong(134,1,'256,290,291','Брут услышит об этом позже. Кто хлопал на площади?','Brutus hears later. Who applauded?')
wrong(135,1,'290,291,256','Брут уже в зале. Кто задержит Антония?','Brutus is inside. Who delays Antony?')
wrong(136,1,'293,244','Сенатор остался в Риме. Кто привёз весть?','The senator stayed behind. Who brought news?')
wrong(137,1,'291,290','Брут дал согласие. Кто слушает речь?','Brutus agreed. Who listens?')
wrong(138,1,'238,290,293','Здесь встречаются три полководца.','Only the three commanders meet here.')
wrong(139,2,'295,290','Антоний отдал приказ. Кто его исполнит?','Who carries out Antony’s order?')
wrong(140,0,'291,290','Брут атакует в другом месте. Кто у болота?','Brutus fights elsewhere. Who holds the marsh?')
wrong(141,2,'266,271','Гонец своё дело сделал. Кого пригласила царица?','Whom did the queen invite?')
wrong(142,1,'165,296','Секст в море. Кто отвечает за Рим?','Sextus is at sea. Who speaks for Rome?')
wrong(143,0,'266,293','Октавиан вырос в Риме. Кто сын царицы?','Which boy is Cleopatra’s son?')
wrong(144,2,'266,297','Агриппа остался в бою. Кто ушёл за царицей?','Agrippa stayed. Who followed Cleopatra?')
wrong(145,1,'266,293','Октавиан победил. Кто поверил ложной вести?','Who believed the false report?')
wrong(146,1,'298,293','Октавиан не оставил царя. Кого он назначил?','Octavian chose an official, not a king.')
wrong(147,2,'293,244','Сенатор дал имя. Кто служит в армии?','The senator gave a name. Who serves?')
wrong(148,2,'264,293','Знамя теперь у царя. Кто он?','Which king now holds the standard?')
wrong(149,2,'293,262,244','Сенатор сделал заказ. Кто жена Августа?','Who is Augustus’s wife?')
wrong(150,2,'301,302','Вар отстал. Кто попал в засаду на тропе?','Varus fell behind. Who is ambushed?')

# Staged interactions and props for each frame, in reading order.
contact={
 131:(0,342,334),132:(0,0,343),133:(0,344,0),134:(0,345,0),
 135:(346,0,347),136:(0,348,0),137:(0,349,0),138:(0,350,0),
 140:(351,352,350),141:(0,0,353),142:(0,0,354),143:(0,355,0),
 144:(0,356,0),148:(330,0,357),149:(0,0,0),150:(0,0,359)}
items={
 131:(273,0,0),132:(280,274,0),133:(276,0,275),134:(286,0,0),
 136:(275,0,275),138:(275,0,274),139:(0,277,0),141:(275,275,0),
 142:(281,280,0),143:(286,0,275),144:(281,0,0),145:(0,0,275),
 146:(286,275,280),147:(275,274,276),148:(0,276,0),149:(0,275,0),
 150:(275,0,0)}
def play(n,i,actors,t,pose,line,ease):
 a=ease(t/.30)
 u=ease((t-.30)/.54)
 end=ease((t-.69)/.28)
 hit=math.sin(math.pi*u)
 walk=6*abs(math.sin(18*t))
 k=(n,i)
 def pair(id,x=320,h=209,y=338):
  return pose('p'+str(id),x,h+7*hit,y-walk*.5)
 if k==(135,1):
  return [pose(256,343+162*ease(t),175-52*u,293-37*u-walk),pose(292,134+61*a,178),pose(290,276+62*a,181)]
 if k==(140,1):
  return [pose(292,151,154,301),pair(352,388+19*hit,179)]
 if k==(144,1):
  if t<.44:return [pose(297,146,153),pair(356,388,148,224-walk)]
  return [pose(297,151,149),pose(290,281+87*end,160,332-walk),pose(266,392+96*u,176,336-walk)]
 if k==(149,2):
  return [pose(262,141+28*a,149,339-walk),pose(303,337-42*a,186),pose(293,525-78*a,198)]
 if k==(150,1):
  return [pose(301,306+153*ease(t),192,330-walk),pose(167,142+136*ease(t),166,336-walk)]
 p=contact.get(n,(0,0,0))[i]
 if p and t>.31:
  if p in (342,347,351,359):return [pair(p,301+46*hit,216,337-17*hit)]
  if p in (334,348):return [pose(271,156,159,333-walk),pair(p,383)]
  if p in (345,349):return [pose(238,505,149),pair(p,256,186)]
  if p==350:return [pair(p,240,175),pose(294 if n==138 else 291,493-36*u,163)]
  if p==354:return [pose(293,154,143),pair(p,381,172,332-12*hit)]
  if p==355:return [pose(290,159,164),pair(p,390,194)]
  if p==330:return [pair(p,316+28*hit,183),pose(276,371-167*u,99,289-41*hit)]
  return [pair(p)]
 prop=items.get(n,(0,0,0))[i]
 if k in ((137,2),(139,2),(145,0),(146,0),(149,0),(144,2),(131,0)):
  return [pose(actors[0],137+139*ease(t),179,336-walk),pose(actors[1],359+121*ease(t),186,336-5*abs(math.sin(t*17+1)))]
 if k==(145,1) and t>.71:return [pose(266,396,209),pose(273,203,65,338)]
 if k==(143,2) and t>.42:return [pose(293,366,215),pose(275,245+72*u,101,292-40*hit)]
 if k==(134,2):return [pose(238,164+76*a,194),pose(291,438-32*a+46*end)]
 if prop==281:return [pose(281,319,140,218-walk),pose(actors[0],141+66*a,161),pose(actors[1],507-66*a,178)]
 if k==(132,0):return [pose(168,222+41*a,191,337-walk),pose(280,403,85)]
 bodies=line(actors,a-.3*end)
 if prop:
  left,right=(394,238) if k in ((147,1),(147,2)) else (240,393)
  bodies.append(pose(prop,left+(right-left)*u,69+18*hit,280-61*hit))
 return bodies
