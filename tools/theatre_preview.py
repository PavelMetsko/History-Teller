"""Rebuild the offline Russian playtest from the staged, content-addressed bundle."""
import json, base64
from pathlib import Path
root = Path(__file__).resolve().parents[1]
src = root / 'prototype'
bundle = root / 'dist/theatre'
m = json.loads((bundle/'manifest.json').read_text())
def data(key):
    return (bundle / 'f' / m['files'][key]['h']).read_bytes()
def read(key):
    return json.loads(data('content/' + key + '.json'))
levels = [read('levels/'+x) for x in next(c['levels'][:5] for c in m['chapters'] if c['id']=='rome')]
def subset(key):
    ids = {x for l in levels for x in l[key]}
    return [x for x in read(key) if x['id'] in ids]
scenes = subset('scenes')
rules = [r for r in read('rules') if any(set(r['trigger'].get('sceneTags',[])) <= set(s['tags']) for s in scenes)]
art = {key[4:-5]:'data:image/webp;base64,'+base64.b64encode(data(key)).decode()
       for l in levels for key in m['levelFiles'][l['id']] if key.startswith('art/')}
ru = read('i18n/ru')
for l in levels:
    for field in ('goal','title','fact','hint'):
        l['text_'+field] = ru['level.'+l['id']+'.'+field]
payload = dict(levels=levels,characters=subset('characters'),scenes=scenes,rules=rules,art=art,bonus=m['checkpointXP'])
js = (src/'engine.js').read_text()+'\nconst game='+json.dumps(payload,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';'
out = (src/'theatre.template.html').read_text().replace('/*ENGINE*/',js)
(bundle/'HistoryTeller.html').write_text(out)
