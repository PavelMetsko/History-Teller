"""Preserve Vietnamese names in translated History Teller strings.

Names are matched against the actual English source, never inferred from the
translation alone. A label that is entirely a name needs no translation. In
a sentence only a matching span is replaced, leaving the translated role intact.
"""
from functools import lru_cache
import re
import unicodedata

# Syllables extracted from Vietnamese cast and location cards. A run must
# contain a Vietnamese token, so English words like "An" are not names alone.
_PARTS = set("""An Anh Ba Cam Can Cao Chu Chung Cung Di Doanh Du Dung Duy Gia Hoa Hoan
Huy Kha Khu Kim Lai Lan Lang Linh Loa Loan Long Luy Ly Mai Minh Nga Nghi Nhi
Ninh Phan Quang Tam Thanh Thi Tinh Toa Trang Tri Trinh Trung Tu Vinh Quy
Tản Viên Nưa Điển Triệt Tống Đường Đại La Pháp Lư Đông Bộ Đầu Kết Yên Trúc Đồ
Bàn Triều Tây Đô Đốn Đa Bang Quan Lam Tốt Động Chi Lăng Hóa Hội Nôm Nai Khê
Nhơn Rạch Gầm Xoài Mút Điệp Tết Đống Ninh Phiên Liên Trì Kỳ Tảo Biên Giá
Quốc Cầu Giấy Đà Nẵng Sài Gòn Việt Nam Bình Phủ Hạ Hán Đằng Bạch
Bà Bá Bác Bình Bí Bô Bùi Bạt Bảo Bệ Bỉnh Bốc Bồng Bộ Bội Chiêu Chiểu Chân Châu
Chí Chích Chính Chấp Chất Chế Chỉnh Chử Cáp Cô Côn Công Cù Cơ Cường Cảnh Cảo Cẩn Cổ
Củ Của Cửu Cự Diệu Duyệt Duệ Dân Dư Dương Dận Dật Dụ Dục Giác Giám Gióng Giả Giản
Giảng Hiến Hiền Hiển Hiểu Hiệp Hoàn Hoàng Hoán Hoằng Huyền Huế Huệ Huỳnh Hài Hàm Hân Hãn Hòa
Hùng Húc Hưng Hưu Hạng Hạnh Hạo Hải Hầu Hồ Hồng Hổ Hợp Hữu Khiêm Khoát Khách Kháng Khánh
Khát Khôi Khúc Khải Khắc Kiến Kiều Kiểm Kiệt Kính Ký Kỳ Liên Liêu Liễn Liễu Luân Lâm Lâu
Lãm Lão Lê Lý Lĩnh Lưu Lương Lạc Lạng Lễ Lệnh Lịch Lỗ Lộ Lợi Lục Lữ Lựu Mân
Mã Mạc Mạng Mạnh Mậu Mộc Mỵ Mỹ Nghệ Nguyên Nguyễn Ngô Ngũ Ngập Ngọc Nhiếp Nhân Nhạc Nhất
Nhậm Nhật Nhị Nhữ Nương Phàn Pháp Phùng Phú Phúc Phương Phạm Phật Phụ Phục Phụng Quyền Quách Quát
Quân Quý Quốc Quỳ Sách Sát Sĩ Sơn Sư Sương Sảm Sở Thiêm Thiên Thiếp Thiếu Thiền Thiều Thiệu
Thoát Thoại Thuyết Thuần Thuận Thành Thái Thám Thánh Tháo Thân Thì Thích Thông Thúc Thăng Thường Thượng Thạnh
Thất Thần Thận Thắng Thế Thị Thịnh Thống Thủ Thủy Thứ Thừa Tiêm Tiên Tiêu Tiến Tiếp Tiết Tiễn
Toàn Toản Triệu Trà Tráng Trân Trãi Trì Trùng Trưng Trương Trường Trần Trắc Trị Trịnh Trọng Trứ Trừng
Trực Tuyên Tuấn Tuệ Tá Tán Tánh Tân Tô Tôn Tông Tùng Túc Tăng Tư Tường Tượng Tạc Tất
Tần Tắc Tịnh Tổn Tộ Tứ Từ Tử Tự Uẩn Viện Vân Võ Văn Vĩnh Vũ Vương Vạn Xuyên
Xuân Xí Xương thị Ánh Ân Âu Ích Ô Đinh Điểm Đoàn Đà Đào Đình Đô Đăng Đĩnh Đường
Đạm Đạo Đạt Đảm Đản Đặng Đế Để Định Đồng Đỗ Độ Độc Đức Ấp Ỷ""".split())
_VI = {s for s in _PARTS if not s.isascii()}
_NAME = re.compile(r'(?<!\w)(?:' + '|'.join(sorted(_PARTS, key=lambda x:(-len(x),x))) + r')(?!\w)')
_WORDS = re.compile(r'[^\W\d_]+')
_SPACE = ' '
_LANGS = 'de es fr it nl pl pt'.split()
# Titles on stand-alone cards whose model output sometimes loses the name entirely.
_TITLES = {
    'General': 'General|General|Général|Generale|Generaal|Generał|General',
    'King': 'König|Rey|Roi|Re|Koning|Król|Rei',
    'Emperor': 'Kaiser|Emperador|Empereur|Imperatore|Keizer|Cesarz|Imperador',
    'Empress': 'Kaiserin|Emperatriz|Impératrice|Imperatrice|Keizerin|Cesarzowa|Imperatriz',
    'Prince': 'Prinz|Príncipe|Prince|Principe|Prins|Książę|Príncipe',
    'Princess': 'Prinzessin|Princesa|Princesse|Principessa|Prinses|Księżniczka|Princesa',
    'Governor': 'Statthalter|Gobernador|Gouverneur|Governatore|Gouverneur|Gubernator|Governador',
    'Commander': 'Befehlshaber|Comandante|Commandant|Comandante|Bevelhebber|Dowódca|Comandante',
    'Admiral': 'Admiral|Almirante|Amiral|Ammiraglio|Admiraal|Admirał|Almirante',
    'Monk': 'Mönch|Monje|Moine|Monaco|Monnik|Mnich|Monge',
    'Scholar': 'Gelehrter|Erudito|Lettré|Studioso|Geleerde|Uczony|Erudito',
    'Official': 'Beamter|Funcionario|Fonctionnaire|Funzionario|Ambtenaar|Urzędnik|Funcionário',
    'Regent': 'Regent|Regente|Régent|Reggente|Regent|Regent|Regente',
    'Ambassador': 'Botschafter|Embajador|Ambassadeur|Ambasciatore|Ambassadeur|Ambasador|Embaixador',
    'Envoy': 'Gesandter|Enviado|Émissaire|Inviato|Gezant|Wysłannik|Enviado',
    'Minister': 'Minister|Ministro|Ministre|Ministro|Minister|Minister|Ministro',
    'Chancellor': 'Kanzler|Canciller|Chancelier|Cancelliere|Kanselier|Kanclerz|Chanceler',
    'Advisor': 'Berater|Consejero|Conseiller|Consigliere|Raadsman|Doradca|Conselheiro',
    'Viceroy': 'Vizekönig|Virrey|Vice-roi|Viceré|Onderkoning|Wicekról|Vice-rei',
    'Teacher': 'Lehrer|Maestro|Maître|Maestro|Leraar|Nauczyciel|Mestre',
    'Master': 'Meister|Maestro|Maître|Maestro|Meester|Mistrz|Mestre',
    'Poet': 'Dichter|Poeta|Poète|Poeta|Dichter|Poeta|Poeta',
    'Lord': 'Fürst|Señor|Seigneur|Signore|Heer|Pan|Senhor',
}
_TITLES['Adviser'] = _TITLES['Advisor']


