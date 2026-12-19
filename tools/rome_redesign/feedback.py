"""Non-spending contextual help shared by the first two stories."""
import json
from pathlib import Path
lines={
 'wait':('Сначала посмотрим, что было раньше…','Let’s see what happened first…'),
 'stalled':('Братья спорили и так и не построили стену.','They argued instead of building the wall.'),
 'scene':('Сначала выбери сцену.','Place a scene here before adding a character.'),
 'full':('Мест нет. Нажми на героя, чтобы убрать его.','This frame is full. Tap a character to remove them.'),
 'duplicate':('Этот герой уже здесь. Добавь другого.','Already here. Try a different character.'),
 'riverFirst':('Сначала был Тибр. Зажми кадр и перетащи в начало.','The river came first. Hold and drag this frame to the start.'),
 'hillFirst':('Спор был раньше. Зажми этот кадр и сдвинь в начало.','The quarrel came first. Hold and drag this frame to the start.'),
 'buildFirst':('Строить начали раньше. Зажми кадр и сдвинь влево.','Building came earlier. Hold this frame and drag it left.'),
 'river':('До хижины была река. Где нашли корзину?','Before the hut came the river. Where was the basket found?'),
 'hut':('На берегу братья спаслись. А где они выросли?','They survived by the river. Where did they grow up?'),
 'twins':('А где же малыши? Близнецов можно ставить в оба кадра.','Where are the babies? You can use the twins twice.'),
 'wolf':('Пастух пришёл позже. Кто напоил детей молоком?','The shepherd came later. Who nursed the twins?'),
 'adopt':('Волчица спасла малышей. Кто вырастил их как сыновей?','The wolf saved the babies. Who raised them as his sons?'),
 'quarrel':('Сначала братья поспорили. Где они выбрали место для города?','The twins argued first. Where did they choose a site?'),
 'rival':('В одиночку не поспоришь. Кого здесь не хватает?','It takes two to argue. Who is missing?'),
 'build':('Братья поссорились. Кто первым взялся за кладку?','The twins quarrelled. Who laid the first stones?'),
 'together':('Братья спорят. Убери одного со стройки.','Both want to lead. Leave just one builder.'),
 'builder':('Рем строит свой город. А чьё имя получил Рим?','Remus builds his city. Who gave Rome its name?'),
 'gate':('Рем вошёл как гость. Как он мог задеть брата?','Remus entered as a guest. How could he mock his brother?'),
 'defy':('Рем хотел высмеять защиту города. Как он попал внутрь?','Remus mocked the city’s defences. How did he get in?'),
 'witness':('Прыжка никто не видел. Кого хотел разозлить Рем?','Nobody saw the jump. Who did Remus want to provoke?'),
 'jumper':('Ромул охраняет границу. Кто решился её нарушить?','Romulus guards the boundary. Who dared to cross it?')}
def build():
 for j,lang in enumerate(('ru','en')):
  p=Path('Content/i18n')/(lang+'.json')
  t=json.loads(p.read_text())
  t.update({'ui.story.'+k:v[j] for k,v in lines.items()})
  p.write_text(json.dumps(t,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':build()
