#!/usr/bin/env python3
"""Имена в русских текстах главы «Вьетнам» → кириллица (детерминированно, по словарю).

    python3 tools/batches/vietnam_ru_names.py            # показать, что осталось латиницей
    python3 tools/batches/vietnam_ru_names.py --write    # записать в Content/i18n/ru.json

Пачки vietnam_N.py пишут тексты с именами в оригинальной орфографии (так их видит перевод);
после любого перезапуска пачки этот скрипт надо прогнать снова. Строки `.source` не трогаем:
библиография остаётся в оригинале. Идемпотентен."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from vn_translit import syl

ROOT = Path(__file__).resolve().parents[2]
RU = ROOT / "Content/i18n/ru.json"

PLACES = """Thăng Long|Đại Việt|Gia Định|Nam Việt|Đại La|Hoa Lư|Hội An|Bạch Đằng|Cổ Loa|Nghệ An|Thanh Hóa|Đông Quan
Đà Nẵng|Phú Xuân|Giao Chỉ|Kỳ Hòa|Yên Tử|Yên Thế|Chi Lăng|Bình Than|Quảng Nam|Cầu Giấy|Trấn Ninh|Tây Đô|Chí Linh
Phiên An|Đường Lâm|Luy Lâu|Cửu Chân|Hoan Châu|Đồ Bàn|Hải Triều|Âu Lạc|Tam Điệp|Đống Đa|Hà Tiên|Hà Tĩnh|Thuận Hóa
Ba Đình|Hương Khê|Nhật Tảo|Cổ Pháp|Như Nguyệt|Rạch Gầm|Xoài Mút|Đại Cồ Việt|Thái Nguyên|Vạn Xuân|Hóa Châu|Giao Châu
Quảng Bình|Hàng Đào|Đồng Nai|Thị Nại|Gianh|Đa Bang|Đốn Sơn|Tiền Hải|Kim Sơn|Biên Hòa|Gò Công|Chi La|Bô Cô|Mỹ Lương
Lũng Nhai|Lam Sơn|Côn Sơn|Đông Bộ Đầu|Tây Kết|Tống Bình|Hải Ấp|Mỹ Tho|Côn Lôn|An Giang|Vĩnh Long|Tản Viên|An Khê
Tốt Động|Mê Linh|Phan Thiết|Phồn Xương|Quảng Yên|Thổ Lỗi|Địa Lý|Ma Linh|Bố Chính|Quảng Trị|Mã Yên|Xương Giang
Lạng Sơn|Ngọc Hồi|Côn Đảo|Long Biên|Ái Châu|Nhật Nam|Đông Đô|Đại Ngu|Hoành Sơn|Phong Châu|Văn Lang|Lĩnh Nam|Hải Vân
Hồng Châu|Tiền Châu|Thiên Nhẫn|La Sơn|Sầm Châu|Quốc Oai|Sơn Tây|Bắc Ninh|Bình Lệ Nguyên|Thiên Mạc|Hàm Tử
Chương Dương|Thổ Chu|Bắc Thành|Thừa Thiên|Hoàn Kiếm|Trường Dục|Nhật Lệ|Bình Định|Phượng Nhãn|Cao Bằng|Thuận An
Chúc Động|Vân Đồn|Dạ Trạch|Đại Nam|Trúc Lâm|Ngọa Vân|Sơn Trà|Phù Đổng|Diên Hồng|Đàng Ngoài|Đàng Trong|Lệ Chi Viên
Diên Hựu|Nhà Rồng|Võ Miếu|Văn Miếu|Quốc Tử Giám|Cần Vương|Đông Du|Lũy Thầy|Hậu Hồ|Dâm Đàm|Giáp Tuất|Ất Dậu
Liên Trì""".replace("\n", "|").split("|")

FIXED = {
    # устоявшиеся русские формы
    "Hà Nội": "Ханой", "Sài Gòn": "Сайгон", "Việt Nam": "Вьетнам", "Tây Sơn": "Тэйшон", "Quy Nhơn": "Куинён",
    "Huế": "Хюэ", "Hồ Chí Minh": "Хо Ши Мин", "Gia Long": "Зя Лонг",
    # Китай, монголы, Чампа, кхмеры — от оригинала, а не от вьетнамского чтения
    "Toa Đô": "Согету", "Thoát Hoan": "Тогон", "Ô Mã Nhi": "Омар", "Ngột Lương Hợp Thai": "Урянхадай",
    "Mã Viện": "Ма Юань", "Tôn Sĩ Nghị": "Сунь Шии", "Vương An Thạch": "Ван Аньши", "Vương Thông": "Ван Тун",
    "Mộc Thạnh": "Му Шэн", "Trương Phụ": "Чжан Фу", "Liễu Thăng": "Лю Шэн", "Mã Kỳ": "Ма Ци",
    "Lưu Vĩnh Phúc": "Лю Юнфу", "Quách Quỳ": "Го Куй", "Triệu Tiết": "Чжао Се", "Lộ Bác Đức": "Лу Бодэ",
    "Lục Giả": "Лу Цзя", "Lữ Gia": "Люй Цзя", "Tô Định": "Су Дин", "Lục Dận": "Лу Инь",
    "Hầu Nhân Bảo": "Хоу Жэньбао", "Lưu Hoằng Tháo": "Лю Хунцао", "Phàn Tiếp": "Фань Цзе",
    "Dương Tư Húc": "Ян Сысюй", "Cao Chính Bình": "Гао Чжэнпин", "Độc Cô Tổn": "Дугу Сунь",
    "Trần Bá Tiên": "Чэнь Басянь", "Dương Bộc": "Ян Пу", "Lý Giác": "Ли Цзюэ", "Gia Khánh": "Цзяцин",
    "Ung Châu": "Юнчжоу", "Khâm Châu": "Циньчжоу", "Liêm Châu": "Ляньчжоу",
    "Vijaya": "Виджая", "Panduranga": "Пандуранга", "Prey Nokor": "Прей-Нокор", "Kas Krobei": "Кас-Кробей",
    # французы и прочие европейцы
    "Garnier": "Гарнье", "Francis Garnier": "Франсис Гарнье", "Dupré": "Дюпре", "Paul Philastre": "Поль Филастр",
    "Philastre": "Филастр", "Rigault de Genouilly": "Риго де Женуйи", "Doumer": "Думер", "Paul Doumer": "Поль Думер",
    "Amiral Latouche-Tréville": "Амираль Латуш-Тревиль", "Bonard": "Бонар", "Charner": "Шарне",
    "Léonard Charner": "Леонар Шарне", "Darles": "Дарль", "de Courcy": "де Курси", "De Courcy": "Де Курси",
    "Jean Dupuis": "Жан Дюпюи", "Dupuis": "Дюпюи", "Gallieni": "Галлиени", "Joseph Gallieni": "Жозеф Галлиени",
    "Gauthier": "Готье", "de La Grandière": "де Ла Грандьер", "Lapierre": "Лапьер",
    "Joseph Marchand": "Жозеф Маршан", "Marchand": "Маршан", "Montmorin": "Монморен", "Rivière": "Ривьер",
    "Henri Rivière": "Анри Ривьер", "capitaine de vaisseau Henri Rivière": "капитан первого ранга Анри Ривьер",
    "Espérance": "Эсперанс", "Pigneau": "Пиньо", "Pigneau de Béhaine": "Пиньо де Беэн",
    "Pierre Pigneau de Béhaine": "Пьер Пиньо де Беэн", "Gloire": "Глуар", "Victorieuse": "Викторьёз",
    "Daydé et Pillé": "«Дайде и Пийе»", "Brissaud": "Бриссо", "Joffre": "Жоффр", "Gosselin": "Госслен",
    "Carlos Palanca": "Карлос Паланка", "Diego de Jumilla": "Диего де Хумилья", "Noël": "Ноэль",
    "Harmand": "Арман", "Patenôtre": "Патенотр", "Chargeurs Réunis": "«Шаржёр Реюни»", "Tourane": "Туран",
    "Poulo Condore": "Пуло-Кондор", "Chesnay": "Шене", "Alexandre de Rhodes": "Александр де Род",
    "de Rhodes": "де Род", "Francisco de Pina": "Франсишку де Пина", "de Pina": "де Пина",
    "Louis XVI": "Людовик XVI",
    # термины и названия
    "chữ Nôm": "тьы-ном", "Nôm": "ном", "chữ quốc ngữ": "куок-нгы", "quốc ngữ": "куок-нгы", "lục bát": "лукбат",
    "song thất lục bát": "шонг-тхат-лукбат", "bánh chưng": "бань-тьынг", "Bánh chưng": "Бань-тьынг",
    "bánh dày": "бань-зэй", "bánh tét": "бань-тет", "mẫu": "мау", "đồng bào": "донг-бао",
    "tổng đốc": "тонгдок", "tuần phủ": "туанфу", "sứ quân": "шыкуан", "vua Lê": "вуа Ле",
    "chúa Trịnh": "тюа Чинь", "Thái thượng hoàng": "тхай-тхыонг-хоанг", "Quốc phó": "куок-фо",
    "Cù thị": "Ку", "Cù lao Phố": "Кулаофо", "Bình An vương": "Бинь-ан-выонг", "ngu": "нгу",
    "Gia Định Thành": "Зядинь-тхань", "Lạc Việt": "лаквьеты", "Âu Việt": "аувьеты",
    "Đại Việt sử ký toàn thư": "Дайвьет шы ки тоан тхы", "Bình Ngô đại cáo": "Бинь Нго дай као",
    "Chinh phụ ngâm": "Тинь фу нгам", "Lam Sơn thực lục": "Лам Шон тхык лук",
    "Nam Ông mộng lục": "Нам онг монг лук", "Hoàng Lê nhất thống chí": "Хоанг Ле нят тхонг ти",
    "Quốc triều hình luật": "Куок чьеу хинь луат", "Hoàng Việt luật lệ": "Хоанг Вьет луат ле",
    "Thiền uyển tập anh": "Тхьен уен тап ань", "Ai tư vãn": "Ай ты ван", "Cảm hoài": "Кам хоай",
    "Hoành Sơn nhất đái": "Хоань Шон нят дай", "vạn đại dung thân": "ван дай зунг тхан",
    "Việt Nam Quang Phục Hội": "Вьетнам Куанг Фук Хой", "La Sơn phu tử": "Ла Шон фу ты",
    "Lĩnh Nam chích quái": "Линь Нам тить куай", "Truyện Kiều": "Чуен Кьеу",
}
KEEP = {"Dictionarium Annamiticum Lusitanum et Latinum"}

L = r"[A-Za-zÀ-ɏḀ-ỿ]"
WORD = rf"{L}(?:{L}|['’\-])*"
RUN = re.compile(rf"{WORD}(?:[  ]+{WORD})*")
ROMAN = re.compile(r"[IVXLCDM]+")

DICT = dict(FIXED)
for p in PLACES:
    DICT.setdefault(p, "".join(syl(w) for w in p.split()).capitalize())
MAXN = max(len(k.split()) for k in DICT | {k: 1 for k in KEEP})
LEFT = set()

def one(tok):
    if ROMAN.fullmatch(tok):
        return tok
    try:
        r = "-".join(syl(p) for p in tok.split("-"))
    except ValueError:
        LEFT.add(tok)
        return tok
    return r.capitalize() if tok[0].isupper() else r

def convert_run(run):
    toks = re.split(r"[  ]+", run)
    out, i = [], 0
    while i < len(toks):
        for n in range(min(MAXN, len(toks) - i), 0, -1):
            ph = " ".join(toks[i:i + n])
            if ph in KEEP:
                out.append(ph); i += n; break
            if ph in DICT:
                out.append(DICT[ph]); i += n; break
        else:
            out.append(one(toks[i])); i += 1
    return " ".join(out)

def plain(run):
    return " ".join(one(t) for t in re.split(r"[ \u00a0]+", run))

def convert(text):
    def rep(m):
        # «(по-вьетнамски Vương An Thạch)» — здесь нужно именно вьетнамское чтение
        if text[:m.start()].rstrip().endswith("по-вьетнамски"):
            return plain(m.group())
        return convert_run(m.group())
    out = RUN.sub(rep, text)
    # в исходнике китайские имена уже пояснены в скобках: «Tôn Sĩ Nghị (Сунь Шии)» → без повтора
    out = re.sub(r"((?:[А-ЯЁ][а-яё]+ ?){1,3}) \((\1[а-яё]{0,2})\)", r"\2", out)
    return out.replace("Согету (Сугэту)", "Согету")

def is_vn(k):
    return ("_vn" in k or "vietnam" in k) and not k.endswith(".source")

if __name__ == "__main__":
    ru = json.loads(RU.read_text(encoding="utf-8"))
    changed = 0
    for k in ru:
        if is_vn(k):
            new = convert(ru[k])
            if new != ru[k]:
                changed += 1
                ru[k] = new
    print(f"строк изменено: {changed}; не разобрано: {sorted(LEFT)}")
    if "--write" in sys.argv:
        RU.write_text(json.dumps(ru, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
        print("записано")
