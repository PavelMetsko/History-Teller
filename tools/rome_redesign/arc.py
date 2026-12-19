"""From Jugurtha to the throne of Egypt."""
import math

names='Югурта Бокх Марий Сулла Сенатор Доброволец Тевтон Кимвр Друз Италик Трибун Спартак Глабр Гладиатор Красс Помпей Цезарь Пират Цицерон Катилина Юлия Гельвет Мастер Знаменосец Лучник Верцингеториг Клеопатра Аполлодор Ахилла'.split()+['Птолемей XIII','Птолемей XIV','Гонец']+['']*10+['Повозка']
english='Jugurtha Bocchus Marius Sulla Senator Volunteer Teuton Cimbrian Drusus Italian Tribune Spartacus Glaber Gladiator Crassus Pompey Caesar Pirate Cicero Catiline Julia Helvetian Builder Standard-bearer Archer Vercingetorix Cleopatra Apollodorus Achillas'.split()+['Ptolemy XIII','Ptolemy XIV','Courier']+['']*10+['Wagon']
labels={(106,250):('Советник','Councillor'),(107,250):('Чиновник','Clerk'),(108,250):('Сульпиций','Sulpicius'),(111,252):('Стражник','Guard'),(115,259):('Заговорщик','Plotter'),(115,167):('Стражник','Guard'),(122,261):('Галл','Gaul'),(123,261):('Галл','Gaul'),(126,212):('Всадник','Rider'),(128,268):('Стражник','Guard')}
def source(n,section):
 if n<=103:book=('Саллюстий, «Югуртинская война»','Sallust, Jugurthine War')
 elif n==104:book=('Плутарх, «Марий»','Plutarch, Marius')
 elif n<=110:book=('Аппиан, «Гражданские войны»','Appian, Civil Wars')
 elif n<=113 or n==121:book=('Плутарх, «Красс»','Plutarch, Crassus')
 elif n in (114,117,127):book=('Плутарх, «Помпей»','Plutarch, Pompey')
 elif n==115:book=('Саллюстий, «Заговор Катилины»','Sallust, Catiline')
 elif n in (116,125,128):book=('Плутарх, «Цезарь»','Plutarch, Caesar')
 elif n<=123:book=('Цезарь, «Галльская война»','Caesar, Gallic War')
 elif n<=129:book=('Цезарь, «Гражданская война»','Caesar, Civil War')
 else:book=('«Александрийская война»','Alexandrian War')
 return book[0]+', '+section,book[1]+' '+section

branches={}
films={
103:[('Югурта ищет защиты у царя Бокха.','Jugurtha seeks shelter with King Bocchus.'),
 ('Бокх принимает гостя. Но ему нужен и мир с Римом.','Bocchus takes him in but wants peace with Rome.'),
 ('К Бокху приезжает римлянин Сулла.','Sulla arrives from Rome.'),
 ('Сулла называет цену мира. Бокх должен выдать гостя.','Sulla demands Jugurtha in exchange for peace.'),
 ('Бокх зовёт Югурту на переговоры.','Bocchus invites Jugurtha to talks.'),
 ('Вместо переговоров Югурту ждёт плен.','Jugurtha walks into a trap.')],
109:[('Сулла узнал, что поход поручили Марию.','Marius has been given Sulla’s command.'),
 ('Солдаты боятся, что Марий наберёт других.','The soldiers fear Marius will replace them.'),
 ('Сулла ведёт их к Риму.','Sulla leads them towards Rome.'),
 ('Легионы проходят через городские ворота.','Legions enter the city gates.'),
 ('Марий не может их остановить. Ему приходится бежать.','Marius cannot stop them. He flees.'),
 ('Сулла силой вернул себе командование.','Sulla has reclaimed his command by force.')],
112:[('Глабр перекрыл тропу и ждёт, когда кончится еда.','Glaber blocks the path and waits for hunger.'),
 ('На вершине Спартак замечает дикий виноград.','Spartacus finds wild vines on the summit.'),
 ('Гладиаторы плетут из лозы лестницы.','The gladiators weave ladders from vines.'),
 ('Один за другим они спускаются по обрыву.','One by one they descend the cliff.'),
 ('Глабр всё ещё смотрит на тропу.','Glaber is still watching the path.'),
 ('Спартак нападает с тыла и берёт лагерь.','Spartacus attacks from behind and takes the camp.')],
118:[('Гельветы грузят пожитки и покидают свои дома.','The Helvetii load up and leave home.'),
 ('Удобная дорога идёт через римские земли.','The easy road leads through Roman territory.'),
 ('Цезарь отказывает им в проходе.','Caesar refuses to let them pass.'),
 ('Приходится идти через горы по одной повозке.','They take the pass one wagon at a time.'),
 ('Союзники Рима просят защиты. Цезарь идёт следом.','Rome’s allies ask for help. Caesar pursues.'),
 ('После поражения многие семьи возвращаются домой.','After defeat many families return home.')],
123:[('Цезарь запер Верцингеторига в Алезии.','Caesar traps Vercingetorix in Alesia.'),
 ('Римляне перекрыли все выходы из крепости.','The Romans block every way out.'),
 ('На выручку спешит ещё одна армия галлов.','Another Gallic army races to the rescue.'),
 ('Цезарь строит вторую стену. Она смотрит наружу.','Caesar builds a second wall facing out.'),
 ('Помощь не может пробиться в крепость.','The rescuers cannot break through.'),
 ('Верцингеториг сдаётся Цезарю.','Vercingetorix surrenders to Caesar.')],
128:[('Люди брата не пустят Клеопатру к Цезарю.','Her brother’s men would stop Cleopatra.'),
 ('Царица прячется в мешке для постели.','She hides inside a bedding sack.'),
 ('Аполлодор несёт свёрток во дворец.','Apollodorus carries it to the palace.'),
 ('Стража пропускает его.','The guards let him through.'),
 ('В покоях Цезаря свёрток зашевелился.','In Caesar’s chamber the bundle stirs.'),
 ('Теперь Клеопатра сама расскажет о споре за трон.','Cleopatra can finally plead her own case.')]
}

