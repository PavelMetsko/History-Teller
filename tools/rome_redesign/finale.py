"""From Nerva to the end of western imperial rule in Italy."""
from math import sin, pi
names='Нерва Траян Адриан Антонин Марк Луций Коммод Юлиан Север Каракалла Александр Максимин Гордиан Шапур Филипп Деций Валериан Галлиен Постум Оденат Зенобия Аврелиан Тетрик Секретарь Диоклетиан Максимиан Галерий Констанций Константин Максенций Лициний Епископ Констанций_II Юлиан Валент Фритигерн Феодосий Аркадий Гонорий Стилихон Аларих Галла Атаульф Гейзерих Аэций Аттила Теодорих Лев Валентиниан Майориан Василиск Непот Орест Ромул Одоакр Зенон Чиновник Пекарь Покупательница Лучник Беженка Воин Гот Мастер'.split()
names[32]='Констанций II'
english='Nerva Trajan Hadrian Antoninus Marcus Lucius Commodus Julianus Severus Caracalla Alexander Maximinus Gordian Shapur Philip Decius Valerian Gallienus Postumus Odaenathus Zenobia Aurelian Tetricus Secretary Diocletian Maximian Galerius Constantius Constantine Maxentius Licinius Bishop Constantius_II Julian Valens Fritigern Theodosius Arcadius Honorius Stilicho Alaric Galla Ataulf Geiseric Aetius Attila Theodoric Leo Valentinian Majorian Basiliscus Nepos Orestes Romulus Odoacer Zeno Clerk Baker Buyer Archer Refugee Soldier Goth Mason'.split()
english[32]='Constantius II'
labels={(177,311):('Аполлодор','Apollodorus'),(182,327):('Бар-Кохба','Bar Kokhba'),(185,318):('Гален','Galen'),(186,246):('Квад','Quadus'),(188,244):('Сульпициан','Sulpicianus'),(190,230):('Раб','Slave'),(196,398):('Книва','Cniva'),(204,397):('Офицер','Officer'),(205,392):('Апр','Aper'),(214,318):('Арий','Arius'),(214,367):('Александр','Alexander'),(181,238):('Торговец','Trader')}
for n in range(176,241):
 labels.setdefault((n,238),('Житель','Resident'))
