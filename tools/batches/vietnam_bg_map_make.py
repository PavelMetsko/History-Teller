#!/usr/bin/env python3
"""Раздать 15 фонов «Вьетнама» по сценам: карту vietnam_bg_map.json подбирает Gemini по названию сцены и уровня.
    source ~/.zshenv; python3 tools/batches/vietnam_bg_map_make.py     (дописывает только сцены без фона в карте)"""
import json, glob, os, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; HERE = Path(__file__).parent
BG = json.load(open(HERE / "vietnam_bg_prompts.json", encoding="utf-8"))
MAPF = HERE / "vietnam_bg_map.json"
MAP = json.load(open(MAPF)) if MAPF.exists() else {b: [] for b in BG}
ru = json.load(open(ROOT / "Content/i18n/ru.json", encoding="utf-8"))
done = {s for v in MAP.values() for s in v}
rows = []
for f in sorted(glob.glob(str(ROOT / "Content/vietnam/levels/*.json")), key=lambda f: json.load(open(f))["order"]):
    L = json.load(open(f))
    for s in L["scenes"]:
        if s.endswith("_vn") and s not in done and all(s != r[0] for r in rows):
            rows.append((s, f"{ru.get('scene.'+s, s)} | уровень «{ru.get('level.'+L['id']+'.title','')}», {L['act']}; {ru.get('level.'+L['id']+'.goal','')[:140]}"))
print("сцен к раздаче:", len(rows))
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=" + os.environ["GEMINI_API_KEY"]
for i in range(0, len(rows), 80):
    chunk = dict(rows[i:i + 80])
    prompt = ("Игра об истории Вьетнама. Для каждой сцены выбери ОДИН самый подходящий фон из списка (по месту и эпохе действия). "
              "Тронный зал thang_long_royal_court — только для сцен при дворе до XVIII века на севере; hue_imperial_citadel — двор Нгуенов (XIX–XX вв.) "
              "и Фусуан; french_colonial_city — города при французах, порты, пароходы; не злоупотребляй одним фоном.\n"
              "Фоны:\n" + "\n".join(f"- {k}: {v[:160]}" for k, v in BG.items()) +
              "\n\nСцены (id: описание):\n" + json.dumps(chunk, ensure_ascii=False, indent=0) +
              "\n\nВерни ТОЛЬКО JSON {id сцены: имя фона}.")
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}).encode()
    for a in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"}), timeout=240) as r:
                res = json.loads(json.loads(r.read())["candidates"][0]["content"]["parts"][0]["text"]); break
        except Exception as e:
            print(" retry", repr(e)[:80]); time.sleep(10 * (a + 1)); res = {}
    for s, b in res.items():
        if s in chunk and b in BG:
            MAP[b].append(s)
    json.dump(MAP, open(MAPF, "w"), ensure_ascii=False, indent=1)
    print(i + len(chunk), {k: len(v) for k, v in MAP.items()}, flush=True)