@lru_cache(maxsize=4096)
def _fold(word):
    word = word.replace('Đ','D').replace('đ','d')
    return ''.join(c for c in unicodedata.normalize('NFD',word) if not unicodedata.combining(c))


def _names(text):
    if text.isascii():
        return
    start = end = None
    valid = False
    for m in _NAME.finditer(text):
        if end is None or text[end:m.start()] != _SPACE:
            if valid:
                yield text[start:end]
            valid = False
            start = m.start()
        valid |= m[0] in _VI
        end = m.end()
    if valid:
        yield text[start:end]


def prepare(en_text):
    """ASCII spelling for model input only. Keep the unmodified cache key."""
    for name in set(_names(en_text)):
        en_text = re.sub(r'(?<!\w)'+re.escape(name)+r'(?!\w)',lambda _: _fold(name),en_text)
    return en_text


# Observed model artefacts. These are allowed only if the matching original
# name occurs in the source. Never expand a bare initial in running text.
_VARIANTS = {
    'Nguyễn': r"Nguy(?:[-'’ .]*[\wÃ□]{0,3}n|[-'’ .]+n)",
    'Trần': r"Tr(?:-Henri|[-'’ .□]*[aeâöã]?n)",
    'Đinh': r'(?:Đ|D|□)inh',
    'Lợi': r"L['’□]i",
    'Trưng': r"Tr['’□]ng",
    'Trắc': r"Tr['’□]c",
    'Triệu': r"Tri['’□]u",
    'Quốc': r"Qu['’□]c",
    'Hưng': r"H['’□]ng",
    'Bội': r"B(?:Ã¡|['’□])i",
    'Phạm': r"Ph['’□]m",
    'Mạc': r"M['’□ö]c",
}


@lru_cache(maxsize=2048)
def _pattern(name):
    parts = []
    for part in name.split():
        forms = [re.escape(part), re.escape(_fold(part))]
        if part in _VARIANTS:
            forms.append(_VARIANTS[part])
        if len(part) >= 3 and not part.isascii():
            forms.append(''.join(re.escape(c) if c.isascii() else "['’□]" for c in part))
        parts.append('(?:'+'|'.join(dict.fromkeys(forms))+')')
    return re.compile(r'(?<!\w)' + r'[ -]+'.join(parts) + r'(?!\w)')


def restore(en_text, translated_text, lang):
    """Restore identifiable names without translating or duplicating nearby prose."""
    if lang not in _LANGS or en_text.isascii():
        return translated_text
    names = sorted(set(_names(en_text)), key=lambda n:(-len(n),n))
    if not names:
        return translated_text
    if len(names) == 1:
        name = names[0]
        if en_text == name:
            return name
        if en_text.endswith(' '+name):
            role = en_text[:-len(name)-1]
            if role in _TITLES:
                return _TITLES[role].split('|')[_LANGS.index(lang)] + ' ' + name
        if en_text.startswith(name+', ') and ',' in translated_text and len(en_text)<52:
            translated_text = name + ',' + translated_text.split(',',1)[1]
    if re.fullmatch(r'[^()]+ \([^()]+\)', en_text) and all(
            part in names or part in ('Quang Trung','Gia Long','Wang Tong','Liu Sheng','Mu Sheng','Zhang Fu')
            for part in en_text[:-1].split(' (')):
        return en_text
    for name in names:
        # A plain "Le" is an article in French and a pronoun in Spanish.
        if len(name) < 3 or len(name.split()) == 1 and _fold(name) in ('Son','An','La','Nam','Ma','Ba'):
            continue
        if translated_text.count(name) >= en_text.count(name):
            continue
        pattern = _pattern(name)
        translated_text = pattern.sub(name, translated_text)
    return translated_text
