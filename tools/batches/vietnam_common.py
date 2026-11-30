"""Общие помощники пачек главы «Вьетнам» (epoch vietnam) — поверх движка пачек Польши (poland_1).

Реестр сюжетов: docs/countries/vietnam_registry.md (согласован с GPT-5.5). Формулы острых тем —
docs/countries/vietnam_gpt_review.md, раздел 4. Глава в работе: minAppVersion "99.0".

Уровень собирается из «битов»: beat() = сцена + её единственное правило. Цепочка флагов задаёт порядок,
бит-ловушка ставит флаг, который запрещён целью или гасит следующий бит. Все флаги и id — с суффиксом _vn.
"""
import poland_1 as P
from poland_1 import char, scene, actor, setf, remf, addr, rule, flag, nflag, texts  # noqa: F401

P.LEVELS = P.rp("Content/vietnam/levels")
P.CHAPTER = {"id": "vietnam", "number": 9, "cover": "bach_dang_938_vn", "icon": "leaf.fill", "free": False,
             "minAppVersion": "99.0"}

ACTS = ["Акт I · Легенды", "Акт II · Древность и северное владычество", "Акт III · Первые династии",
        "Акт IV · Династия Ли", "Акт V · Династия Чан", "Акт VI · Мин и Лам Сон", "Акт VII · Поздние Ле и раскол",
        "Акт VIII · Чинь и Нгуен", "Акт IX · Тэйшоны", "Акт X · Империя Нгуен", "Акт XI · Французское завоевание",
        "Акт XII · Новый век"]

CHAPTER_TEXTS = {
    "chapter.vietnam.title": "Вьетнам",
    "chapter.vietnam.subtitle": "От легенд до 1918 года",
    "map.vietnam": "Вьетнам",
    **{f"act.vietnam.{i}": a for i, a in enumerate(ACTS, 1)},
}

MUSIC = {"t": "vietnam_tension", "b": "vietnam_battle", "c": "vietnam_ceremony", "r": "vietnam_romance"}
ICON = {"a": "icon_ally", "c": "icon_crown", "d": "icon_dead", "p": "icon_plot"}


def C(id, name, emoji, tags=None):
    return char(id, name, tags or [id], emoji)


def beat(sid, name, emoji, action, icon, donor, comment, who, effects, priority=10):
    """Сцена и её правило. who: [(персонаж, роль, [нужные флаги], [запретные флаги])] по слотам;
    effects: [(номер слота, флаг)] — флаг "dead"/"away" общий, остальные свои."""
    tag = f"sig_{sid}"
    v = "ABC"
    actors = []
    for i, w in enumerate(who):
        cid, _, need, ban = (list(w) + [None, None])[:4]
        actors.append(actor(v[i], i, tags=[cid], flags=need or None, notFlags=ban or None))
    sc = scene(sid, name, [tag], len(who), emoji, action, ICON[icon], [w[1] for w in who], donor)
    ru = rule(f"{sid}_sig", comment, tag, actors, [setf(v[i], f) for i, f in effects], priority)
    return sc, ru


def level(id, order, act, mood, cover, panels, scenes, chars, flags, rels, goal, solution, accuracy):
    d = P.level(id, order, ACTS[act - 1], MUSIC[mood], cover, panels, scenes, chars, flags, rels, goal, solution, accuracy)
    d["epoch"] = "vietnam"
    return d


def bait(id, name, tag, slots, donor, roles):
    icon = {"v_battle": "icon_dead", "v_kill": "icon_dead"}.get(tag, "icon_ally")
    act = {"v_battle": "битва", "v_parley": "переговоры", "v_bribe": "подкуп", "v_wed": "свадьба",
           "v_flee": "уход", "v_prepare": "подготовка", "v_kill": "убийство"}[tag]
    emoji = {"v_battle": "⚔️", "v_parley": "🤝", "v_bribe": "💰", "v_wed": "💍", "v_flee": "🚪", "v_prepare": "🛡️", "v_kill": "🗡️"}[tag]
    return scene(id, name, [tag], slots, emoji, act, icon, roles, donor)


PARLEY = ["кто требует", "кто уступает"]
BATTLE = ["нападающий", "защитник"]


class Batch:
    """Накопитель пачки: b.add(beats…), b.level(…), b.text(…)."""
    def __init__(self):
        self.CH, self.SC, self.RU, self.LV, self.TX = [], [], [], [], {}

    def chars(self, *cs): self.CH += cs
    def beats(self, *bs):
        for sc, ru in bs:
            self.SC.append(sc); self.RU.append(ru)
    def scenes(self, *ss): self.SC += ss
    def level(self, *a): self.LV.append(level(*a))
    def text(self, *a): self.TX.update(texts(*a))
    def run(self): run(self.CH, self.SC, self.RU, self.LV, self.TX)


def run(chars, scenes, rules, levels, txt):
    P.NEW_CHARS, P.NEW_SCENES, P.NEW_RULES, P.NEW_LEVELS, P.TEXTS = chars, scenes, rules, levels, txt
    P.CHAPTER_TEXTS = CHAPTER_TEXTS
    P.main()
