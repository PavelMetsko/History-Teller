#!/usr/bin/env python3
"""Рецепты фабрики для пачки 2 главы «Вьетнам» (Первые династии, Ли, Чан): только новые персонажи.

    python3 tools/batches/vietnam_recipes_2.py            записать рецепты (перезаписывает свои id)
    python3 tools/batches/vietnam_recipes_2.py --ids      только список id (для factory/build.py)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vietnam_recipes import *  # noqa: F401,F403

ORANGE, PINK, INDIGO, DARK = "#c9772a", "#e58fa5", "#1e3a4a", "#1e1e22"


def mongol(fur="#6b4a2a", top=RED): return {"type": "mongol", "fur": fur, "top": top}
def turban(col="#f4f1ea", jewel="#2f9a8a"): return {"type": "turban", "col": col, "jewel": jewel}
def steel_cap(col="#b9bfc6", trim="#8a6a2a"): return {"type": "helmet", "col": col, "trim": trim}
def nasal(col="#a9b0b8", trim="#8a6a2a"): return {"type": "nasal", "col": col, "trim": trim}
def coat(col, trim=GOLD, belt=RED): return {"type": "coat", "col": col, "trim": trim, "belt": belt}
def armor(steel, cloth): return {"type": "armor_vn", "steel": steel, "cloth": cloth, "trim": GOLD}


RECIPES = [
    # ---- Акт «Первые династии»
    general("dinh_bo_linh_vn", "Đinh Bộ Lĩnh", steel="#b9a26a", cloth=RED, beard=("full", BLK), bushy=True),
    noble("tran_lam_vn", "Trần Lãm", col=GREEN, sash="#6a4a2a", age="old", hat=khan(BLK), hair=("topknot", GREY),
          beard=("long", GREY), brow=GREY, held=h("staff")),
    general("ngo_xuong_xi_vn", "Ngô Xương Xí", steel="#8a8f96", cloth=BLUE, hat=helm("#8a8f96", "#1e1e22", BLUE), beard=("goatee", BLK), held="spear"),
    warrior("dinh_lien_vn", "Đinh Liễn", col=TEAL, belt=GOLD, hat=khan(RED, True), held="sword", boots=bo()),
    lady("duong_van_nga_vn", "Dương Vân Nga", col=RED, sash=GOLD, hat=crown("#d8ad3c", "#2f9a8a")),
    king("dinh_toan_vn", "Đinh Toàn", col=YELLOW, pat=RED, beard=None, hat=circlet()),
    general("le_hoan_vn", "Lê Hoàn", steel="#8a8f96", cloth=PURPLE, hat=helm("#d8ad3c", RED, YELLOW), beard=("goatee", BLK), held="sword"),
    general("pham_cu_lang_vn", "Phạm Cự Lạng", steel="#5a5a5e", cloth=GREEN, hat=helm("#6b6f76", "#3a3d42", GREEN), beard=("full", BLK), held="spear"),
    general("hau_nhan_bao_vn", "Hầu Nhân Bảo", steel="#6b6f76", cloth=RED, hat=steel_cap(), beard=("handlebar", BLK), skin="pale"),
    monk("phap_thuan_vn", "Pháp Thuận", col="#8a5a2a", hat=non_la("#8a5a2a"), beard=("wispy", GREY), brow=GREY),
    mandarin("ly_giac_vn", "Lý Giác", col=BLUE, skin="pale", beard=("goatee", BLK), held=h("scroll", "hand_l")),
    king("le_long_dinh_vn", "Lê Long Đĩnh", col=PURPLE, pat=GOLD, beard=("handlebar", BLK), hat=crown("#d8ad3c", PURPLE), bushy=True),
    king("ly_cong_uan_vn", "Lý Công Uẩn", col=YELLOW, pat=RED, beard=("goatee", BLK)),
    mandarin("dao_cam_moc_vn", "Đào Cam Mộc", col=GREEN, beard=("wispy", BLK), held=h("scroll", "hand_l")),
    monk("van_hanh_vn", "Vạn Hạnh", col=ORANGE, beard=("long", WHITE), brow=WHITE),
    # ---- Акт «Династия Ли»
    king("ly_thai_tong_vn", "Lý Thái Tông", col="#e58f3a", pat=PURPLE, beard=("full", BLK)),
    monk("thien_tue_vn", "Thiền Tuệ", col="#8a4a1a", held=h("book", "hand_l")),
    mandarin("omen_courtier_vn", "Придворный сановник", col=PURPLE, age="old", beard=("wispy", GREY), brow=GREY),
    warrior("pillar_builder_vn", "Зодчий", col="#4a5a6a", belt="#d8c7a0", hat=khan("#7a5232"), held="pickaxe"),
    king("ly_thanh_tong_vn", "Lý Thánh Tông", col=RED, pat=GOLD, beard=("full", BLK)),
    lady("y_lan_vn", "Ỷ Lan", col=GREEN, sash=YELLOW, hat=khan("#2a2a2e")),
    chief("che_cu_vn", "Chế Củ", col=ORANGE, sash=PURPLE, hat=turban("#d8ad3c", RED), hair=None, beard=("full", BLK), skin="dark"),
    general("ly_thuong_kiet_vn", "Lý Thường Kiệt", steel="#b9a26a", cloth=BLUE, hat=helm("#d8ad3c", GOLD, BLUE), held="sword"),
    king("ly_nhan_tong_vn", "Lý Nhân Tông", col=YELLOW, pat=RED, beard=None, hat=circlet()),
    mandarin("le_van_thinh_vn", "Lê Văn Thịnh", col=BLUE, beard=("goatee", BLK), held=h("book", "hand_l")),
    mandarin("ly_dao_thanh_vn", "Lý Đạo Thành", col="#6a3a2a", age="old", beard=("long", WHITE), brow=WHITE),
    warrior("tong_dan_vn", "Tông Đản", col=INDIGO, belt=RED, hat=khan(RED, True), held="saber", beard=("handlebar", BLK), skin="tan", boots=bo()),
    mandarin("to_giam_vn", "Tô Giám", col="#6a3a5a", age="old", beard=("long", GREY), brow=GREY, skin="pale", held=h("sword")),
    mandarin("vuong_an_thach_vn", "Ван Аньши", col=DARK, hat=wings(DARK, "#b8b4b0"), beard=("full", BLK), skin="pale", held=h("scroll", "hand_l")),
    general("quach_quy_vn", "Quách Quỳ", steel="#6b6f76", cloth=RED, age="old", hat=steel_cap("#8a8f96", RED), beard=("full", GREY), brow=GREY, skin="pale"),
    general("trieu_tiet_vn", "Triệu Tiết", steel="#8a8f96", cloth=GREEN, hat=nasal(), beard=("wispy", BLK), skin="pale", held="spear"),
    mandarin("to_hien_thanh_vn", "Tô Hiến Thành", col=BLUE, age="old", beard=("long", GREY), brow=GREY, held=h("sword")),
    lady("chieu_linh_vn", "Chiêu Linh", col=PURPLE, sash=GOLD, hat=crown("#d8ad3c", "#2f9a8a"), age="old", hair=("parted", GREY)),
    king("ly_cao_tong_vn", "Lý Cao Tông", col="#e58f3a", pat=RED, beard=None, hat=crown("#d8ad3c", "#2f9a8a")),
    mandarin("tran_trung_ta_vn", "Trần Trung Tá", col=GREEN, beard=("goatee", BLK), held=h("book", "hand_l")),
    mandarin("vu_tan_duong_vn", "Vũ Tán Đường", col=RED, beard=None, held=h("fan")),
    general("quach_boc_vn", "Quách Bốc", steel="#5a5a5e", cloth=DARK, hat=khan(DARK, True), hair=("topknot", BLK), beard=("full", BLK), bushy=True, held="saber"),
    general("pham_binh_di_vn", "Phạm Bỉnh Di", steel="#b9a26a", cloth=GREEN, beard=("goatee", BLK), held="spear"),
    king("ly_hue_tong_vn", "Lý Huệ Tông", col=TEAL, pat=GOLD, beard=("wispy", BLK), hat=circlet()),
    lady("tran_thi_dung_vn", "Trần Thị Dung", col=PINK, sash=BLUE),
    lady("ly_chieu_hoang_vn", "Lý Chiêu Hoàng", col=YELLOW, sash=RED, hat=crown()),
    # ---- Акт «Династия Чан»
    king("tran_canh_vn", "Trần Cảnh", col="#2f6a9a", pat=GOLD, beard=None),
    general("tran_thu_do_vn", "Trần Thủ Độ", steel="#5a5a5e", cloth=RED, hat=helm("#6b6f76", "#3a3d42", DARK), beard=("full", BLK), bushy=True, held="sword"),
    noble("tran_lieu_vn", "Trần Liễu", col=GREEN, sash=RED, hat=khan(BLK), beard=("goatee", BLK), held=h("sword")),
    general("le_phu_tran_vn", "Lê Phụ Trần", steel="#a9b0b8", cloth=TEAL, hat=helm("#a9b0b8", "#3a3d42", TEAL), held="flag"),
    R("ngot_luong_vn", "Урянхадай", skin="tan", age="old", hair=("long", BLK), beard=("wispy", GREY), brow=GREY, hat=mongol("#6b4a2a", RED),
      outfit=coat("#5a4a3a"), sleeves=sl("#5a4a3a", GOLD), legs=tr("#3a2e28"), boots=bo("#3a2a20"), held=h("saber"), bushy=True),
    king("tran_nhan_tong_vn", "Trần Nhân Tông", col=YELLOW, pat=RED, beard=("goatee", BLK)),
    warrior("tran_quoc_toan_vn", "Trần Quốc Toản", col=RED, belt=GOLD, hat=khan(RED, True), held="flag", boots=bo()),
    general("tran_hung_dao_vn", "Trần Hưng Đạo", steel="#b9a26a", cloth=RED, hat=helm("#d8ad3c", GOLD, RED), beard=("long", BLK), held="sword"),
    king("tran_thanh_tong_vn", "Trần Thánh Tông", col=PURPLE, pat=GOLD, age="old", beard=("long", GREY), brow=GREY),
    R("thoat_hoan_vn", "Thoát Hoan", skin="tan", hair=("long", BLK), beard=("handlebar", BLK), hat=mongol("#8a6a4a", BLUE),
      outfit=armor("#8a8f96", BLUE), sleeves=sl(BLUE, GOLD), boots=bo("#3a2a20"), held=h("saber")),
    R("toa_do_vn", "Toa Đô", skin="tan", hair=("long", BLK), beard=("full", BLK), hat=mongol("#3a2a20", RED), bushy=True,
      outfit=coat("#6a3a2a", GOLD, DARK), sleeves=sl("#6a3a2a", GOLD), legs=tr("#3a2e28"), boots=bo("#3a2a20"), held=h("spear")),
    general("tran_binh_trong_vn", "Trần Bình Trọng", steel="#a9b0b8", cloth=GREEN, hat=khan(GREEN, True), hair=("topknot", BLK), beard=("goatee", BLK), held="spear"),
    noble("tran_ich_tac_vn", "Trần Ích Tắc", col=PURPLE, sash=GOLD, hat=circlet(), beard=("wispy", BLK), held=h("fan")),
    general("tran_khanh_du_vn", "Trần Khánh Dư", steel="#6b6f76", cloth=DARK, hat=non_la(DARK), beard=("goatee", BLK), held="saber"),
    general("truong_van_ho_vn", "Trương Văn Hổ", steel="#8a8f96", cloth=YELLOW, hat=steel_cap(), beard=("wispy", BLK), skin="pale", held=None),
    R("o_ma_nhi_vn", "Ô Mã Nhi", skin="dark", beard=("full", BLK), hat=turban("#f4f1ea", RED), bushy=True,
      outfit=armor("#6b6f76", PURPLE), sleeves=sl(PURPLE, GOLD), boots=bo("#3a2a20"), held=h("saber")),
    general("phan_tiep_vn", "Phàn Tiếp", steel="#5a5a5e", cloth=RED, hat=nasal("#6b6f76"), beard=("wispy", BLK), skin="pale", held="spear"),
    warrior("pham_ngu_lao_vn", "Phạm Ngũ Lão", col="#4a5a3a", belt=YELLOW, hat=khan("#3a2a20"), held="spear"),
    king("tran_anh_tong_vn", "Trần Anh Tông", col=RED, pat=GOLD, beard=None),
    monk("phap_loa_vn", "Pháp Loa", age="young", col=ORANGE),
    monk("huyen_quang_vn", "Huyền Quang", col="#8a4a1a", beard=("wispy", WHITE), brow=WHITE, held=h("book", "hand_l")),
    lady("huyen_tran_vn", "Huyền Trân", col=TEAL, sash=GOLD, cape={"type": "cape", "col": PINK}),
    chief("che_man_vn", "Chế Mân", col=PURPLE, sash=GOLD, hat=turban("#d8ad3c", RED), hair=None, beard=("goatee", BLK), skin="dark"),
    mandarin("tran_khac_chung_vn", "Trần Khắc Chung", col=BLUE, beard=("goatee", BLK), held=h("scroll", "hand_l")),
    R("chu_van_an_vn", "Chu Văn An", age="old", hair=("topknot", WHITE), beard=("long", WHITE), brow=WHITE, hat=khan(BLK),
      outfit={"type": "giao_linh", "col": "#5a5a5e", "trim": "#e9d8a8", "sash": "#3a3a3e"}, sleeves=sl("#5a5a5e"), boots=bo(), held=h("book", "hand_l")),
    king("tran_du_tong_vn", "Trần Dụ Tông", col="#e58f3a", pat=PURPLE, beard=("handlebar", BLK), held=h("fan")),
    mandarin("pham_su_manh_vn", "Phạm Sư Mạnh", col=GREEN, beard=("wispy", BLK)),
    mandarin("le_quat_vn", "Lê Quát", col=RED, beard=None, held=h("scroll", "hand_l")),
    R("che_bong_nga_vn", "Chế Bồng Nga", skin="dark", beard=("full", BLK), hat=turban(RED, "#d8ad3c"), bushy=True,
      outfit=armor("#b9a26a", ORANGE), sleeves=sl(ORANGE, GOLD), boots=bo("#3a2a20"), held=h("sword")),
    king("tran_due_tong_vn", "Trần Duệ Tông", col=YELLOW, pat=RED, beard=("full", BLK), hat=helm("#d8ad3c", GOLD, RED), held=h("sword")),
    mandarin("ho_quy_ly_vn", "Hồ Quý Ly", col=PURPLE, hat=wings(DARK, GOLD), beard=("long", BLK), bushy=True),
    general("tran_khat_chan_vn", "Trần Khát Chân", steel="#a9b0b8", cloth=BLUE, hat=helm("#a9b0b8", "#3a3d42", BLUE), held="spear"),
    king("tran_thuan_tong_vn", "Trần Thuận Tông", col=GREEN, pat=GOLD, beard=("wispy", BLK), hat=circlet()),
    king("tran_thieu_de_vn", "Trần Thiếu Đế", col=RED, pat=GOLD, beard=None),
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
