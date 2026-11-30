#!/usr/bin/env python3
"""Рецепты фабрики для персонажей пачки 5 главы «Вьетнам» (1847–1918).

    python3 tools/batches/vietnam_recipes_5.py            записать рецепты (перезаписывает свои id)
    python3 tools/batches/vietnam_recipes_5.py --ids      только список id (для factory/build.py)
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vietnam_recipes import *  # noqa: F401,F403
from vietnam_recipes import R, sl, tr, bo, h, khan, non_la, crown, wings, king, mandarin, general, warrior, peasant, \
    countrywoman, ROOT, OUT, BLK, GREY, WHITE, BROWN, GOLD, RED, BLUE, GREEN, TEAL, PURPLE, YELLOW, BAREFOOT, SANDALS

BLOND, CHESTNUT, IRIS_BLUE, IRIS_GREY = "#c9a45a", "#7a4a2a", "#3a6a9a", "#6a7a8a"
NAVY, KHAKI, CREAM, INK = "#22304e", "#b9a878", "#f1ece2", "#1e1e22"


def _g(rec, glasses):
    if glasses:
        rec["slots"]["glasses"] = glasses
    return rec


def kepi(col=NAVY, band=RED): return {"type": "kepi", "col": col, "band": band}
def pith(col=CREAM): return {"type": "pith", "col": col}
def bicorne(cockade=RED): return {"type": "bicorne", "col": INK, "cockade": cockade}


def officer(id, name, col=NAVY, facing=RED, hat=None, hair=("short", BROWN), beard=("handlebar", BROWN), legs=RED, iris=IRIS_BLUE,
            epaulettes=True, sash="", **kw):
    """Французский офицер XIX века: мундир с эполетами, кепи / двууголка / пробковый шлем."""
    d = dict(skin="eu", hair=hair, beard=beard, hat=hat or kepi(),
             outfit={"type": "uniform", "col": col, "facing": facing, "trim": GOLD, "sash": sash, "epaulettes": epaulettes},
             sleeves=sl(col, GOLD), legs=tr(legs), boots=bo(), iris=iris, brow=(beard or hair)[1])
    d.update(kw)
    return _g(R(id, name, **{k: v for k, v in d.items() if k != "glasses"}), d.get("glasses"))


def civilian(id, name, col="#2a2a2e", tie=RED, hat=None, hair=("short", BROWN), beard=None, iris=IRIS_BLUE, skin="eu", **kw):
    """Штатский в европейском костюме: чиновник, инженер, купец."""
    d = dict(skin=skin, hair=hair, beard=beard, hat=hat, outfit={"type": "suit", "col": col, "shirt": "#f4f1ea", "tie": tie, "long": True},
             sleeves=sl(col), legs=tr(col), boots=bo(), iris=iris, brow=(beard or hair or ("", BROWN))[1])
    d.update(kw)
    return _g(R(id, name, **{k: v for k, v in d.items() if k != "glasses"}), d.get("glasses"))


def scholar(id, name, col="#2a2a3a", turban=INK, beard=("wispy", BLK), hair=None, **kw):
    """Учёный/реформатор XIX–XX вв.: áo ngũ thân и khăn vấn."""
    d = dict(hair=hair, beard=beard, hat=khan(turban), outfit={"type": "ao_dai", "col": col, "trim": INK, "long": True},
             sleeves=sl(col), legs=tr(CREAM), boots=bo())
    d.update(kw)
    return _g(R(id, name, **{k: v for k, v in d.items() if k != "glasses"}), d.get("glasses"))


RECIPES = [
    # ---- двор Нгуен
    king("thieu_tri_vn", "Император Thiệu Trị", col=YELLOW, pat=RED, beard=("wispy", BLK)),
    king("tu_duc_vn", "Император Tự Đức", col="#e8cf6a", pat=BLUE, beard=None, hat=khan(YELLOW), held=h("book", "hand_l")),
    king("duc_duc_vn", "Dục Đức", col=RED, pat=GOLD, beard=("handlebar", BLK), hat=khan(RED)),
    king("hiep_hoa_vn", "Император Hiệp Hòa", col=PURPLE, pat=GOLD, beard=("goatee", BLK)),
    king("kien_phuc_vn", "Kiến Phúc", col=YELLOW, pat=GREEN, beard=None, hat=khan(YELLOW, True)),
    king("ham_nghi_vn", "Император Hàm Nghi", col=YELLOW, pat=RED, beard=None, hat=khan(GOLD)),
    king("thanh_thai_vn", "Император Thành Thái", col="#e8cf6a", pat=PURPLE, beard=None),
    king("duy_tan_vn", "Император Duy Tân", col=YELLOW, pat=BLUE, beard=None, hat=khan(YELLOW)),
    scholar("cuong_de_vn", "Принц Cường Để", col=PURPLE, turban=GOLD, beard=None),
    # ---- сановники и полководцы
    general("nguyen_tri_phuong_vn", "Nguyễn Tri Phương", steel="#8a8f96", cloth=RED, age="old", beard=("long", WHITE), brow=WHITE, held="sword"),
    mandarin("phan_thanh_gian_vn", "Phan Thanh Giản", col=BLUE, age="old", beard=("long", WHITE), brow=WHITE, held=h("scroll", "hand_l")),
    mandarin("tran_tien_thanh_vn", "Trần Tiễn Thành", col=GREEN, age="old", beard=("wispy", GREY), brow=GREY),
    mandarin("nguyen_van_tuong_vn", "Nguyễn Văn Tường", col=PURPLE, beard=("goatee", BLK), held=h("fan")),
    mandarin("le_tuan_vn", "Lê Tuấn", col="#6a3a2a", age="old", beard=("long", GREY), brow=GREY, held=h("scroll", "hand_l")),
    mandarin("hoang_dieu_vn", "Hoàng Diệu", col=RED, beard=("wispy", BLK), held=h("scroll", "hand_l")),
    mandarin("ton_that_ba_vn", "Tôn Thất Bá", col=TEAL, beard=None),
    general("ton_that_thuyet_vn", "Tôn Thất Thuyết", steel="#5a5a5e", cloth=INK, hat=khan(INK, True), hair=("topknot", BLK),
            beard=("full", BLK), bushy=True, held="saber"),
    warrior("ton_that_dam_vn", "Tôn Thất Đạm", col=BLUE, belt=GOLD, hat=khan(BLUE), held="sword", boots=bo()),
    warrior("ton_that_de_vn", "Tôn Thất Đề", col=RED, belt=GOLD, hat=non_la(GOLD), held="spear", boots=bo()),
    mandarin("hoang_cao_khai_vn", "Hoàng Cao Khải", col=BLUE, age="old", beard=("goatee", GREY), brow=GREY, held=h("scroll")),
    mandarin("le_hoan_1909_vn", "Lê Hoan", col="#6a3a5a", beard=("handlebar", BLK), held=h("saber")),
    # ---- сопротивление
    warrior("truong_dinh_vn", "Trương Định", col="#4a5a3a", belt=RED, hat=khan(INK, True), beard=("goatee", BLK), held="saber"),
    peasant("nguyen_trung_truc_vn", "Nguyễn Trung Trực", col="#5a6b7a", hat=khan(RED, True), held=h("flag")),
    warrior("luu_vinh_phuc_vn", "Lưu Vĩnh Phúc", col=INK, belt="#8a8a8a", skin="pale", hair=("long", BLK), beard=("wispy", BLK),
            hat={"type": "qing", "col": INK, "tassel": RED}, held="flag", boots=bo()),
    warrior("truong_quang_ngoc_vn", "Trương Quang Ngọc", col="#6a4a2a", belt="#d8c7a0", skin="tan", hat=khan("#7a5232"),
            beard=("handlebar", BLK), held="spear"),
    warrior("dinh_cong_trang_vn", "Đinh Công Tráng", col="#7a5232", belt=RED, hat=non_la(RED), beard=("goatee", BLK), held="spear"),
    scholar("phan_dinh_phung_vn", "Phan Đình Phùng", col=BLUE, turban=INK, age="old", beard=("long", GREY), brow=GREY, held=h("scroll", "hand_l")),
    warrior("cao_thang_vn", "Cao Thắng", col="#3a3a3e", belt=GOLD, hat=khan("#3a3a3e", True), held="pickaxe"),
    warrior("hoang_hoa_tham_vn", "Hoàng Hoa Thám", col="#5a4434", belt=RED, hat=khan(INK), age="old", beard=("full", GREY), brow=GREY,
            bushy=True, held="saber", boots=bo()),
    countrywoman("ba_ba_can_vn", "Bà Ba Cẩn", robe="#4a5a3a", sash=RED, held=h("saber")),
    # ---- реформаторы и учёные
    scholar("nguyen_truong_to_vn", "Nguyễn Trường Tộ", col="#3a3a4a", turban=INK, beard=("goatee", BLK), held=h("book", "hand_l"),
            glasses={"type": "round", "col": "#3a2a20"}),
    scholar("phan_boi_chau_vn", "Phan Bội Châu", col=INK, turban=INK, beard=("full", BLK), held=h("scroll", "hand_l")),
    civilian("liang_qichao_vn", "Лян Цичао", col="#3a3a4a", tie=BLUE, hair=("short", BLK), iris="#3a2418", skin="pale",
             glasses={"type": "round", "col": INK}, held=h("book", "hand_l")),
    warrior("tang_bat_ho_vn", "Tăng Bạt Hổ", col="#4a5a6a", belt="#d8c7a0", age="old", hat=non_la("#4a5a6a"), beard=("wispy", GREY),
            brow=GREY, held="staff"),
    scholar("nguyen_thuong_hien_vn", "Nguyễn Thượng Hiền", col=GREEN, turban=GREEN, age="old", beard=("wispy", GREY), brow=GREY),
    scholar("luong_van_can_vn", "Lương Văn Can", col="#6a4a2a", turban=INK, age="old", beard=("long", WHITE), brow=WHITE, held=h("book", "hand_l")),
    civilian("phan_chau_trinh_vn", "Phan Châu Trinh", col="#e9e0cc", tie=INK, hair=("short", BLK), beard=("handlebar", BLK), iris="#3a2418", skin="vn"),
    scholar("tran_quy_cap_vn", "Trần Quý Cáp", col=TEAL, turban=INK, beard=None, held=h("scroll", "hand_l")),
    scholar("huynh_thuc_khang_vn", "Huỳnh Thúc Kháng", col=RED, turban=INK, beard=("goatee", BLK)),
    scholar("tran_cao_van_vn", "Trần Cao Vân", col="#3a3a4a", turban=INK, age="old", beard=("long", GREY), brow=GREY, held=h("staff")),
    scholar("thai_phien_vn", "Thái Phiên", col=GREEN, turban="#2f6a4a", beard=("handlebar", BLK)),
    civilian("nguyen_tat_thanh_vn", "Nguyễn Tất Thành", col="#e9e0cc", tie="#e9e0cc", hair=("short", BLK), iris="#3a2418", skin="vn",
             outfit={"type": "ao_nau", "col": "#e9e0cc", "belt": "#8a6b4a"}, sleeves=sl("#e9e0cc"), legs=tr("#4a3a30"), boots=SANDALS),
    scholar("saigon_friend_vn", "Друг из Сайгона", col=BLUE, turban=BLUE, beard=None),
    peasant("coolie_vn", "Крестьянин из дельты", col="#7a5232"),
    # ---- 1917
    R("trinh_van_can_vn", "Сержант Trịnh Văn Cấn", hair=("short", BLK), beard=("handlebar", BLK), hat=non_la(RED),
      outfit={"type": "legion_tunic", "col": KHAKI, "belt": "#5a3a22", "button": "#c9a24a"}, sleeves=sl(KHAKI), legs=tr(KHAKI),
      boots=BAREFOOT, held=h("saber")),
    _g(R("luong_ngoc_quyen_vn", "Lương Ngọc Quyến", hair=("short", BLK), outfit={"type": "ao_nau", "col": "#8a8f96", "belt": "#5a5a5e"},
         sleeves=sl("#8a8f96"), legs=tr("#5a5a5e"), boots=BAREFOOT), {"type": "round", "col": INK}),
    officer("do_huu_vi_vn", "Капитан Đỗ Hữu Vị", col="#6f8fae", facing="#6f8fae", hat=kepi("#6f8fae", RED), hair=("short", BLK),
            beard=("handlebar", BLK), legs="#6f8fae", iris="#3a2418", skin="vn", epaulettes=False),
    # ---- французы
    officer("lapierre_vn", "Капитан Lapierre", hat=bicorne(), hair=("short", GREY), beard=("full", GREY), legs=CREAM, age="old"),
    officer("rigault_vn", "Rigault de Genouilly", hat=bicorne(GOLD), hair=("short", CHESTNUT), beard=("handlebar", CHESTNUT), legs=NAVY,
            sash=RED, held=h("saber")),
    officer("charner_vn", "Адмирал Charner", hat=bicorne(), hair=("receding", WHITE), beard=None, legs=CREAM, age="old", brow=WHITE),
    officer("bonard_vn", "Адмирал Bonard", hat=bicorne(BLUE), hair=("short", BROWN), beard=("goatee", BROWN), legs=NAVY),
    officer("la_grandiere_vn", "Адмирал de La Grandière", hat=bicorne(), hair=("short", GREY), beard=("walrus", GREY), legs=CREAM, sash=BLUE),
    R("gauthier_vn", "Епископ Gauthier", skin="eu", age="old", hair=("receding", GREY), beard=("long", GREY), brow=GREY, iris=IRIS_GREY,
      outfit={"type": "robe", "col": INK, "rope": PURPLE}, sleeves=sl(INK), boots=bo(), held=h("cross")),
    officer("garnier_vn", "Francis Garnier", col=NAVY, hat=kepi(NAVY, NAVY), hair=("short", BLOND), beard=("goatee", BLOND), legs=CREAM,
            held=h("saber")),
    civilian("dupuis_vn", "Jean Dupuis", col="#6a4a2a", tie=GREEN, hat=pith(), hair=("short", CHESTNUT), beard=("full", CHESTNUT), bushy=True),
    civilian("philastre_vn", "Paul Philastre", col="#3a3a4a", tie=INK, hair=("short", BROWN), beard=("goatee", BROWN),
             glasses={"type": "pince", "col": INK}, held=h("book", "hand_l")),
    officer("dupre_vn", "Адмирал Dupré", hat=bicorne(), hair=("short", GREY), beard=("full", GREY), legs=NAVY, age="old", sash=RED),
    officer("riviere_vn", "Henri Rivière", hat=kepi(NAVY, GOLD), hair=("short", BROWN), beard=("full", BROWN), legs=CREAM, held=h("saber")),
    officer("de_courcy_vn", "Генерал de Courcy", col=INK, facing=RED, hat=kepi(RED, RED), hair=("short", WHITE), beard=("walrus", WHITE),
            legs=RED, age="old", sash=GOLD),
    officer("french_colonel_vn", "Французский полковник", col=KHAKI, facing=KHAKI, hat=pith(), hair=("short", BROWN),
            beard=("handlebar", BROWN), legs=KHAKI, held=h("saber")),
    civilian("doumer_vn", "Paul Doumer", col=INK, tie=INK, hair=("short", CHESTNUT), beard=("full", CHESTNUT),
             hat={"type": "top", "col": INK}),
    civilian("bridge_engineer_vn", "Инженер-мостостроитель", col=KHAKI, tie=BROWN, hat=pith(), hair=("short", BLOND), beard=("handlebar", BLOND),
             glasses={"type": "round", "col": "#3a2a20"}, held=h("scroll")),
    officer("gallieni_vn", "Полковник Gallieni", col=NAVY, facing=NAVY, hat=kepi(RED, NAVY), hair=("short", GREY), beard=("walrus", GREY),
            legs=CREAM, glasses={"type": "pince", "col": INK}),
    civilian("resident_vn", "Французский резидент", col=CREAM, tie=INK, hat=pith(), hair=("short", BROWN), beard=("handlebar", BROWN)),
    civilian("darles_vn", "Резидент Darles", col=CREAM, tie=RED, hat=pith(KHAKI), hair=("short", INK), beard=("full", INK), bushy=True),
    civilian("ship_recruiter_vn", "Вербовщик пароходной компании", col="#5a4434", tie=GREEN, hair=("receding", BROWN), beard=("walrus", BROWN),
             held=h("book", "hand_l")),
    officer("ship_captain_vn", "Капитан парохода", col=NAVY, facing=NAVY, hat={"type": "cap", "col": CREAM, "fur": ""}, hair=("short", GREY),
            beard=("full", GREY), legs=NAVY, epaulettes=False, age="old"),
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
