#!/usr/bin/env python3
"""Check a nine-chapter History Teller CDN bundle offline, using only manifest.json and f/."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re

PREFIX = dict(rome="rr_", vietnam="vr_", usa="us_", tudor="gb_", poland="pl_",
              revolution="fr_", empire="ru_", borgia="it_", byzantium="bz_")
LANGS = "en ru vi de es fr it nl pl pt".split()
DEMO = "cleopatra_throne"


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def level_file(lid):
    return f"content/levels/{lid}.json"


def check(directory, languages=LANGS, expected=2087):
    m = json.loads((directory / "manifest.json").read_bytes())
    files, core = m["files"], set(m["core"])
    objects = {}
    for key, meta in files.items():
        h, size = meta["h"], meta["s"]
        require(re.fullmatch(r"[a-f0-9]{64}", h), f"{key}: bad SHA-256")
        require(objects.setdefault(h, size) == size, f"{key}: inconsistent size for {h}")

    def verify(h):
        path = directory / "f" / h
        require(path.stat().st_size == objects[h], f"Wrong size: {path}")
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        require(digest.hexdigest() == h, f"Corrupted object: {path}")

    with ThreadPoolExecutor(max_workers=4) as pool:
        for _ in pool.map(verify, objects):
            pass
    print(f"{len(objects)} unique objects verified, {sum(objects.values())} bytes", flush=True)

    def fetch(key):
        return json.loads((directory / "f" / files[key]["h"]).read_bytes())

    require(all(k in files for k in core), "Dangling core reference")
    require(m["demo"] == DEMO and {k for k in core if k.startswith("content/levels/")} ==
            {level_file(DEMO)}, "Core must contain only the onboarding level")
    require(not any(k.startswith(("films/", "content/index/")) for k in core),
            "Campaign media or full chapter index in core")
    langs = {f"content/i18n/{lang}.json" for lang in LANGS}
    require(langs <= core, f"Missing catalogs in core: {sorted(langs - core)}")
    chapters = {c["id"]: c for c in m["chapters"]}
    require(len(m["chapters"]) == len(PREFIX) and set(chapters) == set(PREFIX), "Wrong store chapters")
    ids = [lid for c in chapters.values() for lid in c["levels"]]
    require(len(ids) == len(set(ids)) == expected and DEMO not in ids, f"Invalid level list: {len(ids)} entries")
    require(not set(ids).intersection(m.get("disabled", [])), "Disabled campaign levels")
    require(set(ids) == set(m["levelFiles"]), "levelFiles does not match campaign levels")
    for section in ("chapterIndex", "chapterFiles", "chapterCovers", "levelFiles"):
        for key, entries in m[section].items():
            require(all(k in files for k in entries), f"{section}.{key}: unknown object")

    texts = set()
    for db in ("characters", "scenes", "rules", "chapters"):
        require(f"content/{db}.json" in core, f"Missing {db} database")
    actors = {a["id"] for a in fetch("content/characters.json")}
    scenes = {s["id"] for s in fetch("content/scenes.json")}

    def cards(lv, available):
        lid = lv["id"]
        for field, tag, db in (("characters", "char", actors), ("scenes", "scene", scenes)):
            for name in lv[field]:
                asset = f"art/{tag}_{name}.webp"
                require(name in db and asset in available, f"{lid}: unavailable {asset} or missing database entry")
                texts.add(f"{tag}.{name}")
        for field in ("title", "intro", "goal", "hint", "fact", "source"):
            texts.add(f"level.{lid}.{field}")

    demo = fetch(level_file(DEMO))
    require(demo["id"] == DEMO, "Invalid demo object")
    cards(demo, core)
    movies = frames = 0
    for epoch, chapter in chapters.items():
        texts.update((f"chapter.{epoch}.title", f"chapter.{epoch}.subtitle"))
        ordered = [level_file(lid) for lid in chapter["levels"]]
        index = fetch(f"content/index/{epoch}.json")
        require(ordered and m["chapterIndex"][epoch] == ordered and set(index) == set(ordered),
                f"{epoch}: bad chapter index")
        chapter_files = set(m["chapterFiles"][epoch])
        previous = None
        for lid, key in zip(chapter["levels"], ordered):
            raw = index[key].encode("utf-8")
            require(hashlib.sha256(raw).hexdigest() == files[key]["h"], f"{lid}: stale packed level")
            lv = json.loads(raw)
            require(lid.startswith(PREFIX[epoch]) and lv["id"] == lid and lv["epoch"] == epoch,
                    f"{lid}: wrong chapter or ID")
            require(previous is None or previous < lv["order"], f"{lid}: order error")
            previous = lv["order"]
            local = set(m["levelFiles"][lid])
            require(key in local and local <= chapter_files, f"{lid}: chapter/level file mismatch")
            available = local | core
            cards(lv, available)
            require(len(lv["solution"]) == lv["panels"], f"{lid}: invalid panel count")
            texts.add(f"level.{lid}.epilogue")
            for n, step in enumerate(lv["solution"]):
                require(step["scene"] in lv["scenes"] and set(step["characters"]) <= set(lv["characters"]),
                        f"{lid}: unavailable solution card")
                texts.add(f"level.{lid}.place{n}")
                if lid not in ("rr_1", "rr_2", "rr_3", "rr_4"):
                    texts.update(f"level.{lid}.{field}{n}" for field in ("cast", "move", "prompt"))
            film = f"films/{lid}.mp4"
            if film in files:
                require(film in local, f"{lid}: movie unavailable on demand")
                movies += 1
                texts.add(f"level.{lid}.shot0")
            if lid == "rr_1":
                require(all(f"art/char_rr_alba_shepherd_rescue{i}.webp" in available for i in range(9)),
                        "Missing native shepherd animation")
                continue
            timeline = f"films/{lid}.json"
            require(timeline in local, f"{lid}: missing timeline")
            clips = fetch(timeline)
            require(clips, f"{lid}: empty timeline")
            sprites = set()
            for event, rows in clips.items():
                require(rows, f"{lid}: empty clip {event}")
                frames += len(rows)
                for frame in rows:
                    if not frame[0]:
                        raise ValueError(f"{lid}: empty pose list for {event}")
                    sprites.update(pose[0] for pose in frame[0])
                    # Some Rome clips override the default event with a story-specific key.
                    texts.add(frame[1] if len(frame) > 1 and frame[1] else f"event.{event}")
            for name in sprites:
                require(f"art/{name}.webp" in available, f"{lid}: unavailable sprite {name}")
        print(f"{epoch}: {len(ordered)} levels", flush=True)

    en = fetch("content/i18n/en.json")
    # Include all existing subtitle lines and custom hints, even in the native first episodes.
    prefixes = tuple(f"level.{prefix}" for prefix in PREFIX.values()) + ("ui.story.", "event.rr_alba_")
    texts.update(k for k in en if k.startswith(prefixes))
    failures = []
    for lang in languages:
        catalog = en if lang == "en" else fetch(f"content/i18n/{lang}.json")
        missing = sorted(k for k in texts if not isinstance(catalog.get(k), str) or not catalog[k].strip())
        if missing:
            failures.append(f"{lang}: {len(missing)} missing strings, e.g. {', '.join(missing[:8])}")
    require(not failures, "\n".join(failures))
    print(f"PASS: {len(ids)} levels, {movies} movies, {frames} frames, {len(texts)} required keys "
          f"checked in {', '.join(languages)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--languages", nargs="+", choices=LANGS, default=LANGS,
                        help="Check a subset of languages for a draft. Default: all ten.")
    parser.add_argument("--expected", type=int, default=2087)
    args = parser.parse_args()
    try:
        check(args.directory, args.languages, args.expected)
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        parser.exit(1, f"Bundle check failed: {exc}\n")
