"""Validate the actual staged bundle, including the opening levels and their solutions."""
import json
from pathlib import Path
import sys
import simulate
from publish_content import CONTENT, ROOT, POSES, load_levels, sha256

def check(bundle):
    m = json.loads((bundle / 'manifest.json').read_text())
    levels = {x['id']: x for x in load_levels()}
    ids = [i for c in m['chapters'] for i in c['levels']]
    assert set(ids) == set(levels) == set(m['levelFiles'])
    assert m['ads'] == json.loads((CONTENT/'ads.json').read_text())
    def file(key):
        ref = m['files'][key]
        path = bundle / 'f' / ref['h']
        assert path.stat().st_size == ref['s'], key
        return path
    for p in (CONTENT/'i18n').glob('*.json'):
        key = 'content/i18n/' + p.name
        assert key in m['core'] and sha256(file(key)) == sha256(p), key
    for p in (CONTENT/'theatre').glob('*.webp'):
        assert sha256(file('art/' + p.name)) == sha256(p), p
    for actor in m['paperActors']:
        for pose in POSES:
            assert f'art/char_{actor}_{pose}.webp' not in m['files']
    for group in [m['core'], *m['levelFiles'].values(), *m['chapterFiles'].values()]:
        assert set(group) <= m['files'].keys()
    opening = next(c['levels'][:5] for c in m['chapters'] if c['id']=='rome')
    chars, scenes, rules = simulate.load_content(CONTENT / 'rome')
    for lid in [m['demo'], *opening]:
        l = json.loads(file('content/levels/'+lid+'.json').read_text())
        for prefix, keys in [('char_',l['characters']), ('scene_',l['scenes']+[l['cover']])]:
            for key in keys:
                name = prefix+key+'.webp'
                assert (CONTENT/'theatre'/name).exists() and 'art/'+name in m['levelFiles'][lid], name
        panels = [(p['scene'],p['characters']) for p in l['solution']]
        state = simulate.simulate(panels, simulate.initial_world(l), scenes, rules, chars)
        assert simulate.goal_met(l['goal'], state), lid
        print(lid, 'OK')
    print(len(levels), 'episodes,',len(m['paperActors']),'puppets')
if __name__ == '__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'dist/theatre')
