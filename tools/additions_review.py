"""Combine the animated inserts from local country reports in one offline page."""
from pathlib import Path
import json
import re

tools = Path(__file__).resolve().parent
directory = tools.parent / 'docs/countries'
countries = dict(russia='Россия', england='Англия', france='Франция',
                 usa='США', poland='Польша', italy='Италия')
images, clips, articles = {}, {}, []
for name, label in countries.items():
    expected = {line.split('@')[0] for line in (tools / (name+'_redesign/additions.txt'))
                .read_text().splitlines() if re.match(r'^\d+@', line)}
    page = (directory / (name+'-review.html')).read_text()
    markup, js = page.split('<script>')
    before, rest = js.split('const pics=')
    payload, after = rest.split(';\n', 1)
    pics, scenes = map(json.loads, payload.split(', clips=', 1))

    def asset(i):
        return images.setdefault(pics[i], len(images))

    for row in re.findall(r'<article .*?</article>', markup, re.S):
        key = re.search(r'data-key="(\w+)"', row)[1]
        number = key.rsplit('_', 1)[1]
        if number not in expected:
            continue
        expected.remove(number)
        assert key not in clips and len(scenes[key]) == 3
        clips[key] = scenes[key]
        for shot in clips[key]:
            shot[0] = asset(shot[0])
            for poses, *_ in shot[1]:
                for pose in poses:
                    pose[0] = asset(pose[0])
        row = row.replace('<small>№', '<small>'+label+' · №', 1)
        articles.append(re.sub(r'id="n\d+"', 'id="'+key+'"', row, count=1))
    if expected:
        raise ValueError(f'Stale {name} report, missing {expected}')

def compact(value):
    return json.dumps(value, separators=(',', ':'))

head = markup.split('<body')[0]
head = re.sub('<title>.*?</title>', '<title>History Teller · Дополнения</title>', head)
nav = re.search(r'<nav>.*?</nav>', markup, re.S)[0]
nav = nav.replace('<option value="film">С роликами</option>', '')
nav = re.sub(r'id="count">\d+', f'id="count">{len(articles)}', nav)
after = after.replace("row.id!=='n'+word", "!row.querySelector('small').textContent.includes('№'+word+' ')")
output = head + f"""<body data-lang="ru"><small>HISTORY TELLER · {len(countries)} ГЛАВ</small>
<h1>Новые эпизоды</h1><p>Номера как в игре. Введите название страны или номер уровня.
Сначала попробуйте собрать историю по вступлению. Под решением можно проиграть три сцены.</p>
{nav}{''.join(articles)}<script>{before}const pics={compact(list(images))}, clips={compact(clips)};
{after}"""
(directory / 'additions-review.html').write_text(output)
print(len(clips), 'puzzles,', len(images), 'images')
