#!/usr/bin/env python3
"""Рецепты фабрики для новых персонажей пачки 4 главы «Вьетнам» (Тэйшоны и империя Нгуен, 1771–1855).

    python3 tools/batches/vietnam_recipes_4.py --ids      только список id
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vietnam_recipes import *  # noqa: F401,F403
from vietnam_recipes import R, sl, tr, bo, h, khan, non_la, helm, circlet, crown, wings, SANDALS, \
    king, noble, mandarin, general, warrior, peasant, lady, warrior_lady, \
    BLK, GREY, WHITE, BROWN, GOLD, RED, BLUE, GREEN, TEAL, PURPLE, YELLOW

ORANGE, SLATE, INK = "#d98a2b", "#4a5a6a", "#2a2a3a"


def scholar(id, name, col=INK, hat=None, long=True, **kw):
    """Учёный/поэт/чиновник не при параде, XIX век: áo ngũ thân и khăn vấn."""
    d = dict(hat=hat or khan(BLK), outfit={"type": "ao_dai", "col": col, "trim": "#1e1e22", "long": long},
             sleeves=sl(col), legs=tr("#ece8e2"), boots=bo())
    d.update(kw); return R(id, name, **d)


def qing_hat(col="#1e1e22", tassel=RED): return {"type": "qing", "col": col, "tassel": tassel}
def turban(col="#f4f1ea", jewel="#2f9a8a"): return {"type": "turban", "col": col, "jewel": jewel}


RECIPES = [
    # ---- три брата из Tây Sơn
    warrior("nguyen_nhac_vn", "Nguyễn Nhạc", col="#7a2a2a", belt=GOLD, hat=khan(RED, True), beard=("goatee", BLK), held="sword"),
    general("nguyen_hue_vn", "Nguyễn Huệ (Quang Trung)", steel="#8a8f96", cloth=RED, hat=khan(YELLOW, True),
            hair=("short", BLK), held="saber", bushy=True),
    warrior("nguyen_lu_vn", "Nguyễn Lữ", col=GREEN, belt="#d8c7a0", held="spear"),
    scholar("truong_van_hien_vn", "Учитель Trương Văn Hiến", col=INK, age="old", beard=("long", WHITE), brow=WHITE,
            held=h("book", "hand_l")),
    mandarin("nguyen_khac_tuyen_vn", "Наместник Nguyễn Khắc Tuyên", col=PURPLE, beard=("handlebar", BLK)),
    # ---- дом Нгуен
    king("nguyen_anh_vn", "Nguyễn Ánh (Gia Long)", col=ORANGE, pat=BLUE, beard=("goatee", BLK)),
    noble("dinh_vuong_thuan_vn", "Правитель Nguyễn Phúc Thuần", col=PURPLE, sash=GOLD, hat=circlet()),
    noble("nguyen_phuc_duong_vn", "Nguyễn Phúc Dương", col=TEAL, sash=RED, hat=khan(BLUE)),
    # ---- сиамские принцы
    general("chieu_tang_vn", "Сиамский принц Chiêu Tăng", steel="#d8b95a", cloth=GREEN, hat=turban("#f4f1ea", RED),
            skin="tan", beard=("handlebar", BLK), held="sword"),
    general("chieu_suong_vn", "Сиамский принц Chiêu Sương", steel="#8a8f96", cloth=PURPLE, hat=circlet(),
            hair=("short", BLK), skin="tan", held="spear"),
    # ---- поход на север
    mandarin("nguyen_huu_chinh_vn", "Nguyễn Hữu Chỉnh", col=BLUE, beard=("goatee", BLK), held=h("fan")),
    king("le_hien_tong_vn", "Император Lê Hiển Tông", col="#c9772a", pat=GOLD, age="old", beard=("long", WHITE), brow=WHITE),
    lady("le_ngoc_han_vn", "Принцесса Lê Ngọc Hân", col="#d4506a", sash="#f1ece2"),
    noble("trinh_khai_vn", "Правитель Trịnh Khải", col="#6a3a2a", sash=GOLD, hat=circlet(), beard=("handlebar", BLK), held=h("sword")),
    # ---- Версаль
    R("pigneau_vn", "Епископ Pigneau de Béhaine", skin="eu", age="old", hair=("short", GREY), brow=GREY, iris="#4a6a8a",
      hat={"type": "mitre", "col": "#f1ece2", "trim": GOLD}, outfit={"type": "robe", "col": "#5a2a6b", "rope": GOLD},
      sleeves=sl("#5a2a6b"), boots=bo(), held=h("cross")),
    noble("prince_canh_vn", "Принц Cảnh", col=YELLOW, sash=RED, hat=circlet()),
    R("louis_xvi_vn", "Людовик XVI", skin="eu", hair=("wig", WHITE), brow=BROWN, iris="#4a6a8a",
      outfit={"type": "frock", "col": "#3b5fa8", "vest": "#f1ece2", "trim": GOLD}, sleeves=sl("#3b5fa8", GOLD),
      legs=tr("#f1ece2"), boots=bo()),
    R("montmorin_vn", "Министр Montmorin", skin="eu", hair=("wig", GREY), brow=BROWN, iris="#5a4a2a",
      hat={"type": "tricorne", "col": "#1e1e22", "trim": GOLD}, outfit={"type": "frock", "col": "#6a2a3a", "vest": "#e9d8a8", "trim": GOLD},
      sleeves=sl("#6a2a3a", GOLD), legs=tr("#2a2a2e"), boots=bo(), held=h("scroll", "hand_l")),
    # ---- Đống Đa
    general("ton_si_nghi_vn", "Наместник Tôn Sĩ Nghị", steel="#6b6f76", cloth=BLUE, hat=qing_hat(), skin="pale",
            beard=("wispy", BLK), held="sword"),
    king("le_chieu_thong_vn", "Император Lê Chiêu Thống", col=GREEN, pat=GOLD, beard=None),
    general("ngo_van_so_vn", "Полководец Ngô Văn Sở", steel="#a9b0b8", cloth=GREEN, beard=("full", BLK), held="spear"),
    mandarin("ngo_thi_nham_vn", "Советник Ngô Thì Nhậm", col=SLATE, held=h("scroll", "hand_l")),
    scholar("nguyen_thiep_vn", "Учитель Nguyễn Thiếp", col="#6b5a4a", hat=khan("#3a2a20"), age="old", beard=("long", WHITE),
            brow=WHITE, boots=SANDALS, held=h("staff")),
    # ---- 1801–1802
    warrior_lady("bui_thi_xuan_vn", "Bùi Thị Xuân", steel="#a9b0b8", cloth=RED, held=h("saber")),
    general("tran_quang_dieu_vn", "Полководец Trần Quang Diệu", steel="#6b6f76", cloth=RED, hat=helm("#6b6f76", GOLD, YELLOW),
            beard=("goatee", BLK), held="spear"),
    king("canh_thinh_vn", "Император Cảnh Thịnh", col=RED, pat=GOLD, beard=None, hat=circlet()),
    general("le_van_duyet_vn", "Lê Văn Duyệt", steel="#b9a26a", cloth=PURPLE, held="sword"),
    # ---- империя Нгуен
    mandarin("le_quang_dinh_vn", "Посол Lê Quang Định", col=RED, beard=("goatee", BLK), held=h("scroll", "hand_l")),
    R("gia_khanh_vn", "Император Gia Khánh (Цзяцин)", skin="pale", beard=("wispy", BLK), hat=qing_hat("#1e1e22", RED),
      outfit={"type": "bao", "col": YELLOW, "gold": BLUE, "badge": "round", "belt": "#1e1e22"}, sleeves=sl(YELLOW, BLUE), boots=bo()),
    mandarin("nguyen_van_thanh_vn", "Nguyễn Văn Thành", col=BLUE, age="old", beard=("full", GREY), brow=GREY, held=h("book", "hand_l")),
    scholar("nguyen_du_vn", "Nguyễn Du", col=INK, beard=("wispy", BLK), held=h("scroll", "hand_l")),
    scholar("pham_quy_thich_vn", "Phạm Quý Thích", col="#4a6a5a", hat=khan(BROWN), age="old", beard=("goatee", GREY), brow=GREY,
            held=h("fan")),
    king("minh_mang_vn", "Император Minh Mạng", col=YELLOW, pat=RED, beard=("wispy", BLK), hat=crown("#d8ad3c", "#2f9a8a")),
    mandarin("nguyen_cong_tru_vn", "Nguyễn Công Trứ", col=TEAL, hat=khan(BLK), beard=("goatee", BLK), held=h("scroll", "hand_l")),
    peasant("coast_peasant_vn", "Безземельный крестьянин"),
    scholar("land_surveyor_vn", "Землемер", col="#5a6b7a", hat=khan(BLUE), long=False, held=h("staff")),
    general("le_chat_vn", "Наместник Lê Chất", steel="#6b6f76", cloth="#1e1e22", hat=helm("#6b6f76", GOLD, "#1e1e22"),
            age="old", beard=("full", GREY), brow=GREY, held="sword"),
    mandarin("new_tong_doc_vn", "Новый губернатор", col=GREEN, beard=None, held=h("scroll", "hand_l")),
    warrior("le_van_khoi_vn", "Lê Văn Khôi", col="#1e1e22", belt=RED, hat=khan(RED, True), beard=("full", BLK), held="sword", bushy=True),
    R("marchand_vn", "Отец Joseph Marchand", skin="eu", hair=("short", BROWN), beard=("full", BROWN), brow=BROWN, iris="#4a6a8a",
      outfit={"type": "robe", "col": "#1e1e22", "rope": "#d8c7a0"}, sleeves=sl("#1e1e22"), boots=bo(), held=h("cross")),
    general("truong_minh_giang_vn", "Полководец Trương Minh Giảng", steel="#a9b0b8", cloth=BLUE, beard=("goatee", BLK)),
    scholar("cao_ba_quat_vn", "Cao Bá Quát", col=BLUE, hat=khan(BLK, True), beard=("wispy", BLK), held=h("scroll", "hand_l")),
    king("tu_duc_vn", "Император Tự Đức", col="#f1e3a0", pat=RED, beard=None),
    noble("le_duy_cu_vn", "Lê Duy Cự", col="#7a2a2a", sash=GOLD, hat=circlet()),
]

if __name__ == "__main__":
    import json
    ids = [r["id"] for r in RECIPES]
    assert len(set(ids)) == len(ids), "дубль id рецепта"
    if "--ids" in sys.argv:
        print(" ".join(ids))
    else:
        for r in RECIPES:
            json.dump(r, open(os.path.join(OUT, r["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(len(RECIPES), "рецептов ->", os.path.relpath(OUT, ROOT))
