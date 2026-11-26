"""Тексты лестницы пушей (4.0.2): ui.push.chapter / owned / back / month во все каталоги Content/i18n.
Существующие значения не трогает (каталог — источник правды). Те же строки вшиты в L10n.builtin
на iOS и Android. Запуск: python3 tools/batches/push_ladder_i18n.py
Порядок аргументов в chapter/owned одинаков во всех языках: глава, пройдено, всего, следующий эпизод."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2] / "Content" / "i18n"

T = {
    "ui.push.chapter": {
        "ru": "«%@»: пройдено %d из %d. Дальше — «%@»",
        "en": "“%@”: %d of %d done. Next up: “%@”",
        "es": "«%@»: %d de %d completados. Sigue: «%@»",
        "de": "„%@“: %d von %d geschafft. Weiter mit: „%@“",
        "fr": "« %@ » : %d sur %d terminés. À suivre : « %@ »",
        "it": "«%@»: %d su %d completati. Prossimo: «%@»",
        "pt": "“%@”: %d de %d concluídos. A seguir: “%@”",
        "pl": "„%@”: ukończono %d z %d. Dalej: „%@”",
        "nl": "‘%@’: %d van %d voltooid. Hierna: ‘%@’",
        "vi": "“%@”: đã xong %d trên %d tập. Tiếp theo: “%@”",
    },
    "ui.push.owned": {
        "ru": "Твоя глава «%@» ждёт: пройдено %d из %d. Дальше — «%@»",
        "en": "Your chapter “%@” is waiting: %d of %d done. Next up: “%@”",
        "es": "Tu capítulo «%@» te espera: %d de %d completados. Sigue: «%@»",
        "de": "Dein Kapitel „%@“ wartet: %d von %d geschafft. Weiter mit: „%@“",
        "fr": "Ton chapitre « %@ » t'attend : %d sur %d terminés. À suivre : « %@ »",
        "it": "Il tuo capitolo «%@» ti aspetta: %d su %d completati. Prossimo: «%@»",
        "pt": "Seu capítulo “%@” está esperando: %d de %d concluídos. A seguir: “%@”",
        "pl": "Twój rozdział „%@” czeka: ukończono %d z %d. Dalej: „%@”",
        "nl": "Je hoofdstuk ‘%@’ wacht: %d van %d voltooid. Hierna: ‘%@’",
        "vi": "Chương “%@” của bạn đang chờ: đã xong %d trên %d tập. Tiếp theo: “%@”",
    },
    "ui.push.back": {
        "ru": "Один эпизод — пара минут. Продолжим? «%@»",
        "en": "One episode takes a couple of minutes. Shall we continue? “%@”",
        "es": "Un episodio son un par de minutos. ¿Seguimos? «%@»",
        "de": "Eine Episode dauert nur ein paar Minuten. Weiter geht's? „%@“",
        "fr": "Un épisode, c'est deux minutes. On continue ? « %@ »",
        "it": "Un episodio dura un paio di minuti. Continuiamo? «%@»",
        "pt": "Um episódio leva só uns minutos. Vamos continuar? “%@”",
        "pl": "Jeden epizod to parę minut. Gramy dalej? „%@”",
        "nl": "Eén aflevering duurt een paar minuten. Verder spelen? ‘%@’",
        "vi": "Mỗi tập chỉ mất vài phút. Chơi tiếp nhé? “%@”",
    },
    "ui.push.month": {
        "ru": "Давно не виделись! «%@» всё ещё ждёт — и подарок тоже 🎁",
        "en": "Long time no see! “%@” is still waiting — and so is your gift 🎁",
        "es": "¡Cuánto tiempo! «%@» sigue esperando, y tu regalo también 🎁",
        "de": "Lange nicht gesehen! „%@“ wartet noch — und dein Geschenk auch 🎁",
        "fr": "Ça faisait longtemps ! « %@ » t'attend toujours — ton cadeau aussi 🎁",
        "it": "Quanto tempo! «%@» ti aspetta ancora, e anche il tuo regalo 🎁",
        "pt": "Quanto tempo! “%@” ainda está esperando — e seu presente também 🎁",
        "pl": "Dawno cię nie było! „%@” wciąż czeka — i prezent też 🎁",
        "nl": "Lang niet gezien! ‘%@’ wacht nog steeds — en je cadeau ook 🎁",
        "vi": "Lâu rồi không gặp! “%@” vẫn đang chờ — và cả quà của bạn nữa 🎁",
    },
}

if __name__ == "__main__":
    for f in sorted(ROOT.glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        added = 0
        for k, by in T.items():
            if k not in d and f.stem in by:
                d[k] = by[f.stem]; added += 1
        if added:
            f.write_text(json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print(f.stem, "+%d" % added)
