"""From Coriolanus to the reconstruction. Three beats per episode."""
import math
names='Кориолан Ветурия Вольск Зерно Фабий Фабии Этруск Юноша Цинциннат Посол Консул Экв Плуг Диктатор Солдаты Колья Аппий Сенатор Децемвиры Законы Вергиния Вергиний Истец Ицилий Канулей Невеста Жених Горожане Камилл Страж Галл Бренн Манлий Гусь Часовой Весы'.split()
english='Coriolanus Veturia Volscian Grain Fabius Fabii Etruscan Youth Cincinnatus Envoy Consul Aequian Plough Dictator Soldiers Stakes Appius Senator Decemvirs Laws Verginia Verginius Claimant Icilius Canuleius Bride Groom Citizens Camillus Guard Gaul Brennus Manlius Goose Sentry Scales'.split()
branches={
 (31,0,'80,48'):('Кориолан забрал зерно. Кто вступится за голодных?','Coriolanus has the grain. Who speaks for the hungry?',[(80,83,48)]),
 (32,1,'80,48'):('Послам он уже отказал. Кто знает его с детства?','He refused the envoys. Who knew him as a child?',[(80,48)]),
 (33,1,'86,84'):('Засада раскрыта. Фабий не тронет стадо.','The trap is exposed. Fabius leaves the herd alone.',[(86,84)]),
 (34,0,'90,88'):('Консул в окружении. Сам за помощью он не придёт.','The consul is surrounded. He cannot come in person.',[90]),
 (35,2,'97'):('Сенатор ищет хозяина плуга.','The senator looks for the ploughman.',[(97,92)]),
 (36,2,'69,96'):('Трибун лишился должности на время работы десяти.','The tribune holds no office while the ten govern.',[(69,96)]),
 (37,0,'66'):('Земледелец пришёл пораньше. Где авторы?','The farmer is early. Where are the authors?',[66]),
 (38,1,'101,102,100'):('Отец спорит с истцом. Кто в судейском кресле?','The father disputes the claim. Who is the judge?',[(101,100,102)]),
 (39,3,'101,96'):('Вергиний требует суда. Аппий всё ещё судья.','Verginius demands justice. Appius is still the judge.',[(101,96)]),
 (40,3,'105,106'):('Судья читает им тот же запрет. Нужен новый закон.','The judge reads the same ban. They need a new law.', ['p117']),
 (41,0,'109,94'):('Страж видит штурм издалека. Спрячь солдат.','The guard sees them coming. Hide the men.',[(109,94)]),
 (42,2,'110'):('Галл не бежит. Он идёт на Рим.','The Gaul is marching on Rome, not fleeing.',[110]),
 (43,0,'114,113'):('Гусь спокоен. Кого он должен заметить?','The goose is quiet. Who should it spot?',[(114,113)]),
 (43,2,'113,110'):('Гусь поднял шум. Но щит ему не удержать.','The goose makes a racket but cannot lift a shield.',[(113,110),(124,110)]),
 (44,1,'115,63'):('У римлянина вес честный. Кто меняет гири?','The Roman weighs fairly. Who switches the weights?',[(115,63)]),
 (45,3,'107,66'):('В Вейях нашлась крыша. Рим остался в руинах.','They have shelter at Veii. Rome lies in ruins.',[(107,66)])}

def play(n,i,actors,t,pose,line,ease):
 j=90+(n-31)*3+i
 def u(a,b):return ease((t-a)/(b-a))
 def shot(h=206,x=320,y=339):return pose('p'+str(j),x,h,y)
 step=6*abs(math.sin(18*t))*(1-u(.8,1))
 if j in (97,102,104,125,126,132):
  return [shot(178,213+191*ease(t),339-step)]
 if j==127 and t<.46:return [pose(110,125+45*ease(t),151),pose(113 if t<.25 else 124,313,107,339-step*2),pose(112,475,177)]
 if j==128 and t>.67:
  v=u(.67,1)
  return [shot(200+14*v,320+38*v,339-8*math.sin(math.pi*v))]
 if j==121 and t<.46:return [pose(109,441,192),pose(94,206,173,523-184*u(0,.46))]
 if j==130 and t<.45:return [pose(111,211,197),pose(115,413,159)]
 if j==131 and .26<t<.54:return [pose(126,248,184),pose(115,427,119)]
 if j==99 and t<.35:return [pose(120,223,160),pose(89,536-91*u(0,.35),173,337-step)]
 if j==95 and t<.32:return [pose(81,205),pose(116,411,187)]
 if j==113 and t>.76:return [pose(101,320,182)]
 if j==115 and t>.78:return [pose(94,205,186),pose(121,431,191)]
 if j==92 and t>.75:return [pose(69,188,192),pose(116,388+58*u(.75,1),182)]
 if t<.28:return line(actors,u(0,.28))
 v=u(.28,.92)
 if j in (91,118,127):return [shot(175,256+25*v),pose({91:69,118:105,127:110}[j],492+68*v,139)]
 if j in (98,101,111,124,128):return [shot(188+12*v,265+55*u(.28,.6)+6*math.sin(t*35)*(1-v))]
 if j==134:return [shot(183+13*v,320,339-7*abs(math.sin(t*15))*(1-v))]
 return [shot(193+16*v,320,339-6*math.sin(math.pi*v))]

films={
38:[
 ('Аппий хочет завладеть Вергинией. Он подговаривает знакомого солгать.','Appius wants Verginia for himself. He persuades a man to lie.'),
 ('На улице тот хватает девушку и заявляет, что она его рабыня.','In the street the man seizes her and claims she is his slave.'),
 ('Судит сам Аппий. Он велит отдать свободную девушку истцу.','Appius himself rules that the freeborn woman must go to the claimant.'),
 ('Отец просит позволить ему проститься с дочерью.','Her father asks for a moment to say goodbye.'),
 ('По рассказу Ливия, Вергиний убил дочь, чтобы не отдать её Аппию.','Livy says Verginius killed his daughter to keep her from Appius.'),
 ('В военном лагере он рассказал о суде. Солдаты восстали против децемвиров.','He told the soldiers about the trial. They rose against the ten.')],
43:[
 ('Галлы заняли Рим. На Капитолии ещё держится крепость.','The Gauls occupy Rome. The citadel on the Capitol holds out.'),
 ('Ночью галлы поднялись по скале. Часовой спал.','At night the Gauls climb the cliff. The guard sleeps.'),
 ('У храма Юноны держали священных гусей. Они услышали шаги.','The sacred geese at Juno’s temple hear footsteps.'),
 ('От крика проснулся Марк Манлий. Он успел схватить щит.','Their cries wake Marcus Manlius. He grabs his shield.'),
 ('Манлий столкнул первого галла. Тот сбил тех, кто лез следом.','Manlius pushes the first Gaul over the edge, knocking down the others.'),
 ('Так, по легенде, гуси спасли последнюю крепость Рима.','So, the story goes, the geese saved Rome’s last stronghold.')]}
