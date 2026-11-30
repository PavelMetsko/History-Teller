#!/usr/bin/env python3
"""Все рецепты главы «Вьетнам» разом: vietnam_recipes + vietnam_recipes_2..5 (дубли id — берётся первый).

    python3 tools/batches/vietnam_recipes_all.py            записать рецепты в factory/recipes
    python3 tools/batches/vietnam_recipes_all.py --ids      список id для factory/build.py
    python3 tools/batches/vietnam_recipes_all.py --missing  id, у которых ещё нет спрайтов в Content/art_v2
"""
import importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "factory", "recipes")
POSES = ("", "_triumph", "_defeated", "_plot", "_dead")
seen, RECIPES = set(), []
for name in ["vietnam_recipes"] + [f"vietnam_recipes_{n}" for n in range(2, 6)]:
    for r in importlib.import_module(name).RECIPES:
        if r["id"] not in seen:
            seen.add(r["id"]); RECIPES.append(r)

if __name__ == "__main__":
    if "--ids" in sys.argv:
        print(" ".join(r["id"] for r in RECIPES))
    elif "--missing" in sys.argv:
        art = os.path.join(ROOT, "Content", "art_v2")
        print(" ".join(r["id"] for r in RECIPES
                       if not all(os.path.exists(os.path.join(art, f"char_{r['id']}{p}.webp")) for p in POSES)))
    else:
        for r in RECIPES:
            json.dump(r, open(os.path.join(OUT, r["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(len(RECIPES), "рецептов ->", os.path.relpath(OUT, ROOT))
