"""The first Punic war, its causes and immediate aftermath."""
import math

names='Горожанин Мамертинец Ганнон Гиерон Консул Моряк Пуниец Легионер Земледелец Гискон Мастер Гребец Дуилий Регул Ксантипп Слон Кормчий Пульхр Служитель Куры Адгербал Богач Лутаций Капитан Квестор Земледелец Казначей Наёмник Гамилькар Сард Римлянин Карфагенянин'.split()+['Рим','Карфаген','Транспорт','Грузовое судно','Ворон']
english='Citizen Mamertine Hanno Hiero Consul Sailor Punic Legionary Farmer Gisco Builder Rower Duilius Regulus Xanthippus Elephant Pilot Pulcher Keeper Chickens Adherbal Patron Lutatius Captain Quaestor Farmer Paymaster Mercenary Hamilcar Sardinian Roman Carthaginian'.split()+['Rome','Carthage','Transport','Cargo ship','Raven']

def source(n,section):
 if n==73:return ('Полибий, I, 62–63. Цицерон, «Против Верреса», II, 3, 12–15','Polybius I.62–63. Cicero, Against Verres II.3.12–15')
 extra={71:('. Цицерон, «О природе богов», II, 7','. Cicero, On the Nature of the Gods II.7'),75:('. Полибий, III, 10','. Polybius III.10')}.get(n,('',''))
 return ('Полибий, «Всеобщая история», I, '+section+extra[0],'Polybius, Histories I.'+section+extra[1])

branches={
 (61,0,'163,160'):('Гиерон пришёл с войском. Кто просился на ночлег?','Hiero has an army. Who asked for lodging?',[(163,160)]),
 (62,0,'164,161'):('Римляне ещё за проливом. Чей гарнизон пришёл раньше?','The Romans are still across the strait. Who arrived first?',['p184']),
 (63,2,'165,191'):('Старый союз распался. У кого на острове полные амбары?','The old alliance is over. Whose stores are full?',[(165,191)]),
 (64,1,'168,167'):('Римляне снаружи. Кто проверит запасы внутри?','Rome is outside. Who checks the stores inside?',[(168,167)]),
 (65,3,'171,165'):('Грести умеют. Только под ногами ещё нет палубы.','Ready to row, but they still need a deck.',[(171,165)]),
 (66,1,'193,167'):('Между легионером и врагом вода. Где мостик?','Water separates the soldier from his target. Where is the bridge?',[(193,167)]),
 (66,2,'196,167'):('Легионер остался на своём корабле. На какой ему перейти?','The soldier is still aboard his own ship. Which one should he board?',[(196,167)]),
 (67,0,'194,173'):('На транспорте лошади. Регулу нужен боевой корабль.','The transport carries horses. Regulus needs a warship.',[(194,173)]),
 (68,2,'191,173'):('Регул повторил условия. Послу нужен новый советник.','Regulus repeats his terms. The envoy needs another adviser.',['p202']),
 (69,3,'175,174'):('Слону тесно. Выведи его на открытое место.','No room for an elephant. Move to open ground.',[(175,174)]),
 (70,2,'164'):('Консул отдал приказ. Кто держался за мачту?','The consul gave the order. Who clung to the mast?',[164]),
 (71,3,'179,178'):('Даже в полном амбаре куры не клюют. Кому доложат?','The birds refuse even here. Who hears the news?',['p210']),
 (72,2,'182,195'):('Лутаций видит груз. Какой корабль его догонит?','Lutatius sees the cargo. Which ship can catch it?',[(182,195)]),
 (73,2,'185,191'):('Карфаген уже покинул остров. Кому теперь платить?','Carthage has left. Who collects the grain now?',[(185,191)]),
 (74,0,'188,187'):('Гамилькар командует в бою. У кого кошель?','Hamilcar commands troops. Who holds the purse?',[(188,187)]),
 (75,1,'191,187'):('Наёмник уже восстал против Карфагена. Кого он зовёт вместо него?','He rebelled against Carthage. Whose aid does he seek?',[(191,187)])}

