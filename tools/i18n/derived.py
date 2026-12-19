"""Rebuild templated UI lines from translated puzzle cards, in dependency order."""
import re
from itertools import permutations

# Frame instruction, Roman panel instruction, Roman wrong-scene feedback.
_TEMPLATES = {
    'en': ('Move to frame {}', 'Move {} to panel {}. Hold and drag.', 'Wrong scene. Look for {}.'),
    'vi': ('Kéo tới khung {}', 'Nhấn giữ và kéo “{}” vào khung {}.', 'Sai cảnh rồi. Hãy tìm “{}”.'),
    'de': ('In Bild {} ziehen', 'Halte „{}“ gedrückt und ziehe die Szene in Bild {}.', 'Falsche Szene. Suche nach „{}“.'),
    'es': ('Arrastra a la viñeta {}', 'Mantén pulsada la escena «{}» y arrástrala a la viñeta {}.', 'Escena incorrecta. Busca «{}».'),
    'fr': ('Glisse vers la case {}', 'Maintiens le doigt sur « {} » et fais glisser la scène dans la case {}.', 'Mauvaise scène. Cherche « {} ».'),
    'it': ('Trascina nella vignetta {}', 'Tieni premuta la scena «{}» e trascinala nella vignetta {}.', 'Scena sbagliata. Cerca «{}».'),
    'nl': ('Sleep naar vak {}', 'Houd ‘{}’ ingedrukt en sleep de scène naar vak {}.', 'Verkeerde scène. Zoek naar ‘{}’.'),
    'pl': ('Przeciągnij do kadru {}', 'Przytrzymaj scenę „{}” i przeciągnij ją do kadru {}.', 'Zła scena. Poszukaj „{}”.'),
    'pt': ('Arraste para o quadro {}', 'Pressione a cena “{}” e arraste para o quadro {}.', 'Cena errada. Procure “{}”.'),
}


def render(key, values, lang):
    """values is the ordered list of translations of this key's dependencies."""
    field = key.rsplit('.', 1)[-1]
    if field == 'hint':
        return ' '.join(values)
    if field.startswith('cast'):
        line = values[0] + ' — ' + ', '.join(values[1:])
        return line if lang != 'en' and line.endswith(('.', '!', '?', '…')) else line + '.'
    move, panel, wrong = _TEMPLATES[lang]
    if field.startswith('move'):
        number = int(field[-1]) + 1
        return panel.format(values[0], number) if values else move.format(number)
    if field.startswith('place'):
        return wrong.format(values[0]) if len(values) == 1 else ' '.join(values)
    return values[0]


def dependencies(en: dict) -> dict:
    """Return only exact English round trips. Custom lines remain translator input."""
    result = {}
    # Rome uses chapter-wide sprite numbers and a few non-numeric actor IDs.
    # Group by episode, otherwise a name such as "Guard" could resolve to
    # another episode's card with a different localized label.
    roman_actors = {}
    for key in en:
        match = re.fullmatch(r'char\.(rr_k\d+)_c\w+', key)
        if match:
            roman_actors.setdefault(match[1], []).append(key)

    def add(key, *parts):
        if key in en and all(p in en for p in parts):
            if en[key] == render(key, [en[p] for p in parts], 'en'):
                result[key] = list(parts)
                return True
        return False

    for key in en:
        m = re.fullmatch(r'level\.([a-z]+_([0-9]+(?:x[0-9]+)?))\.title', key)
        if not m:
            continue
        lid, number = m.groups()
        level = 'level.' + lid + '.'
        roman = lid.startswith('rr_')
        base = 'rr_k' + number if roman else lid
        actors = roman_actors.get(base, []) if roman else [
            'char.' + base + '_c' + str(j) for j in range(5)
            if 'char.' + base + '_c' + str(j) in en
        ]
        for i in '0123':
            scene = 'scene.' + base + '_s' + i
            add(scene + '.action', scene)
            if i == '3':
                continue
            if roman:
                add(level+'place'+i, scene)
                add(level+'move'+i, scene)
            else:
                prompt = level+'prompt'+i
                add(scene+'.partial', prompt)
                add(level+'place'+i, 'scene.'+base+'_s3.partial', prompt)
                add(level+'move'+i)
            for size in range(1, len(actors)+1):
                if any(add(level+'cast'+i, scene, *team) for team in permutations(actors, size)):
                    break
        add(level+'hint', *(level+'cast'+i for i in '012'))

    for key in en:
        match = re.fullmatch(r'event\.([a-z]+_k?\d+(?:x\d+)?)_alt([0-3])_\d+', key)
        if match:
            base, i = match.groups()
            if base.startswith('rr_k') and add(key, 'level.rr_'+base[4:]+'.cast'+i):
                continue
            if not add(key, 'scene.'+base+'_s'+i+'.partial'):
                add(key, 'ui.story.wait')
    return result
