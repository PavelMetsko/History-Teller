"""Вьетнамский слог → русская практическая транскрипция (по Мхитаряну, с принятыми упрощениями).
syl('Nguyễn') -> 'нгуен'. person('Trần Hưng Đạo') -> 'Чан Хынг Дао'. place('Thăng Long') -> 'Тханглонг'."""
import unicodedata, re

def strip_tone(s):
    """Снять тоны, оставить качество гласной (ă â ê ô ơ ư đ)."""
    out = []
    for ch in unicodedata.normalize("NFD", s.lower()):
        if ch in "̣̀́̃̉":
            continue
        out.append(ch)
    return unicodedata.normalize("NFC", "".join(out))

ONSETS = ["ngh", "ng", "nh", "gh", "gi", "kh", "ph", "qu", "th", "tr", "ch",
          "b", "c", "d", "đ", "g", "h", "k", "l", "m", "n", "p", "r", "s", "t", "v", "x"]
ON = {"ngh": "нг", "ng": "нг", "nh": "нь", "gh": "г", "gi": "з", "kh": "кх", "ph": "ф", "qu": "ку",
      "th": "тх", "tr": "ч", "ch": "ч", "b": "б", "c": "к", "d": "з", "đ": "д", "g": "г", "h": "х",
      "k": "к", "l": "л", "m": "м", "n": "н", "p": "п", "r": "р", "s": "ш", "t": "т", "v": "в", "x": "с", "": ""}
CODAS = ["ng", "nh", "ch", "c", "m", "n", "p", "t"]
CO = {"ng": "нг", "nh": "нь", "ch": "ть", "c": "к", "m": "м", "n": "н", "p": "п", "t": "т", "": ""}
# ядро слога (без тонов) → русский; порядок не важен, ищем точное совпадение
NUC = {
    "a": "а", "ă": "а", "â": "а", "e": "е", "ê": "е", "i": "и", "y": "и", "o": "о", "ô": "о", "ơ": "о",
    "u": "у", "ư": "ы",
    "ai": "ай", "ao": "ао", "au": "ау", "ay": "ай", "âu": "ау", "ây": "эй", "eo": "ео", "êu": "еу",
    "ia": "иа", "iu": "иу", "iê": "ье", "yê": "ье", "iêu": "ьеу", "yêu": "ьеу",
    "oa": "оа", "oă": "оа", "oe": "оэ", "oi": "ой", "ôi": "ой", "ơi": "ой", "oai": "оай", "oay": "оай",
    "ua": "уа", "uâ": "уа", "uă": "уа", "uê": "уэ", "ui": "уй", "uô": "уо", "uơ": "уо", "uôi": "уой",
    "uy": "уи", "uyê": "уе", "uya": "уя", "uây": "уэй", "uai": "уай", "uay": "уай", "uyu": "уиу",
    "ưa": "ыа", "ưi": "ый", "ươ": "ыо", "ươi": "ыой", "ưu": "ыу", "ươu": "ыоу", "oo": "о", "uo": "уо",
}
SOFT_U = {"h", "d", "l", "th", "kh", "x", "nh", "s"}   # после них uy/uyê/uê → ю

def syl(s):
    t = strip_tone(s)
    on = next((o for o in ONSETS if t.startswith(o)), "")
    rest = t[len(on):]
    if on == "gi" and not rest:            # gì
        return "зи"
    if on == "gi" and rest and rest[0] in "êe" and False:
        pass
    if on == "qu":
        rest = rest                         # u уже в ON
    co = next((c for c in CODAS if rest.endswith(c) and len(rest) > len(c)), "")
    nuc = rest[:len(rest) - len(co)] if co else rest
    if on == "g" and nuc.startswith("i") and len(nuc) > 1:   # giêng: g+iê
        on, nuc = "gi", nuc[1:] if nuc[1:] in NUC else nuc
    if nuc not in NUC:
        raise ValueError(f"слог {s!r}: ядро {nuc!r}")
    v = NUC[nuc]
    o = ON[on]
    if on in SOFT_U and nuc in ("uy", "uyê", "uê", "uya"):
        v = "ю" + v[1:]
    if on == "qu":
        o = "к"
        v = {"a": "уа", "ă": "уа", "â": "уа", "y": "уи", "i": "уи", "ê": "уэ", "e": "уэ", "ô": "уо", "o": "уо",
             "ơ": "уо", "ai": "уай", "ay": "уай", "ây": "уэй", "yê": "уе", "ya": "уя", "ao": "уао",
             "oa": "уа", "ang": "уанг"}.get(nuc) or ("у" + v)
    if on == "gi":                          # з + йотированная
        v = {"а": "я", "о": "ё", "у": "ю", "е": "е", "ы": "ы"}.get(v[0], v[0]) + v[1:]
        if nuc in ("a", "ă", "â", "ao", "ai", "ay", "au"):
            v = "я" + NUC[nuc][1:]
    if on == "nh":                          # нь + гласная → йотированная
        m = {"а": "я", "у": "ю", "и": "и", "е": "ье", "о": "ьо", "ы": "ьы", "э": "ьэ"}
        first = v[0]
        o = "н"
        v = m.get(first, first) + v[1:]
        if v.startswith("ьье"):
            v = v[1:]
    if on == "ch":                          # ть + гласная → т + йотированная (Châu → Тяу)
        o = "т"
        v = {"а": "я", "у": "ю", "о": "ё", "ы": "ьы"}.get(v[0], v[0]) + v[1:]
    if v.startswith("ь") and not o:         # yên → йен
        v = "й" + v[1:]
    if not o and v.startswith("е"):
        v = "э" + v[1:]
    return o + v + CO[co]

W = re.compile(r"[A-Za-zÀ-ɏḀ-ỿ]+")

def person(p):
    return W.sub(lambda m: syl(m.group()).capitalize(), p)

def place(p):
    return "".join(syl(w) for w in W.findall(p)).capitalize()

if __name__ == "__main__":
    for t, want in [("Trần Hưng Đạo", "Чан Хынг Дао"), ("Nguyễn Huệ", "Нгуен Хюэ"), ("Lê Lợi", "Ле Лой"),
                    ("Hồ Quý Ly", "Хо Куи Ли"), ("Tự Đức", "Ты Дык"), ("Gia Long", "Зя Лонг"),
                    ("Minh Mạng", "Минь Манг"), ("Nguyễn Ánh", "Нгуен Ань"), ("Quang Trung", "Куанг Чунг"),
                    ("Lý Thường Kiệt", "Ли Тхыонг Кьет"), ("Phan Bội Châu", "Фан Бой Тяу"),
                    ("Trưng Trắc", "Чынг Чак"), ("Triệu Đà", "Чьеу Да"), ("Ngô Quyền", "Нго Куен"),
                    ("Nguyễn Trãi", "Нгуен Чай"), ("Yên Thế", "Йен Тхе"), ("Như Nguyệt", "Ньы Нгует"),
                    ("Nhân Tông", "Нян Тонг"), ("Giản Định", "Зян Динь"), ("Duy Tân", "Зюи Тан"),
                    ("Huyền Trân", "Хюен Чан"), ("Thủy Tinh", "Тхюи Тинь"), ("Lê Văn Duyệt", "Ле Ван Зюет"),
                    ("Tôn Thất Thuyết", "Тон Тхат Тхюет"), ("Nghệ An", "Нге Ан"), ("Bạch Đằng", "Бать Данг")]:
        got = person(t)
        print("ok " if got == want else "!! ", t, "→", got, "" if got == want else f"(ждали {want})")
