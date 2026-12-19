#!/usr/bin/env python3
"""Сборка облачного бандла контента из Content/ — третья цель того же пайплайна,
что и tools/sync_content.py (тот разливает Content/ по бандлам платформ).

Раскладка на выходе:
    manifest.json          индекс: главы, зависимости, хеши. Короткий TTL.
    f/<sha256>             сами файлы, адресуемые по содержимому. Иммутабельны → кешируются вечно.

Контент-адресация даёт бесплатный дедуп: одна и та же картинка фона, использованная в семи
сценах, лежит в облаке одним объектом.

Клиент качает manifest → core (игра становится работоспособной) → файлы главы при её открытии.
Проверяет sha256, кладёт во временную папку и переключается атомарно.

Usage:
    python3 tools/publish_content.py [--out dist/content] [--version N] [--serve [PORT]]
"""
from __future__ import annotations   # системный python3 здесь 3.9 — без этого `str | None` не парсится

import argparse
import hashlib
import http.server
import json
import shutil
import socketserver
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "Content"

# Позы персонажей: докладываются к базовому спрайту, если файл есть (движок сам решает, рисовать ли).
POSES = ["dead", "defeated", "plot", "triumph"]
# SFX — имена из Audio.SFX (iOS) / Audio.SFX (Android). Нужны всегда, не привязаны к главе.
SFX = ["place", "select", "accent", "win", "error"]
# Персонажи на главном экране (MenuView.swift / MenuScreen в Root.kt).
MENU_CHARACTERS = ["caesar", "cleopatra"]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# id уровня → файл. Имя файла не всегда совпадает с id (cleopatra_rome лежит в cleopatra_heir.json),
# поэтому в облаке ключом служит id, а путь берём отсюда.
LEVEL_PATHS: dict = {}


