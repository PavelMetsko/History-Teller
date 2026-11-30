#!/usr/bin/env python3
"""Рецепты фабрики для персонажей главы «Вьетнам»: типажи + точечные настройки.

    python3 tools/batches/vietnam_recipes.py            записать все рецепты (перезаписывает свои id)
    python3 tools/batches/vietnam_recipes.py --ids      только список id (для factory/build.py)
"""
import json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "factory", "recipes")
SKIN = {"vn": "#f0c39a", "tan": "#dba779", "pale": "#f6d3b4", "dark": "#b97c52", "eu": "#f7c9aa"}
BLK, GREY, WHITE, BROWN = "#1e1a1a", "#b8b4b0", "#ece8e2", "#5a3a22"
GOLD, RED, BLUE, GREEN, TEAL, PURPLE, YELLOW = "#d4a63c", "#a8312f", "#2f4a7a", "#2f6a4a", "#2f8a8a", "#5a2a6b", "#e2b93b"


def R(id, name, skin="vn", male=True, age="young", hair=None, beard=None, hat=None, outfit=None, sleeves=None,
      legs=None, boots=None, held=None, cape=None, iris="#3a2418", brow=BLK, bushy=False):
    s = {"body": {"type": "male" if male else "female"}, "age": {"type": age},
         "face": {"type": "std", "brow": brow, "iris": iris, "bushy": bushy},
         "hair": {"type": hair[0], "col": hair[1]} if hair else {"type": "none"},
         "beard": {"type": beard[0], "col": beard[1]} if beard else {"type": "none"},
         "hat": hat or {"type": "none"}, "cape": cape or {"type": "none"}, "held": held or {"type": "none"},
         "collar": {"type": "none"}, "glasses": {"type": "none"}, "outfit": outfit,
         "sleeves": sleeves or {"type": "std", "col": "#5a4434", "cuff": ""},
         "legs": legs or {"type": "none"}, "boots": boots or {"type": "none"}}
    return {"id": id, "name": name, "skin": SKIN.get(skin, skin), "slots": s}


def sl(c, cuff=""): return {"type": "std", "col": c, "cuff": cuff}
def tr(c): return {"type": "trousers", "col": c}
def bo(c="#1e1e22"): return {"type": "boots", "col": c, "top": ""}
def h(kind, hand="hand_r"): return {"type": kind, "hand": hand}
BAREFOOT, SANDALS, BARE = {"type": "barefoot"}, {"type": "sandals", "strap": "#8a5a2a"}, {"type": "bare"}
def khan(c=BLK, knot=False): return {"type": "khan", "col": c, "knot": knot}
def non_la(strap=RED): return {"type": "non_la", "col": "#e6cf94", "strap": strap}
def helm(c="#a9b0b8", trim=GOLD, plume=RED): return {"type": "dau_mau", "col": c, "trim": trim, "plume": plume}
def circlet(g="#d8ad3c"): return {"type": "circlet", "gold": g}
def crown(g="#d8ad3c", j="#b3263a"): return {"type": "xung_thien", "col": g, "jewel": j}
def wings(c="#1e1e22", t=GOLD): return {"type": "canh_chuon", "col": c, "trim": t}


# ---------------- типажи ----------------
def king(id, name, col=YELLOW, pat=RED, hat=None, beard=("goatee", BLK), **kw):
    """Государь: парадный халат с драконом, шапка с крыльями вверх."""
    d = dict(beard=beard, hat=hat or crown(), outfit={"type": "bao", "col": col, "gold": pat, "badge": "round", "belt": "#7a2a2a"},
             sleeves=sl(col, pat), boots=bo())
    d.update(kw); return R(id, name, **d)


