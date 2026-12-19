"""Early Republic. Pose sequences, alternate encounters and film captions."""
import math

names='Посол Сыновья Виндиций Порсенна Этруск Гораций Плотник Муций Писец Клелия Подруги Латин Постумий Всадник Конь Дозорный Ветеран Кредитор Земледелец Консул Менений Трибун'.split()
english='Envoy Sons Vindicius Porsenna Etruscan Horatius Carpenter Mucius Clerk Cloelia Friends Latin Postumius Rider Horse Lookout Veteran Creditor Farmer Consul Menenius Tribune'.split()
branches={
 (21,1,'49,50'):('Виндиций всё слышал. Кому юноши отдадут письмо?','Vindicius heard it all. Who will carry the letter?',[(49,50)]),
 (21,3,'49,50'):('Сыновья всё отрицают. Найди письмо.','The sons deny it. Find the letter.',[(49,50)]),
 (22,3,'37,49'):('Дома они просят отца о пощаде. Где судит консул?','At home they beg Father for mercy. Where does a consul judge?',[(37,49)]),
 (23,0,'33,63'):('Дозорный узнал изгнанника и поднял тревогу.','The lookout recognises the exile and sounds the alarm.',[(33,63)]),
 (24,3,'53,54'):('Оба спаслись. Но мост ведёт прямо в Рим!','Both escaped. The bridge still leads straight into Rome!',[(53,54)]),
 (24,2,'54'):('Плотник на берегу. Кто остался на мосту?','The carpenter is ashore. Who stayed on the bridge?',[54]),
 (25,0,'55,51'):('Царь сегодня в шатре. Кто раздаёт жалованье?','The king is in his tent. Who pays the soldiers?',[(55,51)]),
 (25,2,'56,51'):('Писец считает монеты. Кто готов рискнуть рукой?','The clerk counts coins. Who would risk a hand?',[(56,51)]),
 (26,3,'57,58'):('Дома! Но царь требует вернуть Клелию. Иначе война.','Home! But the king demands Cloelia back or there will be war.',['p75',(57,58)]),
 (27,2,'60,59'):('Полководец сам вступил в бой. Кто поведёт всадников?','The commander joins the fray. Who will lead the riders?',[(60,59)]),
 (28,3,'65,64'):('Ветеран в цепях. В подвале его никто не услышит.','In chains in a cellar, the veteran has no audience.',['p82',(65,70)]),
 (28,2,'65'):('Кредитор о цепях помалкивает. Спроси должника.','The lender says nothing of chains. Ask the debtor.',[65,74]),
 (29,3,'67,64'):('Рим снова спасён. А долги остались.','Rome is safe again. The debts remain.',[(67,64),(67,70)]),
 (30,3,'68,69'):('Сенаторы выбрали своего. А плебеи за него голосовали?','The senators chose their man. Did the plebs vote for him?',[(72,69)]),
 (30,2,'68,64,65'):('Менений уговаривает кредитора. Тот уже принёс цепи.','Menenius pleads. The creditor has brought chains.',[(72,64,65),(68,70,65)])}

def play(n,i,actors,t,pose,line,ease):
 def pair(j,h=213,x=320,y=339):return pose('p'+str(j),x,h,y)
 def progress(start,end):return ease((t-start)/(end-start))
 step=5*abs(math.sin(18*t))*(1-progress(.81,1))
 if n==24:
  if i==0:return [pair(63 if t<.34 else 64 if t<.66 else 65,207,375-55*progress(0,.35),339-step*(t<.34))]
  if i==1:return [pair(66 if t<.35 else 67 if t<.7 else 68,199,320+8*math.sin(48*t)*(1-t))]
  if t<.29:return [pair(69,173,320,317+21*progress(0,.29))]
  if t<.77:
   u=progress(.29,.77)
   return [pair(70,94,435-152*u,239+16*u-66*math.sin(math.pi*u))]
  return [pair(71,116,302+32*progress(.77,1),238)]
 if (n,i)==(28,0):return [pose(64,156+155*progress(0,.77),197+14*ease(t),339-step)]
 if (n,i)==(26,1):return [pair(76,94,206+220*ease(t),211+7*math.sin(14*t))]
 if (n,i) in [(23,2),(26,0),(29,1)]:
  return [pair({23:62,26:75,29:85}[n],179,213+197*ease(t),337-step)]
 if (n,i)==(22,2):return [pair(59,206+19*ease(t),320,335+4*ease(t))]
 if t<.28:return line(actors,progress(0,.28))
 u=progress(.28,.92)
 if (n,i)==(28,1):return [pair(81 if t<.65 else 82,212+8*u)]
 if (n,i)==(27,1):return [pose(59,480+249*u,144,332-step),pair(79,180,254+66*u)]
 if (n,i)==(23,1):return [pair(61,184,227+53*u),pose(63,446+185*u,136,331-step)]
 if (n,i)==(30,2) and t<.57:return [pose(64,186),pose(73,320,199),pose(74,462,193)]
 j=54+3*(n-21)+i if n<24 else 72+3*(n-25)+i
 h=184 if j in (55,73,80,83,86,88,89) else 208
 return [pair(j,h+11*u,320,339-5*math.sin(math.pi*u))]

films={
24:[
 ('Этруски гонят римлян к Тибру. За рекой уже видны дома.','The Etruscans chase the Romans to the Tiber. Homes stand just across the river.'),
 ('Гораций кричит своим: «Рубите мост! Я их задержу!»','Horatius shouts to his men, “Cut down the bridge! I’ll hold them off!”'),
 ('У него за спиной стучат топоры. Перед ним сверкают копья.','Axes strike behind him. Spears flash in front of him.'),
 ('Треснула последняя балка. Теперь и самому Горацию пути назад нет.','The last beam snaps. Now Horatius himself has no way back.'),
 ('Он прыгает в Тибр прямо в доспехах.','He jumps into the Tiber in full armour.'),
 ('Гораций доплыл до своих. Войско этрусков осталось на том берегу.','Horatius swims to safety. The Etruscan army is stranded on the far bank.')],
30:[
 ('Пока солдат воевал за Рим, его хозяйство сгорело.','While a soldier fought for Rome, his farm burned down.'),
 ('Чтобы выжить, он занял денег. За долги его заковали в цепи.','He borrowed money to survive. When he could not repay it, he was put in chains.'),
 ('Таких должников много. Плебеи уходят из Рима. Кто теперь защитит город?','Many owe money. The plebs walk out of Rome. Who will defend the city now?'),
 ('Сенат прислал Менения просить их вернуться. Плебеи выдвинули условие.','The Senate sends Menenius to ask them back. The plebs have a condition.'),
 ('«Мы сами выберем тех, кто за нас вступится». Так появились народные трибуны.','“We will choose our own defenders.” These were the first tribunes of the plebs.'),
 ('Теперь, если плебея обижали, он мог позвать на помощь трибуна.','Now a plebeian facing abuse could call on a tribune for help.')]}