def load_levels() -> list[dict]:
    out = []
    for p in sorted(CONTENT.glob("*/levels/*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        LEVEL_PATHS[d["id"]] = p
        out.append(d)
    return out


def art(name: str) -> str | None:
    """Логический путь к арту, если файл существует (поз может не быть — это нормально)."""
    return f"art/{name}.webp" if (CONTENT / "art" / f"{name}.webp").exists() else None


def chapter_files(level: dict) -> set[str]:
    """Всё, без чего уровень не отрисуется."""
    files = {f"content/levels/{level['id']}.json"}
    if level.get("epoch") in ("rome_redesign", "rome") and level["id"] in {"rr_1", "rr_2", "rr_6", "rr_15", "rr_20", "rr_24", "rr_30", "rr_38", "rr_43", "rr_50", "rr_56", "rr_60", "rr_66", "rr_72", "rr_78", "rr_82", "rr_88", "rr_90", "rr_96", "rr_103", "rr_109", "rr_112", "rr_118", "rr_123", "rr_128", "rr_135", "rr_140", "rr_144", "rr_150", "rr_157", "rr_163", "rr_171", "rr_178", "rr_186", "rr_193", "rr_201", "rr_207", "rr_211", "rr_219", "rr_226", "rr_232", "rr_240"}:
        files.add(f"films/{level['id']}.mp4")
    if (level.get("epoch") == "vietnam_redesign" or level["id"].startswith(("vr_", "us_", "gb_", "pl_", "fr_", "ru_", "it_", "bz_"))) and (CONTENT / f"films/{level['id']}.mp4").is_file():
        files.add(f"films/{level['id']}.mp4")
    timeline = f"films/{level['id']}.json"
    if (CONTENT / timeline).exists():
        files.add(timeline)
        clips = json.loads((CONTENT / timeline).read_text(encoding="utf-8"))
        files.update(f"art/{pose[0]}.webp" for clip in clips.values() for frame in clip for pose in frame[0])
    for sid in list(level.get("scenes", [])) + [level.get("cover")]:
        if sid and (a := art(f"scene_{sid}")):
            files.add(a)
    for cid in level.get("characters", []):
        for name in [f"char_{cid}"] + [f"char_{cid}_{p}" for p in POSES]:
            if a := art(name):
                files.add(a)
    if "rr_alba_shepherd" in level.get("characters", []):
        for frame in range(9):
            files.add(f"art/char_rr_alba_shepherd_rescue{frame}.webp")
    if music := level.get("music"):
        if (CONTENT / "audio" / f"{music}.m4a").exists():
            files.add(f"audio/{music}.m4a")
    return files


def cover_file(level: dict) -> str | None:
    """Обложка уровня — единственный арт, нужный карте главы. Всё прочее ждёт открытия уровня."""
    sid = level.get("cover") or next(iter(level.get("scenes", [])), None)
    return art(f"scene_{sid}") if sid else None


def load_demo() -> str | None:
    """Показательный уровень — `Content/demo.json`. На нём построены онбординг и экран
    загрузки главы, поэтому он и его арт лежат в core: оба экрана показываются ДО того,
    как скачана хоть одна глава."""
    f = CONTENT / "demo.json"
    return json.loads(f.read_text(encoding="utf-8")).get("level") if f.exists() else None


def core_files(chapters: list, levels: list) -> set[str]:
    """Нужно до открытия любой главы: БД, локализация, пропсы, звуки интерфейса, тема меню,
    а также арт, который видно ещё до выбора главы — иначе первый запуск встречает пустым
    меню и карточками глав без обложек."""
    files = {"content/characters.json", "content/scenes.json", "content/rules.json", "content/chapters.json"}
    files |= {f"content/i18n/{p.stem}.json" for p in (CONTENT / "i18n").glob("*.json")}
    files |= {f"art/{p.name}" for p in (CONTENT / "art").glob("prop_*.webp")}
    files |= {f"audio/{n}.m4a" for n in SFX if (CONTENT / "audio" / f"{n}.m4a").exists()}
    if (CONTENT / "audio" / "theme.m4a").exists():
        files.add("audio/theme.m4a")
    # Метаданные склейки лупа (priming AAC) — нужны Android-плееру для бесшовного лупа.
    if (CONTENT / "audio" / "loops.json").exists():
        files.add("audio/loops.json")
    # Обложки всех глав — экран выбора эпохи.
    for c in chapters:
        if a := art(f"scene_{c['cover']}"):
            files.add(a)
    # Спрайты на главном экране (заданы в MenuView / MenuScreen).
    for cid in MENU_CHARACTERS:
        if a := art(f"char_{cid}"):
            files.add(a)
    # Демо-уровень целиком: его разбирает онбординг и собирает экран загрузки главы.
    if demo := load_demo():
        lv = next((l for l in levels if l["id"] == demo), None)
        if lv is None:
            sys.exit(f"demo.json ссылается на уровень {demo}, которого нет")
        files |= chapter_files(lv)
    return files


def source_of(logical: str) -> Path:
    """Логический путь → файл в Content/. Глобальная БД исторически лежит в Content/rome/."""
    if logical.startswith("content/levels/"):
        return LEVEL_PATHS[logical.rsplit("/", 1)[1][:-5]]
    if logical.startswith("content/i18n/"):
        return CONTENT / "i18n" / logical.rsplit("/", 1)[1]
    if logical == "content/chapters.json":
        return CONTENT / "chapters.json"
    if logical.startswith("content/"):
        return CONTENT / "rome" / logical.rsplit("/", 1)[1]
    return CONTENT / logical


def load_disabled() -> list:
    """Выключенные уровни — `Content/disabled.json`. Это рубильник: правишь файл, публикуешь
    манифест, и уровень пропадает у всех, кто уже поставил игру. Пересборка не нужна."""
    f = CONTENT / "disabled.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []


def build(out: Path, version: int, theatre: bool = False, *, preview_chapter: str | None = None, link_objects: bool = False, minimum: str = "1.0") -> dict:
    stage = CONTENT / "theatre"
    actors = {p.stem[5:] for p in stage.glob("char_*.webp")} if theatre else set()
    if theatre and not actors:
        sys.exit("Empty theatre cast")
    # Keep logical paths stable. Never mix a new puppet with the previous pose set.
    omitted = {f"art/char_{cid}_{pose}.webp" for cid in actors for pose in POSES}
    def staged(files):
        return files - omitted

    chapters_meta = json.loads((CONTENT / "chapters.json").read_text(encoding="utf-8"))
    if link_objects and (out.resolve() == (ROOT / 'dist/content').resolve() or out.exists()):
        raise ValueError('Linked staging requires a new isolated folder')
    LEVEL_PATHS.clear()
    levels = load_levels()
    demo_path = CONTENT / "demo.json"
    demo_meta = json.loads(demo_path.read_text()) if demo_path.exists() else {}
    standalone_demo = demo_meta.get("level") if demo_meta.get("demoOnly") else None
    if preview_chapter:
        if out.resolve() == (ROOT / 'dist/content').resolve():
            raise ValueError('A single chapter preview requires an isolated folder')
        chapters_meta = [c for c in chapters_meta if c['id'] == preview_chapter]
        if len(chapters_meta) != 1:
            raise ValueError(preview_chapter)
    disabled = load_disabled()

    per_chapter: dict[str, set[str]] = {}
    level_ids: dict[str, list[str]] = {}
    per_level: dict[str, list[str]] = {}
    for lv in levels:
        if lv["id"] == standalone_demo:
            continue
        epoch = lv["epoch"]
        if preview_chapter and epoch != preview_chapter:
            continue
        assets = staged(chapter_files(lv))
        per_chapter.setdefault(epoch, set()).update(assets)
        level_ids.setdefault(epoch, []).append(lv["id"])
        per_level[lv["id"]] = sorted(assets)

    core = staged(core_files(chapters_meta, levels))
    known = {c["id"] for c in chapters_meta}
    if orphans := set(per_chapter) - known:
        sys.exit(f"уровни ссылаются на главы, которых нет в chapters.json: {sorted(orphans)}")

    # Файлы, попавшие сразу в несколько глав (общий арт), остаются в каждой — клиент качает
    # по хешу, так что физически объект всё равно один.
    all_logical = core | {f for s in per_chapter.values() for f in s}

    files = {}
    fdir = out / "f"
    fdir.mkdir(parents=True, exist_ok=True)
    for logical in sorted(all_logical):
        src = source_of(logical)
        if theatre and logical.startswith("art/") and (stage / src.name).is_file():
            src = stage / src.name
        if not src.exists():
            sys.exit(f"нет исходника для {logical} (искал {src})")
        h = sha256(src)
        files[logical] = {"h": h, "s": src.stat().st_size}
        dst = fdir / h
        if not dst.exists():
            if link_objects:
                dst.symlink_to(src.resolve(strict=True))
            else:
                shutil.copy(src, dst)

    by_id = {l["id"]: l for l in levels}
    ads_file = CONTENT / "ads.json"
    ads = json.loads(ads_file.read_text(encoding="utf-8")) if ads_file.exists() else None

    ordered = {ch: sorted(ids, key=lambda i: by_id[i]["order"]) for ch, ids in level_ids.items()}

    # One request for the map. Retain individual objects for older clients and incremental updates.
    for chapter in ordered:
        if chapter not in ("rome_redesign", "vietnam_redesign") and not ordered[chapter][0].startswith(("rr_", "vr_", "us_", "gb_", "pl_", "fr_", "ru_", "it_", "bz_")):
            continue
        keys = [f"content/levels/{level}.json" for level in ordered[chapter]]
        entries = {key: (fdir / files[key]["h"]).read_bytes().decode("utf-8") for key in keys}
        packed = json.dumps(entries, ensure_ascii=False, separators=(",", ":")).encode()
        digest = hashlib.sha256(packed).hexdigest()
        (fdir / digest).write_bytes(packed)
        files[f"content/index/{chapter}.json"] = {"h": digest, "s": len(packed)}

    bonus = 0
    if theatre:
        bonus = json.loads((CONTENT / "theatre.json").read_text())["checkpointXP"]
        if type(bonus) is not int or not 0 <= bonus <= 1000:
            sys.exit("checkpointXP must be an integer from 0 to 1000")
    manifest = {
        "version": version,
        "minAppVersion": minimum,
        "chapters": [
            {**c, "levels": ordered[c["id"]]}
            for c in sorted(chapters_meta, key=lambda c: c["number"])
            if c["id"] in per_chapter
        ],
        "disabled": disabled,
        "demo": load_demo(),
        **({"paperActors": sorted(actors), "checkpointXP": bonus} if theatre else {}),
        # Настройки рекламы (`Content/ads.json`): частота интерстишела и т.п. Меняются без релиза.
        **({"ads": ads} if ads else {}),
        "core": sorted(core),
        # Что нужно, чтобы ОТКРЫТЬ карту главы: одни описания уровней (килобайты). Это единственное,
        # чего игрок ждёт перед входом в главу.
        "chapterIndex": {ch: [f"content/levels/{i}.json" for i in ids] for ch, ids in sorted(ordered.items())},
        # Обложки карточек — качаются фоном, в порядке прохождения: карта открывается сразу,
        # а картинки наливаются на глазах.
        "chapterCovers": {ch: [c for i in ids if (c := cover_file(by_id[i]))]
                          for ch, ids in sorted(ordered.items())},
        # Всё для одного уровня. Гейт при входе в уровень и единица фоновой докачки.
        "levelFiles": {k: v for k, v in sorted(per_level.items())},
        # Глава целиком. Осталось для клиентов, выпущенных до поуровневой загрузки.
        "chapterFiles": {k: sorted(v) for k, v in sorted(per_chapter.items())},
        "files": files,
    }
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n",
                                       encoding="utf-8")
    return manifest


def report(manifest: dict, out: Path):
    files = manifest["files"]
    total = sum(f["s"] for f in files.values())
    objects = len({f["h"] for f in files.values()})
    on_disk = sum(p.stat().st_size for p in (out / "f").iterdir())
    core = sum(files[f]["s"] for f in manifest["core"])
    print(f"манифест v{manifest['version']}: {len(manifest['chapters'])} глав, "
          f"{len(files)} логических файлов → {objects} объектов")
    print(f"дедуп: {total/1e6:.1f} МБ логически → {on_disk/1e6:.1f} МБ в облаке "
          f"(минус {(total-on_disk)/1e6:.1f} МБ)")
    print(f"core со всеми языками: {core/1e6:.2f} МБ")
    if manifest.get("minAppVersion") == "5.0.0":
        for lang in sorted(Path(k).stem for k in manifest["core"] if k.startswith("content/i18n/")):
            needed = {files[k]["h"]:files[k]["s"] for k in manifest["core"]
                      if not k.startswith("content/i18n/") or Path(k).stem in {"ru","en",lang}}
            print(f"  {lang} · стартовые объекты без манифеста: {sum(needed.values())/1e6:.2f} МБ")
    if manifest["disabled"]:
        print(f"выключено: {', '.join(manifest['disabled'])}")
    print("глава: [вход на карту] + [обложки фоном] / глава целиком; в скобках — вес уровня")
    for c in manifest["chapters"]:
        cid = c["id"]
        total_ch = sum(files[f]["s"] for f in manifest["chapterFiles"][cid])
        idx = sum(files[f]["s"] for f in manifest["chapterIndex"][cid])
        cov = sum(files[f]["s"] for f in manifest["chapterCovers"][cid])
        per = [sum(files[f]["s"] for f in manifest["levelFiles"][i]) for i in c["levels"]]
        print(f"  {c['number']}. {cid:11s} {len(c['levels']):2d} уровней  "
              f"[{idx/1e3:5.0f} КБ] + [{cov/1e6:5.2f} МБ] / {total_ch/1e6:5.2f} МБ  "
              f"(уровень ~{sum(per)/len(per)/1e6:.2f}, макс {max(per)/1e6:.2f} МБ)")


def serve(out: Path, port: int):
    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=str(out), **kw)

        def end_headers(self):
            # Манифест перечитываем часто, объекты иммутабельны — как в проде.
            self.send_header("Cache-Control",
                             "no-cache" if self.path.endswith("manifest.json") else "max-age=31536000, immutable")
            super().end_headers()

        def log_message(self, fmt, *a):
            # Лог нужен: когда устройство молча играет на старом кеше, единственный способ
            # понять, дошёл ли до стенда хоть один запрос, — увидеть его здесь.
            print(f"  {self.client_address[0]}  {fmt % a}", flush=True)

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", port), Handler) as httpd:
        print(f"стенд: http://localhost:{port}/manifest.json  (Ctrl-C для остановки)")
        httpd.serve_forever()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--theatre", action="store_true", help="Use Content/theatre overlays in a separate preview bundle")
    ap.add_argument("--version", type=int, default=1)
    ap.add_argument("--serve", nargs="?", type=int, const=8787)
    ap.add_argument("--allow-holes", action="store_true")
    a = ap.parse_args()
    if not a.out:
        a.out = "dist/theatre" if a.theatre else "dist/content"
    if a.theatre and Path(a.out).resolve() == (ROOT / "dist/content").resolve():
        sys.exit("Use a separate directory for the theatre preview")
    out = (ROOT / a.out) if not Path(a.out).is_absolute() else Path(a.out)
    # Страховка: каталог с дырами уезжать не должен — приложение подставляет русский вместо
    # недостающего ключа, и игрок видит смесь языков. Сначала tools/i18n/translate.py --missing.
    ru_keys = set(json.loads((CONTENT / "i18n" / "ru.json").read_text(encoding="utf-8")))
    holes = {}
    for f in sorted((CONTENT / "i18n").glob("*.json")):
        if f.stem == "ru":
            continue
        miss = ru_keys - set(json.loads(f.read_text(encoding="utf-8")))
        if miss:
            holes[f.stem] = sorted(miss)
    if holes and "--allow-holes" not in sys.argv:
        for lang, miss in holes.items():
            print(f"!! {lang}: нет {len(miss)} ключей, напр. {miss[:5]}")
        sys.exit("публикация остановлена: сначала python3 tools/i18n/translate.py --missing")
    report(build(out, a.version, a.theatre), out)
    if a.serve:
        serve(out, a.serve)
