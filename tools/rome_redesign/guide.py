"""Generate placement feedback only after all level sources have been built."""
from pathlib import Path
import json

ROOT=Path("Content")
LABELS={
 (9,5):("Жених","Suitor"),(21,49):("Заговорщики","Plotters"),
 (33,85):("Отряд Фабиев","Fabian troop"), (36,98):("Авторы законов","Lawmakers"), (37,98):("Авторы законов","Lawmakers"), (38,101):("Отец","Father"),
 (49,135):("Посланник","Messenger"),(70,176):("Рулевой","Pilot"),
 (75,189):("Сардинец","Islander"),(80,216):("Пехота Ганнибала","Punic infantry"),
 (85,165):("Рыбак","Fisherman"),
}
UI={
 "ui.rr_intro":("Древний Рим","Ancient Rome"),
 "ui.story.prior":("Сначала закончи кадр №%s.","Finish frame %s first."),
 "ui.story.removeActor":("Лишний герой. Убрать «%s» ×","Wrong character. Remove “%s” ×"),
 "ui.story.moveFrame":("Зажми и перетащи в кадр №%s.","Hold and drag to frame %s."),
 "ui.story.repeatScene":("Эта сцена уже на месте. Здесь нужна другая.","That scene is already in place. Choose another here."),
 "ui.story.scene":("Сначала поставь сюда сцену.","Place a scene here first."),
 "ui.story.full":("Нет места. Нажми на героя, чтобы убрать его.","Full. Tap a character to remove them."),
 "ui.story.duplicate":("Этот герой уже здесь.","Already in this frame."),
}

def apply(t,lang):
 clues={}
 for row in Path(__file__).with_name("scene_clues.ru").read_text().splitlines():
  n,*items=row.split("|")
  assert n not in clues,n
  clues[n]=items
 for key,v in UI.items(): t[key]=v[lang]
 for path in (ROOT/"rome_redesign/levels").glob("rr_*.json"):
  level=json.loads(path.read_text())
  n=level["id"][3:]
  assert len(clues[n])==len(level["solution"]),n
  prefix="level."+level["id"]+"."
  for i,panel in enumerate(level["solution"]):
   name=t["scene."+panel["scene"]]
   clue=clues[n][i].strip()
   assert clue and len(clue)<=55 and clue!=t.get(prefix+"prompt"+str(i)),(n,i,clue)
   t[prefix+"place"+str(i)]=("Лишняя сцена. "+clue if lang==0 else f"Wrong scene. Look for {name}.")
   assert len(set(panel["characters"]))==len(panel["characters"])
  assert len({p["scene"] for p in level["solution"]})==len(level["solution"])
  for key in ("goal","intro","fact","epilogue"):
   assert t[prefix+key].strip(),(prefix,key)