def chief(id, name, col="#7a2a2a", sash=YELLOW, hat=None, hair=("topknot", BLK), **kw):
    """Древний вождь/король: запашной халат, обруч, пучок."""
    d = dict(hair=hair, hat=hat or circlet(), outfit={"type": "giao_linh", "col": col, "trim": GOLD, "sash": sash},
             sleeves=sl(col, GOLD), boots=SANDALS)
    d.update(kw); return R(id, name, **d)


def noble(id, name, col=BLUE, sash=RED, hat=None, hair=("topknot", BLK), **kw):
    """Знатный человек/советник: запашной халат, тюрбан или пучок."""
    d = dict(hair=hair, hat=hat, outfit={"type": "giao_linh", "col": col, "trim": "#e9d8a8", "sash": sash},
             sleeves=sl(col), boots=bo())
    d.update(kw); return R(id, name, **d)


def mandarin(id, name, col=GREEN, hat=None, beard=("wispy", BLK), **kw):
    """Чиновник: халат со знаком ранга, шапка с «крыльями стрекозы»."""
    d = dict(beard=beard, hat=hat or wings(), outfit={"type": "bao", "col": col, "gold": GOLD, "badge": "square", "belt": "#1e1e22"},
             sleeves=sl(col), boots=bo())
    d.update(kw); return R(id, name, **d)


def general(id, name, steel="#a9b0b8", cloth=BLUE, hat=None, held="saber", **kw):
    """Полководец: пластинчатый доспех, шлем с кистью."""
    d = dict(hat=hat or helm(steel if steel != "#b9a26a" else "#d8ad3c"),
             outfit={"type": "armor_vn", "steel": steel, "cloth": cloth, "trim": GOLD}, sleeves=sl(cloth, GOLD), boots=bo(),
             held=h(held) if held else None)
    d.update(kw); return R(id, name, **d)


def warrior(id, name, col="#7a5232", belt=RED, hat=None, held="spear", **kw):
    """Простой воин/повстанец: короткая рубаха, пучок, копьё."""
    d = dict(hair=("topknot", BLK), hat=hat, outfit={"type": "ao_nau", "col": col, "belt": belt}, sleeves=sl(col),
             legs=tr("#3a2e28"), boots=BAREFOOT, held=h(held) if held else None)
    d.update(kw); return R(id, name, **d)


def peasant(id, name, col="#7a5232", hat=None, **kw):
    d = dict(hair=("topknot", BLK), hat=hat or non_la(), outfit={"type": "ao_nau", "col": col, "belt": "#d8c7a0"}, sleeves=sl(col),
             legs=tr("#4a3a30"), boots=BAREFOOT)
    d.update(kw); return R(id, name, **d)


def lady(id, name, col=RED, sash=YELLOW, hat=None, **kw):
    """Знатная женщина/принцесса: запашной халат до пола, пробор, обруч."""
    d = dict(male=False, hair=("parted", BLK), hat=hat or circlet(), outfit={"type": "giao_linh", "col": col, "trim": GOLD, "sash": sash},
             sleeves=sl(col, GOLD))
    d.update(kw); return R(id, name, **d)


def countrywoman(id, name, robe="#7a4a2a", sash="#6fae5a", **kw):
    d = dict(male=False, hair=("parted", BLK), hat=khan("#2a2a2e"),
             outfit={"type": "tu_than", "yem": "#f1ece2", "robe": robe, "sash": sash, "skirt": "#2a2a2e"}, sleeves=sl(robe))
    d.update(kw); return R(id, name, **d)


def monk(id, name, col="#c9772a", **kw):
    d = dict(age="old", outfit={"type": "kasaya", "col": col, "sash": "#8a4a1a"}, sleeves=sl(col), boots=SANDALS, held=h("staff"))
    d.update(kw); return R(id, name, **d)


def warrior_lady(id, name, steel="#d8b95a", cloth=RED, **kw):
    """Воительница: доспех, волосы с пробором и золотой обруч вместо шлема — лицо и причёска видны."""
    d = dict(male=False, hair=("parted", BLK), hat=circlet(), outfit={"type": "armor_vn", "steel": steel, "cloth": cloth, "trim": GOLD},
             sleeves=sl(cloth, GOLD), boots=bo(), held=h("sword"))
    d.update(kw); return R(id, name, **d)


