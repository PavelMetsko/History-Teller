"""Validate the Rome preview against the same per-level file lists used by ContentSync."""
import hashlib
import json
from pathlib import Path
import sys

def verify(folder):
    manifest = json.loads((folder / 'manifest.json').read_text())
    chapter = 'rome_redesign'
    levels = next(c['levels'] for c in manifest['chapters'] if c['id'] == chapter)
    assert levels == [f'rr_{i+1}' for i in range(len(levels))]
    index = set(manifest['chapterIndex'][chapter])
    assert index == {f'content/levels/{level}.json' for level in levels}
    files = manifest['files']
    covers = [files[path]["h"] for path in manifest["chapterCovers"][chapter]]
    assert len(covers)==len(levels) and all(a!=b for a,b in zip(covers,covers[1:])), "Duplicate adjacent cover"
    def fetch(key):
        ref = files[key]
        payload = (folder / 'f' / ref['h']).read_bytes()
        assert len(payload) == ref['s'] and hashlib.sha256(payload).hexdigest() == ref['h'], key
        return payload
    def size(keys):
        return sum({files[k]['h']:files[k]['s'] for k in keys}.values())
    translations = {lang: json.loads(Path(f'Content/i18n/{lang}.json').read_text())
                    for lang in ('ru', 'en')}
    packed = json.loads(fetch('content/index/rome_redesign.json'))
    assert set(packed) == index
    for key in index:
        assert packed[key].encode() == fetch(key), key
    films = []
    for level in levels:
        spec = json.loads(fetch(f'content/levels/{level}.json'))
        assert spec['id'] == level
        paths = set(manifest['levelFiles'][level])
        timeline = f'films/{level}.json'
        movie = f'films/{level}.mp4'
        if int(level[3:]) >= 101:
            for lang, catalog in translations.items():
                prefix = f'level.{level}.'
                fields = ['title', 'goal', 'intro', 'epilogue', 'hint', 'fact', 'source']
                for i in range(len(spec['solution'])):
                    fields.extend(f'{name}{i}' for name in ('place', 'move', 'prompt'))
                for field in fields:
                    assert catalog.get(prefix + field, '').strip(), (lang, level, field)
                for actor in spec['characters']:
                    assert catalog.get('char.' + actor, '').strip(), (lang, actor)
                subtitles = {k for k, v in catalog.items() if k.startswith(prefix + 'shot') and v.strip()}
                expected = {prefix + 'shot' + str(i) for i in range(6)} if movie in paths else set()
                assert subtitles == expected, (lang, level, subtitles ^ expected)
        if movie in paths:
            films.append(level)
            assert movie not in manifest['core']
            assert movie not in index
        if (Path('Content') / timeline).exists():
            assert timeline in paths
            for frames in json.loads(fetch(timeline)).values():
                for frame in frames:
                    for pose in frame[0]:
                        assert f'art/{pose[0]}.webp' in paths, (level, pose[0])
        for path in paths:
            fetch(path)
    print(len(levels), 'levels, films:', *films)
    print('Index bytes:', size(index), 'unique chapter bytes:', size(manifest['chapterFiles'][chapter]))
    print('Unique bytes for last 15 levels:', size({p for i in levels[-15:] for p in manifest['levelFiles'][i]}))

if __name__ == '__main__':
    verify(Path(sys.argv[1] if len(sys.argv)>1 else 'dist/rr-preview'))
