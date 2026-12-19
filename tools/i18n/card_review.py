"""Find collisions on the board, excluding cards whose English labels also coincide."""
import argparse
from pathlib import Path
import json
from collections import defaultdict

def review(levels, en, localized):
    for level in levels:
        for field,prefix in [('characters','char.'),('scenes','scene.')]:
            seen=defaultdict(list)
            for item in level[field]:
                key=prefix+item
                seen[localized[key].strip().casefold()].append(key)
            for group in seen.values():
                if len({en[k].strip().casefold() for k in group})>1:
                    yield [level['id'],[(k,en[k],localized[k]) for k in group]]

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('folder',type=Path)
    a.add_argument('--source',type=Path,default=Path('dist/chapters-source'))
    a.add_argument('--lang',required=True)
    args=a.parse_args()
    levels=[json.loads(p.read_bytes()) for p in args.source.glob('*/levels/*.json')]
    en=json.loads((args.folder/'en.json').read_bytes())
    data=json.loads((args.folder/(args.lang+'.json')).read_bytes())
    for item in review(levels,en,data):
        print(json.dumps(item,ensure_ascii=False))