def play(n,i,actors,t,pose,line,ease):
 j=180+(n-61)*3+i
 def u(a,b):return ease((t-a)/(b-a))
 v=u(.06,.9)
 step=6*abs(math.sin(16*t))*(1-u(.75,.99))
 def pair(x=320,h=195,y=338):return pose('p'+str(j),x,h,y)
 def ship(a,x,h,y=295,phase=0):return pose(a,x,h,y+5*math.sin(11*t+phase))
 if j==181:return [pair(279+61*v,192+15*v,339-8*math.sin(math.pi*v))]
 if j==186:return [pose(163,154+72*v,194),pose(191,478-72*v,189,339-step)]
 if j==185:return [pair(314+29*v,211)]
 if j in (187,202,216,224):
  return [pair(320,194+12*v),pose(203,251+124*u(.2,.8),37,280-27*math.sin(math.pi*u(.2,.8)))]
 if j in (188,218):return [pair(292+34*v,202,337-4*math.sin(math.pi*v))]
 if j==191:return [pair(410-186*v,179,339-step*.6)]
 if j==193:return [pair(320,196,337-5*math.sin(4*math.pi*v)**2)]
 if j==194:return [pose(165,153,161),pair(382,164+8*math.sin(math.pi*3*v)**2,328)]
 if j==195:return [pair(320,191+18*v)]
 if j==196:
  if t<.57:return [ship(196,156+65*u(0,.57),159),ship(193,492-72*u(0,.57),142,295,2)]
  return [ship(197,258,142),ship(193,403,142,295,2)]
 if j==197:return [pair(223+189*v,187,337-step)]
 if j==198:return [pose(173,184,184),ship(192,368+38*v,107,239)]
 if j==199:return [ship(194,173+12*v,123,296),ship(192,337+132*v,136,283,1)]
 if j==200:return [ship(194,315,107,240),ship(193,499-79*v,119,304,1),ship(192,133+82*v,127,309,2)]
 if j==201:return [pair(264+105*v,191,339-step)]
 if j==204:return [pair(268+85*v,202,336-step*.35)]
 if j==206:return [pose(167,152,145),pair(366+33*v,180)]
 if j==208:return [pair(320+8*math.sin(12*t),203,328+7*math.sin(15*t))]
 if j==209:return [pair(388-111*v,169,322+10*math.sin(12*t))]
 if j==211:return [pair(320,200)] if t<.59 else [pose('p212',320,192+12*u(.59,1))]
 if j==212:return [ship(193,448-43*v,108,224),ship(192,243-44*v,116,239,2)]
 if j==213:return [pair(313,194),pose(199,463,69,223)]
 if j==214:return [pose(182,185,196),ship(192,362+52*v,112,239)]
 if j==215:return [ship(195,483-72*v,148,290),ship(192,159+60*v,158,285,1)]
 if j==217:return [pose(190,148,151),pair(387,174)]
 if j==219:return [pair(320,198+11*v)]
 if j==222:return [pair(416-184*v,193,338-step)]
 if j in (182,189,205,220,221):
  hit=math.sin(math.pi*u(.48,.72))
  return [pair(265+67*u(.05,.52)-13*hit,179+19*v,337-7*hit)]
 return [pair(298+33*v,190+17*v)]

films={
66:[
 ('У города Милы римляне встретили опытный флот Карфагена.','Off Mylae, Rome faced the experienced fleet of Carthage.'),
 ('На римских кораблях приготовили мостики с железным шипом.','Roman crews had fitted their ships with bridges tipped with iron spikes.'),
 ('Карфагеняне подошли вплотную. Римляне отпустили канат.','The Carthaginians closed in. The Romans let go of the rope.'),
 ('Мостик упал. Шип пробил палубу и сцепил корабли.','The bridge fell. Its spike pierced the deck and locked the ships together.'),
 ('Легионеры по двое перешли на вражеский корабль.','The legionaries crossed onto the enemy ship two abreast.'),
 ('Так в 260 году до н. э. Дуилий выиграл для Рима первую большую битву на море.','In 260 BC Duilius won Rome’s first major victory at sea.')],
72:[
 ('У Рима кончились деньги на корабли. Богатые граждане дали их в долг.','Rome had no money left for ships. Wealthy citizens lent the funds.'),
 ('Пока враг собирал флот, римские гребцы тренировались каждый день.','While the enemy assembled a fleet, Roman rowers practised daily.'),
 ('Наконец у островов показались корабли Карфагена. Они везли припасы.','At last Carthaginian ships appeared off the islands, laden with supplies.'),
 ('Ветер был встречный. Лутаций всё равно приказал выйти в море.','Despite a headwind, Lutatius ordered his fleet to sea.'),
 ('Тяжёлым кораблям негде было разгрузиться. Римляне перехватили их у берега.','Rome intercepted the heavy ships before they could unload.'),
 ('Карфаген запросил мира. После 23 лет войны он уступил Риму свои владения на Сицилии.','Carthage sued for peace. After 23 years of war it ceded its holdings in Sicily.')]}