# These responses supplement frame-level feedback on incomplete boards.
def wrong(n,i,team,ru,en):
 branches[n,i,team]=(ru,en,[tuple(map(int,team.split(',')))])
wrong(101,2,'250,271','Гонец уже передал золото. Кого вызвали на допрос?','The courier has left. Who faces questions?')
wrong(102,0,'242','Марий уже командует армией. Найди бедняка.','Marius commands the army. Find the poor man.')
wrong(103,1,'240,241','При госте Бокх не выдаст свой план.','Bocchus will not speak in front of his guest.')
wrong(104,1,'167,247,242','Кимвры ещё за Альпами. Кто прошёл мимо лагеря?','The Cimbri are still across the Alps.')
wrong(105,1,'249,248','Италик не заседает в сенате. Кто против закона?','The ally cannot sit in the Senate. Who objects?')
wrong(106,2,'167,249','Римлянин не войдёт в совет восставших.','The Roman cannot join the rebels’ council.')
wrong(107,1,'238,250','У этого человека уже есть гражданство.','This man is already a citizen.')
wrong(108,2,'250,242','Марий получил армию. Кто её лишился?','Marius won command. Who lost it?')
wrong(109,0,'242,167','Мария выбрали в Риме. Кто сейчас в лагере?','Marius is in Rome. Who is at camp?')
wrong(110,2,'238,244','Сенатор вывесил список. У кого деньги на покупку?','Who can afford to buy the house?')
wrong(111,0,'253,252','Стражник охраняет выход. С кем бежит гладиатор?','The guard is at the exit. Who is escaping?')
wrong(112,1,'252,251','Глабр ждёт внизу. Кто полезет за Спартаком?','Glaber waits below. Who follows Spartacus?')
wrong(113,2,'254,251','Красс остался у рва. Кто бежит со Спартаком?','Crassus stays behind. Who escapes?')
wrong(114,1,'257,255','Пирату выгодны набеги. Кто просит защиты?','Pirates profit from raids. Who needs protection?')
wrong(115,2,'258,271','Гонца задержали. У кого теперь письма?','The courier was stopped. Who has the letters?')
wrong(116,2,'255,244,256','Сенатор против сделки. Кто оплатит выборы?','The senator opposes the deal. Who can pay?')
wrong(117,1,'260,256','Цезарь отец невесты. Кто жених?','Caesar is her father. Who is the groom?')
wrong(118,2,'282,256','Цезарь остался у реки. Чья это повозка?','Caesar stayed at the river. Whose wagon is it?')
wrong(119,1,'167,256','Легионеру нужен тот, кто умеет ставить сваи.','Who can drive the piles?')
wrong(120,1,'165,167','Моряк держит корабль. У кого орёл?','The sailor stays aboard. Who has the eagle?')
wrong(121,1,'254,167','Оба римляне. Кто стреляет с коня?','Both are Romans. Who shoots from horseback?')
wrong(122,1,'265,261','Кто придёт за зерном, когда оно сгорит?','Who comes looking for grain after the fire?')
wrong(123,1,'256,265','Вождь заперт в городе. Кто умеет строить?','The chief is trapped. Who can build?')
wrong(124,1,'244,255','Помпей остаётся в Риме. Кто доставит письмо?','Pompey stays in Rome. Who delivers the letter?')
wrong(125,1,'271,256','С гонцом идти можно. С кем переход запрещён?','A courier may cross. Who cannot?')
wrong(126,2,'212,256','Цезарь придумал засаду. Кто держит копьё?','Caesar planned the trap. Who holds the spear?')
wrong(127,1,'255,165','Моряк привёз Помпея. Кто встретил его из дворца?','The sailor brought Pompey. Who met him?')
wrong(128,1,'266','Стража узнает царицу! Кто несёт мешок?','They will recognise her! Who carries the sack?')
wrong(128,1,'268','Стражник уже на посту. Кто идёт мимо него?','The guard is on duty. Who walks past?')
wrong(130,2,'269,266','Птолемей XIII погиб у Нила. Кто младший брат?','Ptolemy XIII died at the Nile. Who is younger?')
wrong(129,2,'256,165','Цезарь уже во дворце. Кого привезли на помощь?','Caesar is inside. Who came to help?')