for n in (224,229):labels[n,398]=('Вандал','Vandal')
acts=[('От Нервы до Северов','From Nerva to the Severans'),('Кризис III века','The third-century crisis'),('Четыре правителя и две столицы','Four rulers and two capitals'),('Последние десятилетия Западной империи','The last decades of the Western Empire')]
def act(n):return acts[min(3,(n-176)//15)][0]
def source(n,section):
 if n<=187 or n==190:return 'Кассий Дион, «Римская история», '+section,'Cassius Dio, Roman History '+section
 if n<=192:return 'Геродиан, «История», '+section,'Herodian, History '+section
 if n==195:return 'Свидетельство о жертвоприношении, P.Oxy. IV 658','Certificate of sacrifice, P.Oxy. IV 658'
 if n<=206:return 'Евтропий, «Бревиарий», IX','Eutropius, Breviarium IX'
 if n<=212:return 'Лактанций, «О смертях гонителей», '+section,'Lactantius, On the Deaths of the Persecutors '+section
 if n<=216:return 'Сократ Схоластик, «Церковная история», I','Socrates Scholasticus, Church History I'
 if n<=219:return 'Аммиан Марцеллин, «Деяния», '+section,'Ammianus Marcellinus, History '+section
 if n==220:return 'Кодекс Феодосия, XVI.1.2','Theodosian Code XVI.1.2'
 if n<=227:return 'Орозий, «История против язычников», VII','Orosius, History Against the Pagans VII'
 if 231<=n<=233:return 'Иордан, «Гетика», 191–223','Jordanes, Getica 191–223'
 if n in (229,230,235,236,237):return 'Прокопий, «Война с вандалами», I','Procopius, Vandal War I'
 if n>=238:return 'Аноним Валезия, II, 36–38','Anonymus Valesianus II, 36–38'
 return 'Идаций, «Хроника»','Hydatius, Chronicle'

def play(n,i,actors,t,pose,line,ease):
 p=motions[n][i]
 a=ease(t*3)
 u=ease((t-.25)*1.6)
 step=abs(sin(t*pi*5))
 lift=sin(pi*u)
 if p>=380 and t>.31:
  x,h,y=320,203,336
  if p in (396,401,412,417,418,422,424,426):x,y=248+145*u,334-9*step
  elif p in (390,397,402,413,416,419,420,421,427):x,h,y=303+37*lift,213-23*u,336-15*lift
  else:h,y=186+24*u,338-7*lift
  witness={403:167,417:397,430:397,416:395,410:394,402:398,397:244}.get(p)
  if witness:
   return [pose(witness,482-18*u,143,315-step*4),pose('p'+str(p),230+16*u,170,338-7*lift)]
  return [pose('p'+str(p),x,h,y)]
 if (n,i)==(209,2):return [pose(360,168+153*ease(t),204,338-step*8)]
 if p==281:
  return [pose(281,245+149*ease(t),131,204-step*5),pose(actors[0],162+48*a,155),pose(actors[1],476-42*a,157)]
 if p==273 and len(actors)==2:
  return [pose(actors[0],162+74*a-44*u,185,334-step*7),pose(actors[1],485-88*a+48*u,186,336-step*5),pose(273,286+57*u,73,276-33*lift)]
 if p==276 and len(actors)==2:
  return [pose(276,324+52*u,153,269-30*a),pose(actors[1],370+82*ease(t),174,333-step*6),pose(actors[0],150+82*ease(t),194,337-step*8)]
 people=line(actors,a-.23*u)
 if p and p<380:
  start,end=(230,407) if len(actors)==2 else (237,390)
  if (n,i) in ((180,0),(193,2),(204,2),(216,0),(238,2)):start,end=end,start
  people.append(pose(p,start+(end-start)*u,68+18*lift,298-72*lift))
 return people
films={}

motions={
 176:[273, 387, 276],
 177:[281, 283, 388],
 178:[390, 389, 276],
 179:[275, 273, 281],
 180:[275, 275, 276],
 181:[276, 391, 392],
 182:[273, 273, 276],
 183:[275, 274, 275],
 184:[275, 274, 393],
 185:[276, 394, 275],
 186:[276, 396, 395],
 187:[286, 273, 397],
 188:[272, 398, 275],
 189:[276, 273, 276],
 190:[275, 274, 277],
 191:[272, 276, 273],
 192:[273, 275, 286],
 193:[275, 400, 272],
 194:[277, 275, 286],
 195:[275, 274, 277],
 196:[276, 273, 402],
 197:[275, 403, 276],
 198:[276, 274, 273],
 199:[401, 276, 273],
 200:[404, 281, 280],
 201:[275, 405, 406],
 202:[273, 281, 275],
 203:[276, 273, 274],
 204:[277, 275, 273],
 205:[275, 276, 273],
 206:[408, 275, 276],
 207:[272, 274, 410],
 208:[275, 277, 273],
 209:[286, 276, 275],
 210:[276, 286, 275],
 211:[276, 412, 413],
 212:[275, 274, 414],
 213:[286, 281, 273],
 214:[415, 274, 275],
 215:[281, 405, 274],
 216:[275, 274, 276],
 217:[276, 287, 416],
 218:[282, 275, 417],
 219:[276, 418, 419],
 220:[274, 275, 274],
 221:[275, 274, 277],
 222:[275, 276, 420],
 223:[273, 281, 281],
 224:[273, 282, 275],
 225:[275, 277, 273],
 226:[273, 421, 422],
 227:[282, 276, 423],
 228:[275, 274, 279],
 229:[281, 424, 282],
 230:[280, 281, 277],
 231:[287, 275, 425],
 232:[276, 427, 426],
 233:[287, 275, 428],
 234:[276, 277, 273],
 235:[281, 275, 282],
 236:[276, 281, 287],
 237:[281, 275, 287],
 238:[275, 276, 281],
 239:[276, 284, 429],
 240:[276, 430, 431],
}

# Six shots of 120 frames each. Keep each caption readable in 4.8 seconds.
films={
178:[
 ('Царь Децебал укрылся в горах Дакии.','King Decebalus takes shelter in the hills of Dacia.'),
 ('Римляне штурмуют его столицу.','Romans storm his capital.'),
 ('В крепость по трубам идёт вода.','Pipes carry water into the fortress.'),
 ('Легионеры перекрывают воду.','The legionaries cut the supply.'),
 ('Децебал бежит. За ним погоня.','Decebalus flees with Rome in pursuit.'),
 ('Траян присоединяет часть Дакии к Риму.','Trajan adds part of Dacia to Rome.')],
186:[
 ('Марк Аврелий воюет за Дунаем.','Marcus Aurelius fights beyond the Danube.'),
 ('Квады берут римлян в кольцо.','The Quadi surround the Romans.'),
 ('Жара. У солдат кончилась вода.','In the heat the soldiers run out of water.'),
 ('Вдруг начинается ливень.','Suddenly rain pours down.'),
 ('Воду ловят даже в шлемы.','Men catch water in their helmets.'),
 ('К солдатам вернулись силы для боя.','The men regain strength to fight.')],
193:[
 ('Юный Гордиан берёт в поход Филиппа.','Young Gordian takes Philip on campaign.'),
 ('На римлян налетают персидские всадники.','Persian riders charge the Romans.'),
 ('Шапур заявит, что победил Гордиана.','Shapur will claim victory over Gordian.'),
 ('Гордиан погиб. Как именно, мы не знаем.','Gordian dies. How is still uncertain.'),
 ('Филипп платит Шапуру за мир.','Philip pays Shapur for peace.'),
 ('В Рим вернётся уже другой император.','A different emperor will return to Rome.')],
201:[
 ('Враги уже доходят до Италии. Рим уязвим.','Invaders reach Italy. Rome is exposed.'),
 ('Аврелиан намечает новую стену.','Aurelian plans a new wall.'),
 ('Строить придётся вокруг целых кварталов.','Whole districts need enclosing.'),
 ('Мастера поднимают тяжёлые блоки.','Builders hoist heavy blocks.'),
 ('У ворот встаёт стража.','Guards take up their posts.'),
 ('Часть этих стен до сих пор стоит в Риме.','Parts of these walls still stand in Rome.')],
207:[
 ('Покупательнице нужен хлеб.','A customer needs bread.'),
 ('Она считает монеты. Не хватает.','She counts her coins. Not enough.'),
 ('Диоклетиан велит ограничить цены.','Diocletian orders price limits.'),
 ('За превышение цены грозит наказание.','Charging more means punishment.'),
 ('Сегодня пекарь продаст хлеб по указу.','Today the baker sells at the legal price.'),
 ('А завтра он может не выйти на рынок.','Tomorrow he may stay home.')],
211:[
 ('Максенций выводит войска из Рима.','Maxentius leads his troops out of Rome.'),
 ('У моста через Тибр его ждёт Константин.','Constantine awaits him at the Tiber.'),
 ('Войско Константина теснит противника.','Constantine’s men drive the enemy back.'),
 ('Максенций отступает к реке.','Maxentius retreats to the river.'),
 ('Переправа рушится. Максенций тонет.','The crossing gives way. Maxentius drowns.'),
 ('Константину открыт путь в Рим.','The road to Rome is open to Constantine.')],
219:[
 ('Валент идёт в бой, не дождавшись помощи.','Valens attacks without waiting for help.'),
 ('Готы укрылись за кольцом повозок.','The Goths shelter behind a ring of wagons.'),
 ('Римляне подходят всё ближе.','The Romans draw near.'),
 ('Всадники готов бьют сбоку.','Gothic riders strike the flank.'),
 ('Валент в окружении. Он погибнет в бою.','Valens is surrounded and dies in battle.'),
 ('Остатки армии уходят без императора.','The survivors leave without their emperor.')],
226:[
 ('Аларих под Римом. Переговоры сорвались.','Alaric is outside Rome. Talks have failed.'),
 ('Ночью готы идут к Соляным воротам.','At night Goths approach the Salarian Gate.'),
 ('Путь открыт. Кто открыл ворота, неизвестно.','The gate opens. Who opened it is unknown.'),
 ('Римляне бегут из домов.','Romans flee their homes.'),
 ('Три дня готы грабят город.','The Goths loot Rome for three days.'),
 ('Гонорий остаётся в Равенне. Запад ещё жив.','Honorius stays in Ravenna. The West endures.')],
232:[
 ('Аэцию нужны люди против Аттилы.','Aetius needs men to face Attila.'),
 ('На помощь идёт король вестготов Теодорих.','Visigoth king Theodoric comes to his aid.'),
 ('Гунны атакуют на Каталаунских полях.','Huns attack on the Catalaunian Plains.'),
 ('Теодорих погибает в бою.','Theodoric dies in battle.'),
 ('Но союзники продолжают сражаться.','The allies keep fighting.'),
 ('Аттила уходит из Галлии. Через год он в Италии.','Attila leaves Gaul. Next year he invades Italy.')],
240:[
 ('Орест посадил на трон своего сына Ромула.','Orestes put his son Romulus on the throne.'),
 ('Солдаты выбирают вождём Одоакра.','Soldiers choose Odoacer as their leader.'),
 ('Одоакр побеждает Ореста.','Odoacer defeats Orestes.'),
 ('В 476 году Ромул лишается трона.','In 476 Romulus loses his throne.'),
 ('Знаки власти отправляют на Восток, к Зенону.','The imperial insignia go east to Zeno.'),
 ('Мальчику оставляют жизнь и дом у моря.','The boy is spared and given a seaside home.')]
}
