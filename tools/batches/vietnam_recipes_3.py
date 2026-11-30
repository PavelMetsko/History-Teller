#!/usr/bin/env python3
"""Рецепты фабрики для пачки 3 главы «Вьетнам» (акты «Мин и Lam Sơn», «Поздние Ле и раскол», «Чинь и Нгуен»).

Типажи и помощники — из vietnam_recipes.py; здесь только новые персонажи пачки (le_loi_vn уже есть в пачке 1).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vietnam_recipes import *  # noqa: F401,F403
from vietnam_recipes import R, sl, tr, bo, h, khan, non_la, helm, circlet, crown, wings, SANDALS, BAREFOOT  # noqa: F401
from vietnam_recipes import BLK, GREY, WHITE, BROWN, GOLD, RED, BLUE, GREEN, TEAL, PURPLE, YELLOW  # noqa: F401

INK = "#1e1e22"


def jesuit(id, name, **kw):
    """Иезуит XVII века: чёрная ряса, европейское лицо."""
    d = dict(skin="eu", outfit={"type": "robe", "col": INK, "rope": "#3a3a3e"}, sleeves=sl(INK), boots=bo())
    d.update(kw); return R(id, name, **d)


def khmer_king(id, name, col, sash, **kw):
    """Кхмерский король: смуглая кожа, остроконечная золотая корона, запашное платье."""
    d = dict(skin="tan", hat={"type": "crown", "gold": "#d8ad3c"}, hair=("short", BLK),
             outfit={"type": "giao_linh", "col": col, "trim": GOLD, "sash": sash}, sleeves=sl(col, GOLD), boots=SANDALS)
    d.update(kw); return R(id, name, **d)


RECIPES = [
    # ---- Акт VI · Мин и Lam Sơn
    king("ho_quy_ly_old_vn", "Hồ Quý Ly", col=YELLOW, pat=RED, age="old", beard=("long", WHITE), brow=WHITE),
    general("ho_nguyen_trung_vn", "Hồ Nguyên Trừng", steel="#6b6f76", cloth=GREEN, beard=("goatee", BLK), held="spear"),
    general("truong_phu_vn", "Trương Phụ", steel="#8a8f96", cloth=RED, hat=helm("#8a8f96", INK, INK), beard=("full", BLK),
            skin="pale", held="sword", bushy=True),
    general("moc_thanh_vn", "Mộc Thạnh", steel="#b9a26a", cloth=PURPLE, hat=helm("#d8ad3c", GOLD, PURPLE), beard=("handlebar", BLK),
            skin="pale", held="spear"),
    king("gian_dinh_vn", "Giản Định", col=RED, pat=GOLD, beard=("full", BLK), bushy=True),
    king("trung_quang_vn", "Trùng Quang", col=BLUE, pat=GOLD, beard=None, hat=circlet()),
    general("dang_tat_vn", "Đặng Tất", steel="#b9a26a", cloth=BLUE, age="old", beard=("full", GREY), brow=GREY),
    warrior("dang_dung_vn", "Đặng Dung", col=GREEN, belt=GOLD, held="sword", hat=khan(INK, True), boots=bo()),
    warrior("le_lai_vn", "Lê Lai", col=BLUE, belt=YELLOW, held="saber", beard=("handlebar", BLK), hat=khan("#2f4a7a"), boots=bo()),
    mandarin("ma_ky_vn", "Mã Kỳ", col=PURPLE, beard=None, skin="pale", hat=wings(INK, RED), held=h("fan")),
    general("nguyen_chich_vn", "Nguyễn Chích", steel="#6b6f76", cloth=GREEN, age="old", beard=("wispy", GREY), brow=GREY,
            hat=khan(GREEN, True), hair=("topknot", GREY), held=None),
    general("dinh_le_vn", "Đinh Lễ", steel="#a9b0b8", cloth=PURPLE, held="spear"),
    general("vuong_thong_vn", "Vương Thông", steel="#5a5a5e", cloth=BLUE, hat=helm("#5a5a5e", GOLD, BLUE), beard=("long", BLK),
            skin="pale", held="sword"),
    general("le_sat_vn", "Lê Sát", steel="#6b6f76", cloth=RED, beard=("full", BLK), held="saber", bushy=True),
    warrior("tran_luu_vn", "Trần Lựu", col="#6a5a3a", belt=GREEN, hat=non_la(GREEN), held="spear", beard=("goatee", BLK)),
    general("lieu_thang_vn", "Liễu Thăng", steel="#d8b95a", cloth=YELLOW, hat=helm("#d8ad3c", RED, RED), beard=("handlebar", BLK),
            skin="pale", held="sword", cape={"type": "cape", "col": RED}),
    mandarin("nguyen_trai_vn", "Nguyễn Trãi", col=BLUE, beard=("wispy", GREY), held=h("scroll", "hand_l")),
    king("tran_cao_vn", "Trần Cảo", col=PURPLE, pat=GOLD, beard=None, hat=circlet("#e9d8a8")),
    # ---- Акт VII · Поздние Ле и раскол
    king("le_thai_tong_vn", "Lê Thái Tông", col=YELLOW, pat=RED, beard=None),
    lady("nguyen_thi_lo_vn", "Nguyễn Thị Lộ", col=GREEN, sash="#e9d8a8", hat=khan("#2a2a2e"), held=h("book", "hand_l")),
    lady("nguyen_thi_anh_vn", "Nguyễn Thị Anh", col=PURPLE, sash=GOLD, hat=crown("#d8ad3c", PURPLE)),
    noble("le_nghi_dan_vn", "Lê Nghi Dân", col=INK, sash=RED, hat=khan(RED, True), beard=("goatee", BLK), held=h("sword")),
    king("le_nhan_tong_vn", "Lê Nhân Tông", col=RED, pat=GOLD, beard=None, hat=circlet()),
    general("nguyen_xi_vn", "Nguyễn Xí", steel="#8a8f96", cloth=GREEN, age="old", beard=("long", WHITE), brow=WHITE),
    king("le_thanh_tong_vn", "Lê Thánh Tông", col=YELLOW, pat=BLUE, beard=("goatee", BLK), held=h("scroll", "hand_l")),
    chief("tra_toan_vn", "Trà Toàn", col="#c9772a", sash=TEAL, hat=crown("#d8ad3c", "#2f9a8a"), hair=("short", BLK),
          beard=("full", BLK), skin="dark", held=h("spear")),
    general("bo_tri_tri_vn", "Bô Trì Trì", steel="#b98a4a", cloth=TEAL, hat={"type": "turban", "col": RED, "jewel": GOLD},
            beard=("goatee", BLK), skin="dark", held="saber"),
    mandarin("hong_duc_judge_vn", "Судья", col=RED, beard=("wispy", GREY), held=h("book", "hand_l")),
    countrywoman("hong_duc_widow_vn", "Вдова", robe="#ece8e2", sash="#b8b4b0", hat=khan("#ece8e2")),
    noble("hong_duc_kinsman_vn", "Племянник покойного", col="#6a4a2a", sash=GREEN, hat=khan(INK), beard=("handlebar", BLK), held=h("fan")),
    mandarin("than_nhan_trung_vn", "Thân Nhân Trung", col=PURPLE, age="old", beard=("long", WHITE), brow=WHITE),
    mandarin("ngo_si_lien_vn", "Ngô Sĩ Liên", col=GREEN, age="old", beard=("wispy", GREY), brow=GREY, held=h("book", "hand_l")),
    mandarin("luong_the_vinh_vn", "Lương Thế Vinh", col=BLUE, beard=None, held=h("scroll")),
    general("mac_dang_dung_vn", "Mạc Đăng Dung", steel="#3a3d42", cloth=PURPLE, hat=helm("#3a3d42", GOLD, PURPLE), beard=("full", BLK),
            held="saber", bushy=True),
    king("le_cung_hoang_vn", "Lê Cung Hoàng", col=YELLOW, pat=RED, beard=None, hat=circlet()),
    lady("le_dowager_vn", "Вдовствующая императрица", col="#ece8e2", sash=GOLD, age="old", hair=("parted", GREY),
         hat={"type": "veil", "col": "#f4f1ea", "band": "#d8ad3c"}),
    king("mac_dang_doanh_vn", "Mạc Đăng Doanh", col=TEAL, pat=GOLD, beard=("goatee", BLK)),
    general("nguyen_kim_vn", "Nguyễn Kim", steel="#b9a26a", cloth=RED, age="old", beard=("full", GREY), brow=GREY, held="sword"),
    king("le_trang_tong_vn", "Lê Trang Tông", col=YELLOW, pat=GREEN, beard=("wispy", BLK)),
    general("trinh_kiem_vn", "Trịnh Kiểm", steel="#8a8f96", cloth=BLUE, beard=("goatee", BLK), held="saber"),
    noble("duong_chap_nhat_vn", "Dương Chấp Nhất", col="#3a5a4a", sash="#d8c7a0", hat=khan("#3a2a20"), beard=("handlebar", BLK)),
    general("nguyen_hoang_vn", "Nguyễn Hoàng", steel="#b9a26a", cloth=GREEN, hat=khan(GREEN, True), hair=("topknot", BLK),
            beard=("full", BLK), held="sword"),
    noble("nguyen_binh_khiem_vn", "Nguyễn Bỉnh Khiêm", col="#b8b4b0", sash="#5a5a5e", age="old", hat=khan("#5a5a5e"),
          hair=("topknot", WHITE), beard=("long", WHITE), brow=WHITE, held=h("staff"), boots=SANDALS),
    noble("nguyen_phuc_nguyen_vn", "Nguyễn Phúc Nguyên", col=PURPLE, sash=GOLD, hat=khan(GOLD), beard=("goatee", BLK)),
    general("trinh_tung_vn", "Trịnh Tùng", steel="#5a5a5e", cloth=RED, hat=helm("#5a5a5e", GOLD, RED), beard=("full", BLK), held="sword"),
    king("mac_mau_hop_vn", "Mạc Mậu Hợp", col=GREEN, pat=GOLD, beard=("wispy", BLK)),
    king("le_the_tong_vn", "Lê Thế Tông", col=YELLOW, pat=RED, beard=None),
    noble("mac_kinh_cung_vn", "Mạc Kính Cung", col=INK, sash=TEAL, hat=khan(TEAL, True), beard=("goatee", BLK), held=h("spear")),
    # ---- Акт VIII · Чинь и Нгуен
    lady("ngoc_hoa_vn", "Ngọc Hoa", col="#e58fa5", sash=GOLD),
    R("araki_sotaro_vn", "Араки Сотаро", skin="pale", hair=("topknot", BLK),
      outfit={"type": "giao_linh", "col": "#2a3a5a", "trim": "#f1ece2", "sash": "#f1ece2"}, sleeves=sl("#2a3a5a"),
      boots=SANDALS, held=h("saber", "hand_l")),
    R("nihon_headman_vn", "Староста японского квартала", skin="pale", age="old", hair=("topknot", GREY), beard=("wispy", GREY), brow=GREY,
      outfit={"type": "giao_linh", "col": "#6a5a4a", "trim": "#1e1e22", "sash": "#1e1e22"}, sleeves=sl("#6a5a4a"),
      boots=SANDALS, held=h("fan")),
    lady("ngoc_van_vn", "Ngọc Vạn", col=GREEN, sash=GOLD),
    khmer_king("chey_chettha_vn", "Чей Четта II", col="#c9772a", sash=RED),
    R("siam_envoy_vn", "Посол Сиама", skin="tan", hat={"type": "qing", "col": "#f1ece2", "tassel": GOLD}, beard=("handlebar", BLK),
      outfit={"type": "giao_linh", "col": "#f1ece2", "trim": GOLD, "sash": GOLD}, sleeves=sl("#f1ece2", GOLD), boots=SANDALS,
      held=h("scroll")),
    noble("dao_duy_tu_vn", "Đào Duy Từ", col="#6a4a2a", sash="#d8c7a0", age="old", hat=khan(INK), hair=("topknot", GREY),
          beard=("wispy", GREY), brow=GREY, held=h("scroll", "hand_l")),
    king("trinh_trang_vn", "Trịnh Tráng", col="#7a2a2a", pat=GOLD, beard=("full", BLK), hat=crown("#d8ad3c", INK), bushy=True),
    general("nguyen_huu_dat_vn", "Nguyễn Hữu Dật", steel="#a9b0b8", cloth=TEAL, beard=("goatee", BLK), held="saber"),
    jesuit("de_pina_vn", "Франсишку де Пина", hair=("short", BROWN), beard=("goatee", BROWN), brow=BROWN, held=h("book", "hand_l")),
    jesuit("de_rhodes_vn", "Александр де Род", age="old", hair=("receding", "#3a2a20"), beard=("long", "#3a2a20"), brow="#3a2a20",
           hat={"type": "wide", "col": INK, "feather": INK}, held=h("cross")),
    peasant("catechist_vn", "Вьетнамский катехист", col="#f1ece2", hat=khan(INK), held=h("scroll"), boots=SANDALS),
    R("rome_printer_vn", "Римский печатник", skin="eu", hair=("curly", "#8a5a34"), beard=("handlebar", "#8a5a34"), brow="#8a5a34",
      hat={"type": "beret", "col": "#7a2a2a", "feather": ""}, outfit={"type": "doublet", "col": "#5a4434", "trim": "#d8c7a0", "chain": False},
      sleeves=sl("#e9e0cc"), legs=tr("#3a2e28"), boots=bo("#5a3a22"), held=h("book")),
    general("trinh_tac_vn", "Trịnh Tạc", steel="#3a3d42", cloth=INK, hat=helm("#d8ad3c", GOLD, INK), age="old", beard=("long", GREY),
            brow=GREY, held="sword"),
    noble("nguyen_phuc_tan_vn", "Nguyễn Phúc Tần", col=RED, sash=GOLD, hat=khan(GOLD), beard=("full", BLK)),
    general("nguyen_phuc_hiep_vn", "Nguyễn Phúc Hiệp", steel="#d8b95a", cloth=YELLOW, hat=circlet(), hair=("topknot", BLK), held="spear"),
    noble("nguyen_phuc_chu_vn", "Nguyễn Phúc Chu", col="#c9772a", sash=PURPLE, hat=khan(PURPLE), beard=("goatee", BLK)),
    general("nguyen_huu_canh_vn", "Nguyễn Hữu Cảnh", steel="#b9a26a", cloth=BLUE, beard=("goatee", BLK), held="saber"),
    mandarin("tran_thuong_xuyen_vn", "Trần Thượng Xuyên", col=RED, beard=("long", BLK), skin="pale", held=h("sword")),
    noble("mac_cuu_vn", "Mạc Cửu", col=TEAL, sash="#e9d8a8", skin="pale", age="old", hair=("topknot", GREY),
          hat={"type": "cap", "col": INK, "fur": ""}, beard=("wispy", GREY), brow=GREY, held=h("fan")),
    khmer_king("ang_sor_vn", "Чей Четта IV (Анг Сор)", col="#8a4a1a", sash=GOLD, beard=("handlebar", BLK)),
    lady("doan_thi_diem_vn", "Đoàn Thị Điểm", col="#3a5a8a", sash="#e9d8a8", hat=khan("#2a2a2e"), held=h("book", "hand_l")),
    noble("dang_tran_con_vn", "Đặng Trần Côn", col="#5a5a5e", sash="#d8c7a0", hat=khan(INK), beard=("wispy", BLK), held=h("scroll")),
    mandarin("nguyen_kieu_vn", "Nguyễn Kiều", col=GREEN, beard=("goatee", BLK)),
    mandarin("truong_phuc_loan_vn", "Trương Phúc Loan", col=PURPLE, age="old", beard=("walrus", GREY), brow=GREY, held=h("fan"), bushy=True),
    king("nguyen_phuc_khoat_vn", "Nguyễn Phúc Khoát", col=YELLOW, pat=RED, age="old", beard=("goatee", GREY), brow=GREY),
    noble("nguyen_phuc_luan_vn", "Nguyễn Phúc Luân", col=BLUE, sash=GOLD, hat=khan(INK), beard=("goatee", BLK)),
    king("phuc_thuan_boy_vn", "Nguyễn Phúc Thuần", col=RED, pat=GOLD, beard=None, hat=circlet()),
]

if __name__ == "__main__":
    ids = [r["id"] for r in RECIPES]
    assert len(set(ids)) == len(ids), "дубль id рецепта"
    print(" ".join(ids))
