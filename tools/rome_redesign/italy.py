"""Rome and Italy, episodes 46–60."""
import math

names='Лициний Секстий Капуанец Самнит Латин Манлий Сын Землемер Понтий Геренний Солдаты Консул Аппий Мастер Инженер Горожанка Фабий Деций Галл Гортензий Тарентинец Пирр Копейщик Всадник Слон Фабриций Врач Воин Консул Милон Моряк Римлянин'.split()
english='Licinius Sextius Capuan Samnite Latin Manlius Son Surveyor Pontius Herennius Soldiers Consul Appius Builder Engineer Resident Fabius Decius Gaul Hortensius Tarentine Pyrrhus Spearman Rider Elephant Fabricius Doctor Soldier Consul Milo Sailor Roman'.split()

def source(section):
 author,ref=section.split('.',1)
 ru,en={'Frontinus':('Фронтин, «Об акведуках»','Frontinus, On Aqueducts'),'Pyrrhus':('Плутарх, «Пирр»','Plutarch, Pyrrhus'),'Zonaras':('Зонара, «Хроника»','Zonaras, Epitome'),'Gaius':('Гай, «Институции»','Gaius, Institutes')}.get(author,('Тит Ливий, '+author,'Livy '+author))
 return ru+', '+ref,en+' '+ref

branches={
 (46,2,'97,129'):('Сенатор спорит с кандидатом. А кто за него проголосует?','The senator objects. Who votes for Sextius?',[(97,129)]),
 (47,1,'97,139'):('Сенат помнит о договоре. Кто предложит ему ключи?','The treaty still stands. Who offers the keys?',[(97,139)]),
 (48,2,'133,132'):('Отец не станет нарушать собственный приказ.','The father will not break his own order.', ['p141']),
 (49,2,'135,132'):('Ланувий уже получил голос. А как же Капуя?','Lanuvium can vote. What about Capua?', ['p145']),
 (50,3,'138,136'):('На открытом месте у римлян есть шанс отбиться.','On open ground the Romans can fight back.',[(138,136)]),
 (50,1,'136'):('Понтий знает, где засада. Кто попал в ловушку?','Pontius knows the trap. Who fell for it?',[136]),
 (51,3,'141,138'):('По тропе солдаты пройдут только по одному.','The trail only allows single file.',[(141,138)]),
 (52,3,'143,141'):('Каждый кувшин придётся нести издалека.','Every jug still has to be carried.',[(143,141)]),
 (53,1,'131,144'):('Эта пара сражается справа. А слева наступают галлы.','These two fight on the right. Gauls attack the left.', ['p158']),
 (54,1,'97,66'):('Они уже поспорили. Кто готов их выслушать?','They already argued. Who will hear them out?', ['p159']),
 (55,1,'159,148'):('Римлянин требует возмещения за корабли. Нужен союзник.','Rome wants compensation for its ships. Find an ally.', ['p162']),
 (56,2,'151,150'):('Копья всадник уже видел. Что напугает коня?','Spears are familiar. What scares the horse?', ['p165']),
 (57,2,'150'):('Копейщик остался на поле. Кто считает потери?','The spearman is still on the field. Who counts the losses?',[150]),
 (58,0,'149,154'):('При царе врач о своём предложении молчит.','The doctor keeps quiet in front of the king.',[(149,154)]),
 (59,2,'152,159'):('Римлянин уже в укрытии. Кто остался за слоном?','The Roman is safe. Who was behind the elephant?',[(152,159)]),
 (60,1,'157,149'):('Пирр уже не вернётся. Кто осаждает город?','Pyrrhus cannot return. Who is besieging the city?', ['p177'])}

