"""Flag episodes for human review, never modify the live chapter catalog."""
from pathlib import Path
import json
import re
root=Path(__file__).resolve().parents[1]
content=root/'Content'
def read(p):
    return json.loads(p.read_text(encoding='utf-8'))
# Dates in sources can be publication dates, so check only the episode itself.
dates=re.compile(r'(?<!\d)(191[4-9]|19[2-9]\d|20[0-2]\d)(?!\d)')
topics=re.compile(r'\b(?:геноцид\w*|нацизм\w*|нацист\w*|фашиз\w*|фашист\w*|холокост\w*|крым\w*|первая мировая|первой мировой|первую мировую|великая война|великой войны)\b',re.I)
ru=read(content/'i18n/ru.json')
rows=[]
total=0
for chapter in read(content/'chapters.json'):
    ch=chapter['id']
    for lv in sorted((read(p) for p in (content/ch/'levels').glob('*.json')),key=lambda item:item['order']):
        total+=1
        key='level.'+lv['id']+'.'
        body=' '.join(ru.get(key+suffix,'') for suffix in ('title','intro','goal','hint','fact'))
        years=sorted(set(dates.findall(body+' '+lv['id'])))
        words=sorted(set(t.lower() for t in topics.findall(body)))
        if years or words:
            rows.append(' | '.join((ch,lv['id'],ru[key+'title'],', '.join(years+words))))
out=root/'docs/history-review.md'
out.write_text(f"""# Эпизоды для редакторского разбора

Проверено {total} эпизодов из русского каталога. Отобрано {len(rows)} кандидатов.
Год может относиться к памятнику или поздней находке, а географическое название — к древности.
Проверить сюжет отдельно от упоминаний. Автоматический поиск не устанавливает даты событий
и не заменяет проверку остальных языков. Правила отбора описаны в [принципах кампании](history-scope.md).

Глава | ID | Название | Что проверить
--- | --- | --- | ---
"""+'\n'.join(rows)+'\n',encoding='utf-8')
print(total,len(rows))
