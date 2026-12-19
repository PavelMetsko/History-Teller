#!/usr/bin/env python3
"""Stage all redesigned chapters for a local publish_content build, without uploading."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import tempfile
import shutil

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'Content'
OUT = ROOT / 'dist/chapters-source'
# Store IDs, independent build directories and persistent story IDs.
CHAPTERS = {
    'rome': ('rome', 'rr_'),
    'vietnam': ('vietnam', 'vr_'),
    'usa': ('usa', 'us_'),
    'tudor': ('england', 'gb_'),
    'poland': ('poland', 'pl_'),
    'revolution': ('france', 'fr_'),
    'empire': ('russia', 'ru_'),
    'borgia': ('italy', 'it_'),
    'byzantium': ('byzantium', 'bz_'),
}


def source(epoch):
    if epoch in ('rome', 'vietnam'):
        return BASE, epoch + '_redesign'
    return ROOT / 'dist' / (CHAPTERS[epoch][0] + '-source'), epoch


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')


def catalogs(out):
    for path in sorted((BASE / 'i18n').glob('*.json')):
        original = read(path)
        result = original.copy()
        for epoch, (_, prefix) in CHAPTERS.items():
            src, src_epoch = source(epoch)
            if src == BASE:
                for key, value in original.items():
                    if key.startswith('act.' + src_epoch + '.') or key == 'chapter.' + src_epoch + '.subtitle':
                        result[key.replace(src_epoch, epoch)] = value
                continue
            country = src / 'i18n' / path.name
            if country.is_symlink() and country.resolve() == path:
                continue
            keys = ('act.' + epoch + '.', 'chapter.' + epoch + '.', 'map.' + epoch,
                    'level.' + prefix, 'scene.' + prefix, 'event.' + prefix, 'char.' + prefix)
            for key, value in read(country).items():
                if key.startswith(keys) and (key not in original or value != original[key]):
                    result[key] = value
        write(out / 'i18n' / path.name, result)
        print(path.stem, len(result), 'strings')


def merge_db(out):
    for kind in ('characters', 'scenes', 'rules'):
        rel = Path('rome') / (kind + '.json')
        merged = read(BASE / rel)
        baseline = len(merged)
        seen = {row['id'] for row in merged}
        if len(merged) != len(seen):
            raise ValueError(f'Duplicate IDs in {BASE / rel}')
        for epoch, (_, prefix) in CHAPTERS.items():
            src, _ = source(epoch)
            if src == BASE:
                continue
            items = read(src / rel)
            if items[:baseline] != merged[:baseline]:
                raise ValueError(f'Stale database, rebuild {src}')
            for record in items[baseline:]:
                key = record['id']
                if not key.startswith(prefix):
                    raise ValueError(f"Unexpected {kind} ID {key}")
                if key in seen:
                    raise ValueError(f'Duplicate {kind} ID {key}')
                seen.add(key)
                merged.append(record)
        print(kind, len(merged))
        write(out / rel, merged)


def stage_files(out):
    meta = {c['id']: c for c in read(BASE / 'chapters.json')}
    art = out / 'art'
    films = out / 'films'
    art.mkdir()
    films.mkdir()
    (out / 'audio').symlink_to(BASE / 'audio', target_is_directory=True)
    (out / 'ads.json').symlink_to(BASE / 'ads.json')
    # Non-story assets include menu portraits, props, the onboarding board
    # and additional native sprites used by the first Rome episode.
    for item in (BASE / 'art').glob('*.webp'):
        (art / item.name).symlink_to(item)

    demo = read(BASE / 'demo.json')
    demo_file = BASE / 'rome/levels' / (demo['level'] + '.json')
    if read(demo_file)['id'] != demo['level']:
        raise ValueError(demo_file)
    write(out / 'demo.json', dict(demo, demoOnly=True))
    seen = {demo['level']}
    records = []
    for epoch, (_, prefix) in CHAPTERS.items():
        src, old = source(epoch)
        chapter = next(c for c in read(src / 'chapters.json') if c['id'] == old)
        records.append(dict(meta[epoch], cover=chapter['cover'], minAppVersion='5.0.0'))
        levels = out / epoch / 'levels'
        levels.mkdir(parents=True)
        if src != BASE:
            for item in (src / 'art').glob('*.webp'):
                # build.py links shared art straight back into Content.
                if item.is_symlink() and item.readlink().is_absolute() and item.readlink().parent == BASE / 'art':
                    continue
                (art / item.name).symlink_to(item)
        if not (art / ('scene_' + chapter['cover'] + '.webp')).is_file():
            raise FileNotFoundError(chapter['cover'])
        orders = set()
        for path in sorted((src / old / 'levels').glob('*.json')):
            lv = read(path)
            lid = lv['id']
            if (lv['epoch'] != old or not lid.startswith(prefix) or lid in seen
                    or lv['order'] in orders or lid != path.stem):
                raise ValueError(f'Invalid chapter, ID or order in {path}')
            orders.add(lv['order'])
            seen.add(lid)
            if old == epoch:
                (levels / path.name).symlink_to(path)
            else:
                write(levels / path.name, dict(lv, epoch=epoch))
            for suffix in ('.json', '.mp4'):
                clip = src / 'films' / (lid + suffix)
                if clip.is_file():
                    (films / clip.name).symlink_to(clip)
                elif suffix == '.json' and lid != 'rr_1':
                    raise FileNotFoundError(clip)
            for key, tag in [('scenes', 'scene_'), ('characters', 'char_')]:
                for identifier in lv[key]:
                    card = art / (tag + identifier + '.webp')
                    if not card.is_file():
                        raise FileNotFoundError(card)
        if not orders:
            raise ValueError(f'Empty chapter {epoch}')
        print(epoch, len(orders), 'levels')
    (out / 'rome/levels' / demo_file.name).symlink_to(demo_file)
    write(out / 'disabled.json', [lid for lid in read(BASE / 'disabled.json') if lid in seen])
    write(out / 'chapters.json', records)
    merge_db(out)
    print(len(seen)-1, 'story levels plus demo', demo['level'])


def stage(out=OUT):
    """Build a fresh isolated source tree. No changes to Content or existing packages."""
    out = Path(out).absolute()
    if out.exists() or out.is_symlink():
        raise FileExistsError(f'Use a fresh --out directory: {out}')
    out.parent.mkdir(parents=True, exist_ok=True)
    temp = Path(tempfile.mkdtemp(prefix='.chapters-', dir=out.parent))
    try:
        catalogs(temp)
        stage_files(temp)
        temp.rename(out)
    except BaseException:
        shutil.rmtree(temp)
        raise
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=OUT)
    print(stage(parser.parse_args().out))
