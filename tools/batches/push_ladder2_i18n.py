"""Тексты плотной лестницы пушей (4.0.3): ui.push.noon / cliff / miss — в каталоги Content/i18n
и во встроенные таблицы L10n на iOS и Android (чтобы пуш не показал голый ключ до прихода каталога).
Существующие значения в каталогах не трогает. Запуск: python3 tools/batches/push_ladder2_i18n.py
Во всех строках один аргумент — название эпизода."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
T = {
    "ui.push.noon": {
        "ru": "Пара минут на историю? «%@» ждёт",
        "en": "Got a couple of minutes for history? “%@” is waiting",
        "es": "¿Un par de minutos para la historia? «%@» te espera",
        "de": "Ein paar Minuten für Geschichte? „%@“ wartet",
        "fr": "Deux minutes pour l'histoire ? « %@ » t'attend",
        "it": "Un paio di minuti per la storia? «%@» ti aspetta",
        "pt": "Uns minutinhos para a história? “%@” está esperando",
        "pl": "Parę minut na historię? „%@” czeka",
        "nl": "Een paar minuten voor geschiedenis? ‘%@’ wacht",
        "vi": "Dành vài phút cho lịch sử nhé? “%@” đang chờ",
    },
    "ui.push.cliff": {
        "ru": "Чем всё закончилось? «%@» — узнай за пару минут",
        "en": "How did it end? “%@” — find out in a couple of minutes",
        "es": "¿Cómo terminó todo? «%@»: descúbrelo en un par de minutos",
        "de": "Wie ging es aus? „%@“ — finde es in ein paar Minuten heraus",
        "fr": "Comment tout s'est terminé ? « %@ » — découvre-le en deux minutes",
        "it": "Com'è andata a finire? «%@»: scoprilo in un paio di minuti",
        "pt": "Como tudo terminou? “%@” — descubra em poucos minutos",
        "pl": "Jak to się skończyło? „%@” — sprawdź w parę minut",
        "nl": "Hoe liep het af? ‘%@’ — ontdek het in een paar minuten",
        "vi": "Mọi chuyện kết thúc ra sao? “%@” — khám phá chỉ trong vài phút",
    },
    "ui.push.miss": {
        "ru": "Мы скучаем! «%@» ждёт продолжения",
        "en": "We miss you! “%@” is waiting to be continued",
        "es": "¡Te echamos de menos! «%@» espera su continuación",
        "de": "Wir vermissen dich! „%@“ wartet auf die Fortsetzung",
        "fr": "Tu nous manques ! « %@ » attend la suite",
        "it": "Ci manchi! «%@» aspetta il seguito",
        "pt": "Sentimos sua falta! “%@” espera a continuação",
        "pl": "Tęsknimy! „%@” czeka na ciąg dalszy",
        "nl": "We missen je! ‘%@’ wacht op het vervolg",
        "vi": "Chúng tôi nhớ bạn! “%@” đang chờ bạn chơi tiếp",
    },
}

if __name__ == "__main__":
    for f in sorted((ROOT / "Content/i18n").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8")); n = 0
        for k, v in T.items():
            if k not in d:
                d[k] = v[f.stem]; n += 1
        f.write_text(json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print(f.stem, "+", n)
    langs = ["ru", "en", "es", "de", "fr", "it", "pt", "pl", "nl", "vi"]
    sw = ROOT / "ios/Modules/GameContent/Sources/L10n.swift"; s = sw.read_text(encoding="utf-8")
    kt = ROOT / "android/app/src/main/kotlin/com/decima/historyteller/GameContent.kt"; k = kt.read_text(encoding="utf-8")
    for key, v in T.items():
        if f'"{key}"' not in s:
            block = f'        "{key}": [\n' + "".join(f'            "{l}": "{v[l]}",\n' for l in langs) + "        ],\n"
            s = re.sub(r'(        "ui\.push\.month": \[\n(?:.*\n)*?        \],\n)', lambda m: m.group(1) + block, s, count=1)
        if f'"{key}"' not in k:
            block = f'        "{key}" to mapOf(\n' + "".join(f'            "{l}" to "{v[l].replace("%@", "%s")}",\n' for l in langs) + "        ),\n"
            k = re.sub(r'(        "ui\.push\.month" to mapOf\(\n(?:.*\n)*?        \),\n)', lambda m: m.group(1) + block, k, count=1)
    sw.write_text(s, encoding="utf-8"); kt.write_text(k, encoding="utf-8")
