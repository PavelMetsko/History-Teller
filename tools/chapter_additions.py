"""Insert stories after an existing episode, without changing its ID or act."""
from collections import defaultdict


def insert_stories(original, path, parse, country):
    pending = defaultdict(list)
    used = {s['key'] for s in original}
    rows = [line.strip() for line in path.read_text().splitlines() if line.strip()]
    if len(rows) % 4:
        raise ValueError(f'{path}: incomplete four-line story')
    for offset in range(0, len(rows), 4):
        chunk = rows[offset:offset+4]
        header, rest = chunk[0].split('|', 1)
        key, anchor = header.split('@')
        if not key.isdecimal() or int(key) < 1001 or str(int(key)) != key or key in used:
            raise ValueError(f'{path}: invalid or duplicate ID {key}')
        if anchor not in used or int(anchor) >= 1001:
            raise ValueError(f'{path}: invalid base episode {anchor}')
        chunk[0] = key + '|' + rest
        try:
            s = stage_addition(country, parse(chunk))
            for lang, copy in s['copy'].items():
                assert len(copy['intro']) <= 215 and max(map(len, s['captions'][lang])) <= 79, lang
                assert all(copy[f] for f in ('title','intro','goal','source','epilogue','fact')), lang
            assert int(s['year']) <= 1913
        except Exception as exc:
            raise ValueError(f'{path}: {header}: {exc}') from exc
        used.add(key)
        pending[anchor].append(s)

    previous = None
    for base in original:
        for s in [base, *pending[base['key']]]:
            s['act'] = base['act']
            if s['year'] != '?':
                if previous and int(s['year']) < int(previous['year']):
                    raise ValueError(f"{path}: date inversion {previous['key']} → {s['key']}")
                previous = s
            yield s


def stage_addition(country, s):
    """Use chapter-local art. The legacy casting tables apply only to old IDs."""
    n = int(s['key'])
    costumes, sets, shots = {}, {}, {}
    quiet = set()
    if country == 'russia':
        quiet = {1001,1003,1006,1007,1008,1009,1010,1011,1012}
        if n <= 1007:
            costumes = {5:480,13:481,56:482,40:483}
            sets = {7:360,8:361,35:362}
            if n==1006: sets = {35:362}
        elif n <= 1010:
            costumes = {40:484,45:485,47:486}
            sets = {35:363,19:364,8:365,24:417}
        else:
            costumes = {109:487,56:488}
            sets = {34:366,40:367,3:368,73:419}
    elif country == 'england':
        costumes = {110:489,89:490,80:491,77:492,94:493,79:494}
        sets = {23:369,34:370,46:371,25:372,2:373,33:374}
        quiet = {1004,1005,1006,1007,1010}
    elif country == 'france':
        quiet = {1001,1003,1004,1006,1007,1008,1011,1012}
        if n <= 1006:
            costumes = {92:496,93:497,96:498,91:499}
            sets = {51:378,1:379,70:380,50:381,68:382,69:383,67:384}
            if n==1001:costumes[96]=511
        else:
            costumes = {78:500,89:501,92:502,71:503,97:510}
            sets = {51:387,73:388,4:389,68:390,50:391,69:392,67:393,70:394,0:420}
    elif country == 'usa':
        quiet = {1001,1002,1003,1004,1005,1006,1007,1008,1009}
        if n==1003:costumes={71:504}
        if 1005<=n<=1007:costumes={59:505,88:506,77:507}
        if n==1008:costumes={77:508}
        if n==1009:costumes={79:509}
        shots = {
            1002:{0:398,1:396,2:397}, 1003:{0:403,1:404},
            1005:{0:401,1:422,2:400}, 1006:{0:402,1:401},
            1007:{1:401,2:399}, 1008:{0:407,1:405},
            1009:{0:406,1:409}, 1010:{0:410,1:411,2:412}
        }.get(n,{})
    elif country == 'italy':
        quiet = {1003,1005}
        if n==1004: costumes={102:495}
        shots = {1002:{0:375},1004:{0:377},1006:{0:376},1007:{1:414,2:415}}.get(n,{})
    elif country == 'poland':
        costumes = {42:240,90:248,95:252}
    else:
        raise ValueError(country)
    s['cast'] = [costumes.get(c,c) for c in s['cast']]
    s['bg'] = [shots.get(i,sets.get(b,b)) for i,b in enumerate(s['bg'])]
    assert len(set(s['cast']))==len(s['cast']) and len(set(s['bg']))==4,n
    if n in quiet:
        s.update(voice='sigh',music=country+'_tension')
    return s
