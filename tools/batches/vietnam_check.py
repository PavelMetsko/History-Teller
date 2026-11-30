#!/usr/bin/env python3
"""Проверка пачек Вьетнама без записи в базу: эталон проходит, пустая доска — нет, канонических решений ≤ 8.
Перебор полный, но быстрый: правила заранее отфильтрованы по тегам сцен уровня, уровни считаются параллельно.

    python3 tools/batches/vietnam_check.py [номера пачек…] [--only=N]   по умолчанию — все vietnam_N.py;
    --only=N — загрузить все названные пачки, но считать уровни только пачки N. VN_WORKERS — число потоков (3).
"""
import sys, importlib, os, glob, re
import multiprocessing
HERE = os.path.dirname(os.path.abspath(__file__))
ONLY = [int(a[7:]) for a in sys.argv[1:] if a.startswith("--only=")]   # проверять уровни только этих пачек
NUMS = [int(a) for a in sys.argv[1:] if a.isdigit()] or sorted(int(re.search(r"vietnam_(\d+)\.py$", p).group(1))
                                                 for p in glob.glob(os.path.join(HERE, "vietnam_[0-9]*.py")))
sys.argv = [sys.argv[0]]
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, ".."))
import simulate as S
from pathlib import Path

chars, scenes, rules = S.load_content(Path(HERE, "..", "..", "Content", "rome"))
levels = []
for n in NUMS:
    m = importlib.import_module(f"vietnam_{n}")
    chars.update({c["id"]: c for c in m.CH})
    scenes.update({s["id"]: s for s, _ in m.SC})
    new = {r["id"] for r in m.RU}
    rules = [r for r in rules if r["id"] not in new] + m.RU
    if not ONLY or n in ONLY:
        levels += m.LV
rules.sort(key=lambda r: -r.get("priority", 0))


def check(L):
    tags = {t for s in L["scenes"] for t in scenes[s].get("tags", [])}
    rs = [r for r in rules if all(t in tags for t in r["trigger"].get("sceneTags", []))]
    sol = [(p["scene"], p["characters"]) for p in L["solution"]]
    issues = []
    if len(sol) != L["panels"]:
        issues.append("panels")
    for s, c in sol:
        if s not in L["scenes"] or len(c) > scenes[s].get("slots", 2):
            issues.append(f"bad panel {s}")
    if not S.goal_met(L["goal"], S.simulate(sol, S.initial_world(L), scenes, rs, chars)):
        issues.append("REF FAILS")
    if S.goal_met(L["goal"], S.initial_world(L)):
        issues.append("TRIVIAL")
    sols, space = S.solve(L, scenes, rs, chars)
    canon = S.canonical_count(sols, scenes)
    if canon > 8:
        issues.append(f"canonical {canon}")
    return L["id"], space, len(sols), canon, issues


if __name__ == "__main__":
    bad = 0
    with multiprocessing.get_context("fork").Pool(int(os.environ.get("VN_WORKERS", "3"))) as pool:
        for lid, space, n, canon, issues in pool.imap_unordered(check, levels):
            print(f"{lid}: {canon} канонических из {space}" + (f"  ← {issues}" if issues else ""), flush=True)
            bad += bool(issues)
    print(len(levels), "уровней, с ошибками:", bad)
