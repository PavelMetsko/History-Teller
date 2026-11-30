#!/usr/bin/env python3
"""Падежи имён в русских текстах «Вьетнама» после vietnam_ru_names.py (Gemini + строгая проверка).

Модель может менять только окончания слов-имён; всё остальное сверяется пословно.
Результат копится в tools/batches/vietnam_ru_cases.json {ключ: {"base": до, "final": после}}
и применяется к ru.json. Повторный запуск без ключа API просто применяет сохранённое."""
import json, os, re, sys, glob, time, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import vietnam_ru_names as V

ROOT = Path(__file__).resolve().parents[2]
RU = ROOT / "Content/i18n/ru.json"
STORE = Path(__file__).with_suffix(".json")
store = json.loads(STORE.read_text(encoding="utf-8")) if STORE.exists() else {}
ru = json.loads(RU.read_text(encoding="utf-8"))

female_ids = set()
for f in glob.glob(str(Path(__file__).parent / "vietnam_recipes*.py")):
    female_ids |= set(re.findall(r'(?:lady|countrywoman|warrior_lady)\(\s*"([a-z0-9_]+)"', open(f, encoding="utf-8").read()))
FEMALE = sorted({re.sub(r"^(?:[А-ЯЁа-яё]+ )*?(?=[А-ЯЁ][а-яё]+(?: [А-ЯЁ][а-яё]+)*$)", "", ru.get(f"char.{i}", "")) for i in female_ids} - {""})

TOK = re.compile(r"[А-Яа-яЁё\-]+|[^А-Яа-яЁё\-]+")
def ok(base, new):
    a, b = TOK.findall(base), TOK.findall(new)
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        if x == y:
            continue
        # меняться может только слово с заглавной, и только окончание (до 2 букв снять, до 3 добавить)
        if not (x[:1].isupper() and re.fullmatch(r"[А-Яа-яЁё\-]+", x) and len(x) >= 2):
            return False
        stem = os.path.commonprefix([x, y])
        if len(x) - len(stem) > 1 or len(y) - len(stem) > 3 or len(stem) < 2:
            return False
    return True

def call(text):
    key = os.environ["GEMINI_API_KEY"]
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={key}"
    body = json.dumps({"contents": [{"parts": [{"text": text}]}],
                       "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}).encode()
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"}), timeout=240) as r:
                return json.loads(json.loads(r.read())["candidates"][0]["content"]["parts"][0]["text"])
        except Exception as e:
            print("   retry", a + 1, repr(e)[:100], flush=True); time.sleep([5, 15, 40, 60, 90, 120][a])
    return None

PROMPT = """Ты корректор русского текста. В значениях JSON имена и топонимы (вьетнамские, китайские, французские) были
механически вставлены в именительном падеже. Поставь их в нужный по контексту падеж по нормам русского языка:
- мужские имена на согласную или «й» склоняются, у составных вьетнамских и китайских — только последняя часть
  (Ле Лой → у Ле Лоя; Нгуен Ань → к Нгуен Аню; Му Шэн → армию Му Шэна; Ривьер → гибель Ривьера);
- имена на гласную не склоняются (Чан Хынг Дао, Гарнье, Пиньо, Зьеу, Хюэ);
- женские имена не склоняются никогда; женские здесь: %s;
- топонимы на согласную склоняются (в Тханглонге, под Ханоем, из Дайвьета, у Батьданга); на гласную — нет;
- после родового слова (король, император, принц, полководец, наместник, река, гора, озеро, город, крепость, провинция,
  дом, династия, род, титул, храм, пагода, мост, корабль) имя человека склоняется вместе с ним (королю Ле Лою),
  а топоним и название остаются в именительном (на реке Батьданг, у моста Каузэй, дом Нгуен, династия Чан);
- названия книг, титулы и слова в кавычках не трогай.
НИЧЕГО больше не меняй: ни слов, ни порядка, ни пунктуации, ни пробелов. Если имя уже стоит верно — оставь.
Верни ТОЛЬКО JSON с теми же ключами.

%s"""

todo = [k for k in sorted(ru) if V.is_vn(k) and not k.startswith(("char.", "act.", "chapter.", "map."))
        and re.search(r"[А-ЯЁ]", ru[k][1:]) and not (k in store and store[k]["base"] in (ru[k], None) or k in store and store[k]["final"] == ru[k])]
print("к правке:", len(todo), "женских имён:", len(FEMALE), flush=True)
if todo and os.environ.get("GEMINI_API_KEY"):
    B = 25
    for i in range(0, len(todo), B):
        chunk = {k: ru[k] for k in todo[i:i + B]}
        res = call(PROMPT % (", ".join(FEMALE), json.dumps(chunk, ensure_ascii=False))) or {}
        bad = 0
        for k, base in chunk.items():
            new = res.get(k, base)
            if not isinstance(new, str) or not ok(base, new):
                bad += 1; new = base
            store[k] = {"base": base, "final": new}
        print(f"  {i + len(chunk)}/{len(todo)} отклонено правок: {bad}", flush=True)
        STORE.write_text(json.dumps(store, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")

n = 0
for k, v in store.items():
    if ru.get(k) == v["base"] and v["final"] != v["base"]:
        ru[k] = v["final"]; n += 1
RU.write_text(json.dumps(ru, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
print("применено правок падежей:", n)