def play(n,i,actors,t,pose,line,ease):
 j=135+(n-46)*3+i
 def u(a,b):return ease((t-a)/(b-a))
 v=u(.05,.87)
 step=6*abs(math.sin(18*t))*(1-u(.78,1))
 def group(x=320,h=195,y=338):return pose('p'+str(j),x,h,y)
 # Keep the same costumes throughout each contact, including the arrival.
 if n==46:
  x=[128,97,66][i]
  return [pose(x,137+71*v,186,338-step),pose(129,456-49*v,195+12*v),pose([76,76,95][i],163+231*u(.28,.8),[42,42,71][i],273-36*math.sin(math.pi*u(.28,.8)))]
 if j in (138,164,176):
  d=-1 if j in (138,176) else 1
  return [group(320+d*(v-.5)*161,179+10*v,338-step)]
 if j in (140,143,165,168):
  a=u(.07,.53);hit=math.sin(math.pi*u(.53,.71))
  return [group(278+48*a-12*hit,179+18*a,338-step*(1-a)-7*hit)]
 if j==148:return [group(320,173+34*u(.1,.62),338-8*math.sin(math.pi*u(.42,.65)))]
 if j==152:return [pose(141,150,151),group(307+112*v,159,338-step)]
 if j==151:return [group(320,194+10*v,339-6*math.sin(3*math.pi*v)**2)]
 if j==154:return [group(320,183+18*v,337-3*math.sin(4*math.pi*v)**2)]
 if j==157:return [group(294+47*v,199,338-step)]
 if j==158:
  # Fabius turns from the Samnites and strikes the Gauls from the side.
  charge=u(.1,.62); recoil=u(.62,.95)
  return [pose(144,151+113*charge,197,338-step*(1-recoil)),pose(146,403+76*recoil,192,338-14*math.sin(math.pi*recoil))]
 if j==155:return [group(347-27*v,204+10*v)]
 if j==156:return [pose(145,162,165),pose(144,485-49*v,183,336-step)]
 if j==166:return [pose(150,443+59*v,147,332-step),group(202+40*v,164+18*v,338-step*.6)]
 if j==167:return [group(367-72*u(.27,.75),183+18*v,338-13*math.sin(math.pi*u(.26,.65)))]
 if j==170:return [group(320,190+23*v,338)]
 if j==172:return [group(320,195+10*v)]
 if j==175:
  return [pose(150,480+58*u(.48,.97),147,338-step),pose(152,313+67*u(.45,.95),143,338-step),pose(159,151+33*u(0,.35),155)]
 if j in (139,144,147,150,161,163,169,173,177,178,179):
  return [group(304+16*v,187+20*v)]
 return [group(357-37*v,196+9*v)]

films={
50:[
 ('Римляне спешат к союзникам. Дорога через горы короче.','The Romans hurry to help their allies. The mountain road is shorter.'),
 ('Самниты обманом заманивают римлян на короткую дорогу.','The Samnites trick the Romans into taking the shortcut.'),
 ('В конце ущелья дорогу преграждают срубленные деревья.','Felled trees block the far end of the pass.'),
 ('Римляне поворачивают назад. Вход уже завален.','The Romans turn back. The entrance is blocked too.'),
 ('За право уйти придётся отдать оружие и пройти под перекладиной из копья.','To leave, the Romans must surrender their weapons and pass under a spear.'),
 ('Каждый солдат склоняет голову. Самниты победили без боя.','Each soldier bows his head. The Samnites have won without a battle.')],
56:[
 ('У Гераклеи римская конница переправилась через реку.','At Heraclea the Roman cavalry crosses the river.'),
 ('Копейщики Пирра встречают всадников на берегу. Бой затягивается.','The spearmen of Pyrrhus meet the riders on the bank. The fight drags on.'),
 ('Пирр видит, где собрались всадники. Он приказывает вывести слонов.','Pyrrhus spots the massed cavalry. He orders his elephants forward.'),
 ('Римские кони ещё никогда не встречали таких животных.','The Roman horses have never seen animals like these.'),
 ('Коней пугает даже запах слонов. Всадники теряют управление.','Even the smell terrifies the horses. Their riders lose control.'),
 ('Конница бежит. Пирр выиграл свой первый бой в Италии.','The cavalry flees. Pyrrhus wins his first battle in Italy.')],
60:[
 ('Пирр уезжает из Италии. В Таренте остаётся его командир Милон.','Pyrrhus leaves Italy. His commander Milo stays in Tarentum.'),
 ('Через три года Милон узнаёт, что Пирр погиб. Подмоги не будет.','Three years later news arrives that Pyrrhus is dead. No help is coming.'),
 ('С моря к Таренту подошёл флот Карфагена. На суше стоят римляне.','A Carthaginian fleet arrives offshore. Romans surround the city on land.'),
 ('Милон предлагает Риму крепость в обмен на свободу для своих солдат.','Milo offers Rome the citadel in exchange for safe passage for his men.'),
 ('Римляне согласились. Милон и его люди покинули город.','The Romans agree. Milo and his troops leave town.'),
 ('Тарент в руках Рима. За морем за римлянами уже следит Карфаген.','Rome holds Tarentum. Across the sea, Carthage is watching.')]}