# Three beats per story. Contact drawings replace individual actors on impact.
contacts={
 102:(0,307,0),103:(0,308,309),104:(0,310,310),105:(311,0,0),
 106:(0,312,0),109:(314,315,0),110:(0,316,0),111:(0,317,0),
 112:(318,319,320),113:(0,321,0),114:(0,0,322),115:(0,0,323),
 116:(0,324,324),117:(0,325,324),118:(326,327,326),119:(0,328,0),
 120:(0,329,0),121:(0,330,0),122:(331,0,0),123:(0,332,0),
 124:(0,0,334),125:(334,335,0),126:(0,0,336),127:(0,337,0),
 128:(338,338,340),130:(0,340,341)
}
props={
 101:(272,272,274),102:(274,0,273),103:(275,0,0),104:(0,0,0),105:(275,274,0),
 106:(273,0,274),107:(274,277,274),108:(275,274,275),109:(0,0,0),110:(277,0,272),
 111:(278,0,273),112:(0,0,0),113:(275,0,0),114:(281,275,0),115:(275,275,0),
 116:(275,0,0),117:(275,0,0),118:(0,0,0),119:(283,0,276),120:(281,0,0),
 121:(276,0,275),122:(0,287,280),123:(0,0,0),124:(274,275,0),125:(0,0,0),
 126:(275,0,0),127:(281,0,275),128:(0,0,0),129:(287,281,281),130:(0,0,0)
}
def play(n,i,actors,t,pose,line,ease):
 p=contacts.get(n,(0,0,0))[i]
 prop=props[n][i]
 a=ease(t/.34)
 u=ease((t-.32)/.53)
 kick=math.sin(math.pi*u)
 run=abs(math.sin(t*math.pi*6))
 end=ease((t-.69)/.28)
 def group(k,x=320,h=209,y=338):
  return pose('p'+str(k),x,h+7*kick,y-3*run)
 if (n,i)==(128,1):return [group(338,217+202*ease(t),159,335-6*run)]
 if (n,i)==(128,2):
  if t<.51:return [pose(256,458,210),pose(284,220,133,335-9*run)]
  return [pose(267,146,139),group(340,373,209,337-16*kick)]
 if (n,i)==(112,1):
  return [pose(279,280,300,318),group(319,314+8*run,177,192+158*ease(t))]
 if (n,i)==(105,2):
  return [pose(249,183+103*a),pose(248,426)] if t<.5 else [pose(249,286),pose(275,404,58,224+113*ease((t-.5)*4))]
 if (n,i)==(123,2):
  return [pose(265,490,123,246),pose(261,130+83*a-74*u,155),group(332,334,155)]
 if (n,i)==(130,0):return [pose(256,207+72*a)]+([pose(269,407+92*u,189,340)] if t<.7 else [pose(286,464,67,227+104*end)])
 if (n,i)==(122,1):
  return [pose(261,231-92*u,175),pose(167,518-126*u,185)]+([pose(280,315,97,343)] if t<.6 else [])+[pose(287,302,40+118*kick,342)]
 if (n,i)==(128,0):
  return [pose(267,446-67*u,177)]+([pose(266,234,189,309+38*a)] if t<.42 else [])+[pose(284,229,67+65*a,342-12*kick)]
 if p and t>=.32:
  if p==310:return [group(p,234+42*u,157),pose(246 if i==1 else 247,441+66*end,160,336-8*run)]
  if p==322:return [pose(165,146,158),group(p,373)]
  if p==324 and n==116 and i==2:return [group(p,242,178),pose(254,518-66*u,176)]
  if p==332:return [pose(256,153,158),group(p,382,190)]
  if p==321:return [pose(167,477,135,265),group(p,278,181)]
  if p==329:return [pose(167,174+51*u,159,309-12*kick),group(p,328+74*u,176,333-54*kick)]
  if p==334:return [pose(271,145,141),group(p,362)]
  if p in (315,320,326,335,338):return [group(p,254+134*u,177,336-6*run)]
  if p in (312,317,330,336):return [group(p,310+32*kick-12*end,206,337-14*kick)]
  if p==318 and t>.78:return [pose(251,187,172),pose(253,452,172),pose(279,320,95+94*end)]
  return [group(p,320,215)]
 if not prop and (n,i) in ((104,0),(109,2),(113,2),(125,2),(126,1)):
  return [pose(actors[0],153+130*ease(t),181,338-4*run),pose(actors[1],356+143*ease(t),179,336-9*run)]
 people=line(actors,a-.29*end)
 if prop:
  if prop==281:return [pose(281,322,135,266-6*run),pose(actors[0],142+57*a,162),pose(actors[1],479-65*a,169)]
  if prop==283:return [pose(256,161,171),pose(262,475,171),pose(283,320,51+62*u)]
  if len(actors)==1:return [pose(actors[0],226+34*a),pose(prop,394,80,330-63*kick)]
  if len(actors)==3:return people+[pose(prop,233+154*u,62,282-36*kick)]
  people.append(pose(prop,254+135*u,72+15*kick,285-62*kick))
 return people