RECIPES = [
    # ---- легенды
    chief("lac_long_quan_vn", "Lạc Long Quân", col=TEAL, sash=GOLD, hat=crown("#2f9a8a", GOLD), beard=("long", BLK), hair=("long", BLK), held=h("staff")),
    lady("au_co_vn", "Âu Cơ", col="#f1ece2", sash="#e58fa5", hat=circlet("#e9d8a8"), cape={"type": "cape", "col": "#e58fa5"}),
    chief("hung_first_vn", "Первый король Хунг", col=RED, sash=GOLD, beard=("goatee", BLK)),
    peasant("lang_lieu_vn", "Принц Lang Liêu", col="#8a6b4a", hat=khan("#7a5232")),
    chief("hung_sixth_vn", "Шестой король Хунг", col=PURPLE, sash=GOLD, age="old", beard=("long", GREY), hair=("topknot", GREY)),
    monk("dream_spirit_vn", "Дух из сна", col="#f1ece2", beard=("long", WHITE), skin="pale"),
    noble("elder_prince_vn", "Старший принц", col=GREEN, sash=GOLD, hat=circlet(), held=h("fan")),
    warrior("giong_vn", "Thánh Gióng", col=RED, belt=GOLD, hat=helm("#6b6f76", "#3a3d42", RED), held="staff", boots=bo()),
    countrywoman("giong_mother_vn", "Мать Gióng", age="old", hair=("parted", GREY)),
    noble("royal_herald_vn", "Королевский гонец", col=BLUE, sash=YELLOW, hat=khan(RED, True), held=h("trumpet")),
    warrior("an_chief_vn", "Вождь захватчиков Ân", col="#3a3a3e", belt="#8a8a8a", hair=("long", BLK), beard=("full", BLK),
            hat={"type": "nasal", "col": "#6b6f76", "trim": "#3a3d42"}, held="sword", skin="tan", bushy=True),
    chief("son_tinh_vn", "Sơn Tinh", col=GREEN, sash="#8a6b4a", hat=circlet("#8a6b4a"), held=h("staff")),
    chief("thuy_tinh_vn", "Thủy Tinh", col="#2f6a9a", sash="#7fd0e0", hat=circlet("#7fd0e0"), hair=("long", "#1e3a4a"), beard=("long", "#1e3a4a"), skin="pale"),
    lady("my_nuong_vn", "Mỵ Nương", col="#e58fa5", sash=GOLD),
    chief("hung_last_vn", "Король Хунг", col="#8a4a1a", sash=GOLD, age="old", beard=("wispy", GREY), hair=("topknot", GREY)),
    chief("an_duong_vn", "An Dương Vương", col=BLUE, sash=RED, beard=("full", BLK), held=h("spear")),
    lady("my_chau_vn", "Mỵ Châu", col="#f1ece2", sash=RED, cape={"type": "cape", "col": "#ece8e2"}),
    noble("trong_thuy_vn", "Trọng Thủy", col=PURPLE, sash=GOLD, hat=circlet()),
    general("trieu_da_vn", "Triệu Đà", steel="#6b6f76", cloth="#1e1e22", hat=helm("#6b6f76", GOLD, "#1e1e22"), beard=("long", BLK), held="sword"),
    peasant("le_than_vn", "Рыбак Lê Thận", col="#5a6b7a"),
    R("kim_quy_vn", "Kim Quy", age="old", beard=("wispy", WHITE), outfit={"type": "giao_linh", "col": "#5f8a4a", "trim": GOLD, "sash": GOLD},
      sleeves=sl("#5f8a4a", GOLD), boots=SANDALS, cape={"type": "shell", "col": "#5f8a4a", "rim": "#d8ad3c"}, skin="#cfe0a8", brow=WHITE),
    # ---- древность
    warrior("cao_lo_vn", "Cao Lỗ", col="#4a5a3a", belt=GOLD, held="pickaxe"),
    R("empress_lu_vn", "Императрица Люй", male=False, hair=("parted", BLK), hat=crown("#d8ad3c", "#2f9a8a"),
      outfit={"type": "bao", "col": "#1e1e22", "gold": RED, "badge": "round", "belt": RED}, sleeves=sl("#1e1e22", RED), skin="pale"),
    mandarin("luc_gia_vn", "Lục Giả", col="#4a5a6a", held=h("scroll", "hand_l"), skin="pale"),
    mandarin("lu_gia_vn", "Lữ Gia", col="#6a3a2a", age="old", beard=("long", WHITE), brow=WHITE),
    R("cu_thi_vn", "Королева Cù thị", male=False, hair=("parted", BLK), hat=circlet(),
      outfit={"type": "bao", "col": PURPLE, "gold": GOLD, "badge": "none", "belt": GOLD}, sleeves=sl(PURPLE, GOLD), skin="pale"),
    king("kien_duc_vn", "Triệu Kiến Đức", col=RED, pat=GOLD, beard=None, hat=circlet()),
    general("lo_bac_duc_vn", "Lộ Bác Đức", steel="#8a8f96", cloth=RED, hat=helm("#8a8f96", "#1e1e22", "#1e1e22"), beard=("full", BLK), skin="pale"),
    warrior_lady("trung_trac_vn", "Trưng Trắc"),
    warrior_lady("trung_nhi_vn", "Trưng Nhị", steel="#a9b0b8", cloth=GREEN, held=h("spear")),
    noble("thi_sach_vn", "Thi Sách", col="#4a6a5a", sash=GOLD, beard=("goatee", BLK), held=h("scroll", "hand_l")),
    mandarin("to_dinh_vn", "Tô Định", col=PURPLE, beard=("handlebar", BLK), skin="pale", bushy=True),
    general("ma_vien_vn", "Mã Viện", steel="#8a8f96", cloth="#1e1e22", age="old", beard=("long", WHITE), brow=WHITE, held="sword", skin="pale"),
    mandarin("si_nhiep_vn", "Sĩ Nhiếp", col=BLUE, age="old", beard=("long", WHITE), brow=WHITE, held=h("book", "hand_l")),
    king("sun_quan_vn", "Сунь Цюань", col=RED, pat=GOLD, beard=("full", "#5a2a1a"), brow="#5a2a1a", skin="pale"),
    monk("luy_lau_monk_vn", "Монах из Luy Lâu", skin="dark"),
    noble("si_huy_vn", "Sĩ Huy", col=GREEN, sash=RED, held=h("sword")),
    warrior_lady("ba_trieu_vn", "Triệu Thị Trinh", steel="#d8b95a", cloth=YELLOW, hat={"type": "none"}, held=h("saber")),
    warrior("trieu_quoc_dat_vn", "Triệu Quốc Đạt", col="#4a5a6a", belt=YELLOW, held="sword", beard=("goatee", BLK)),
    general("luc_dan_vn", "Lục Dận", steel="#6b6f76", cloth=GREEN, beard=("wispy", BLK), skin="pale"),
    king("ly_bi_vn", "Lý Bí", col=YELLOW, pat=RED),
    mandarin("tinh_thieu_vn", "Tinh Thiều", col="#4a5a6a", held=h("scroll", "hand_l")),
    warrior("trieu_quang_phuc_vn", "Triệu Quang Phục", col=GREEN, belt=GOLD, hat=non_la("#2f6a4a"), held="saber"),
    general("tran_ba_tien_vn", "Trần Bá Tiên", steel="#8a8f96", cloth=PURPLE, beard=("full", BLK), skin="pale"),
    warrior("mai_thuc_loan_vn", "Mai Thúc Loan", col="#1e1e22", belt=RED, skin="dark", held="sword", beard=("full", BLK)),
    mandarin("quang_so_khach_vn", "Quang Sở Khách", col=RED, skin="pale"),
    noble("cham_ally_vn", "Посол Чампы", col="#c9772a", sash=GOLD, hat={"type": "turban", "col": "#f4f1ea", "jewel": "#2f9a8a"}, hair=None, skin="dark", beard=("goatee", BLK)),
    general("duong_tu_huc_vn", "Dương Tư Húc", steel="#6b6f76", cloth=RED, skin="pale", held="spear"),
    warrior("phung_hung_vn", "Phùng Hưng", col=RED, belt=GOLD, beard=("full", BLK), held="sword", bushy=True),
    warrior("phung_hai_vn", "Phùng Hải", col="#4a5a3a", belt="#d8c7a0", held="staff", beard=("handlebar", BLK)),
    mandarin("cao_chinh_binh_vn", "Cao Chính Bình", col="#6a3a5a", age="old", beard=("wispy", GREY), skin="pale"),
    noble("phung_an_vn", "Phùng An", col=RED, sash=GOLD),
    noble("khuc_thua_du_vn", "Khúc Thừa Dụ", col="#6a4a2a", sash=GREEN, age="old", beard=("wispy", GREY), hat=khan(BLK), hair=("topknot", GREY)),
    noble("khuc_hao_vn", "Khúc Hạo", col=GREEN, sash="#6a4a2a", hat=khan(BLK), beard=("goatee", BLK), held=h("scroll", "hand_l")),
    mandarin("doc_co_ton_vn", "Độc Cô Tổn", col=BLUE, skin="pale", beard=("goatee", BLK)),
    mandarin("tang_envoy_vn", "Посланец двора Тан", col=RED, skin="pale", beard=None, held=h("scroll")),
    general("duong_dinh_nghe_vn", "Dương Đình Nghệ", steel="#b9a26a", cloth=RED, age="old", beard=("full", GREY), brow=GREY),
    noble("khuc_thua_my_vn", "Khúc Thừa Mỹ", col="#6a4a2a", sash=GOLD, hat=khan("#3a2a20")),
    general("ly_tien_vn", "Lý Tiến", steel="#6b6f76", cloth=PURPLE, skin="pale", beard=("handlebar", BLK)),
    general("kieu_cong_tien_vn", "Kiều Công Tiễn", steel="#5a5a5e", cloth="#1e1e22", hat=khan("#1e1e22", True), hair=("topknot", BLK), beard=("goatee", BLK), held=None),
    general("ngo_quyen_vn", "Ngô Quyền", steel="#b9a26a", cloth=BLUE, beard=("goatee", BLK)),
    general("luu_hoang_thao_vn", "Lưu Hoằng Tháo", steel="#8a8f96", cloth=YELLOW, hat=helm("#d8ad3c", RED, YELLOW), skin="pale", held="sword"),
    warrior("duong_tam_kha_vn", "Dương Tam Kha", col=BLUE, belt=RED, hat={"type": "qing", "col": "#e6cf94", "tassel": RED}),
    # ---- le_loi_vn: вождь повстанцев (легенда о мече) — пересобирается из пробного
    general("le_loi_vn", "Lê Lợi", steel="#b9a26a", cloth=RED, hat=khan(RED, True), hair=("short", BLK), beard=("goatee", BLK), held="sword"),
]

if __name__ == "__main__":
    ids = [r["id"] for r in RECIPES]
    assert len(set(ids)) == len(ids), "дубль id рецепта"
    if "--ids" in sys.argv:
        print(" ".join(ids))
    else:
        for r in RECIPES:
            json.dump(r, open(os.path.join(OUT, r["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(len(RECIPES), "рецептов ->", os.path.relpath(OUT, ROOT))
