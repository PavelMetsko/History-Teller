#!/usr/bin/env python3
"""Глава «Вьетнам», пачка 4: акты «Тэйшоны» (1771–1802) и «Империя Нгуен» (1802–1855), 14 уровней.

    python3 tools/batches/vietnam_4.py [repo_root]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vietnam_common import Batch, C, beat, bait, flag, nflag, PARLEY, BATTLE  # noqa: F401

b = Batch()
T, N = 9, 10   # номера актов

# ======================================================================= Акт IX · Тэйшоны
# ---------------------------------------------------------------- tay_son_cage_vn (1771–1773)
b.chars(C("nguyen_nhac_vn", "Nguyễn Nhạc", "🔥"), C("nguyen_hue_vn", "Nguyễn Huệ (Quang Trung)", "🐎"),
        C("nguyen_lu_vn", "Nguyễn Lữ", "🌾"), C("truong_van_hien_vn", "Учитель Trương Văn Hiến", "📚"),
        C("nguyen_khac_tuyen_vn", "Наместник Nguyễn Khắc Tuyên", "🏯"))
b.beats(
    beat("hien_prophecy_vn", "Пророчество учителя", "📚", "выслушать совет", "a", "codex_book",
         "Учитель напоминает старшему из братьев пророчество: «На западе поднимется восстание, на севере оно победит»",
         [("truong_van_hien_vn", "учитель"), ("nguyen_nhac_vn", "ученик", None, ["clerk_vn"])], [(1, "called_vn")]),
    beat("tay_son_banner_vn", "Красное знамя в горах An Khê", "🚩", "поднять восстание", "c", "barons_muster",
         "Три брата уходят в горы и собирают войско — против всесильного регента",
         [("nguyen_nhac_vn", "старший брат", ["called_vn"]), ("nguyen_hue_vn", "брат"), ("nguyen_lu_vn", "брат")],
         [(0, "rose_vn")]),
    beat("quy_nhon_cage_vn", "Пленник в клетке", "🪤", "войти в город пленником", "p", "arrest_d",
         "Вождя привозят в город в клетке как пойманного мятежника; ночью он выходит и открывает ворота",
         [("nguyen_nhac_vn", "«пленник»", ["rose_vn"], ["repulsed_vn"]), ("nguyen_khac_tuyen_vn", "наместник")],
         [(0, "city_vn"), (1, "away")]),
    beat("quy_nhon_storm_vn", "Штурмовать Quy Nhơn в лоб", "⚔️", "идти на стены", "d", "breach_wall",
         "Горцы с копьями и ножами бросаются на городские стены и пушки",
         [("nguyen_nhac_vn", "вождь", ["rose_vn"]), ("nguyen_khac_tuyen_vn", "наместник")], [(0, "repulsed_vn")]),
    beat("van_don_clerk_vn", "Вернуться к податным книгам", "🧾", "служить дальше", "p", "empty_treasury",
         "Сборщик податей решает не искушать судьбу и остаётся при должности",
         [("nguyen_nhac_vn", "сборщик податей")], [(0, "clerk_vn")]),
)
b.level("tay_son_cage_vn", 910, T, "t", "quy_nhon_cage_vn", 3,
        ["hien_prophecy_vn", "tay_son_banner_vn", "quy_nhon_cage_vn", "quy_nhon_storm_vn", "van_don_clerk_vn"],
        ["nguyen_nhac_vn", "nguyen_hue_vn", "nguyen_lu_vn", "truong_van_hien_vn", "nguyen_khac_tuyen_vn"], {}, [],
        [flag("nguyen_nhac_vn", "city_vn"), nflag("nguyen_nhac_vn", "repulsed_vn"), nflag("nguyen_nhac_vn", "clerk_vn")],
        [("hien_prophecy_vn", ["truong_van_hien_vn", "nguyen_nhac_vn"]),
         ("tay_son_banner_vn", ["nguyen_nhac_vn", "nguyen_hue_vn", "nguyen_lu_vn"]),
         ("quy_nhon_cage_vn", ["nguyen_nhac_vn", "nguyen_khac_tuyen_vn"])], "simplification")
b.text("tay_son_cage_vn", "Вождь в клетке",
       "Три брата поднимают восстание в горах Tây Sơn, и старший въезжает во вражеский город пленником в клетке",
       "Стены Quy Nhơn снаружи не взять. Но пленника в город внесут сами — если к тому времени в горах уже стоит войско.",
       "1771 год. Югом правят лорды Нгуен, а за малолетнего правителя всем распоряжается регент Trương Phúc Loan: налоги растут, деньги дешевеют. В деревне Tây Sơn живут три брата — Nguyễn Nhạc, торговец бетелем и сборщик податей, Nguyễn Huệ и Nguyễn Lữ.",
       "В 1771 году братья ушли в горы An Khê и подняли восстание — против регента, а не против династии: поначалу они обещали вернуть власть законному принцу. Испанский миссионер Diego de Jumilla записал, что повстанцы отбирали добро у богатых и раздавали бедным. По преданию, их учитель Trương Văn Hiến напомнил братьям пророчество: «На западе поднимется восстание, на севере оно победит» — а Tây Sơn и значит «Западные горы». В 1773 году, как рассказывает хроника Нгуенов, Nhạc велел посадить себя в клетку и сдать наместнику Quy Nhơn как пойманного мятежника; ночью он выбрался, открыл ворота, и Nguyễn Khắc Tuyên бежал. Хронику писали победители Тэйшонов, так что в подробностях можно сомневаться, — но город действительно пал почти без боя. Через пятнадцать лет один из братьев, Huệ, станет императором.",
       "«Đại Nam chính biên liệt truyện» (раздел о Тэйшонах); George Dutton, «The Tây Sơn Uprising» (2006)")

# ---------------------------------------------------------------- nguyen_anh_escape_vn (1777) ⚠️
b.chars(C("nguyen_anh_vn", "Nguyễn Ánh (Gia Long)", "👑"), C("dinh_vuong_thuan_vn", "Правитель Nguyễn Phúc Thuần", "🏵️"),
        C("nguyen_phuc_duong_vn", "Nguyễn Phúc Dương", "🎗️"))
b.beats(
    beat("two_lords_gia_dinh_vn", "Два правителя в Gia Định", "⚖️", "разделить власть", "c", "council_b",
         "Бежавший на юг двор сажает рядом с правителем его племянника — «нового правителя»",
         [("dinh_vuong_thuan_vn", "дядя"), ("nguyen_phuc_duong_vn", "племянник")], [(1, "co_ruler_vn")]),
    beat("gia_dinh_1777_vn", "Флот Тэйшонов берёт Gia Định", "⛵", "взять юг", "d", "harbor",
         "Тэйшоны занимают Gia Định; оба правителя схвачены и казнены",
         [("nguyen_hue_vn", "полководец Тэйшонов"), ("dinh_vuong_thuan_vn", "правитель"),
          ("nguyen_phuc_duong_vn", "новый правитель", ["co_ruler_vn"])],
         [(1, "dead"), (2, "dead"), (0, "took_south_vn")]),
    beat("anh_returns_vn", "Флот уходит — принц возвращается", "🏝️", "выйти из укрытия", "a", "black_river",
         "Главные силы победителя уходят на север; уцелевший принц собирает сторонников и возвращается в Gia Định",
         [("nguyen_hue_vn", "уводит флот", ["took_south_vn"]), ("nguyen_anh_vn", "выходит из укрытия", None, ["caught_vn", "away"])],
         [(1, "commander_vn")]),
    beat("stay_with_uncle_vn", "Остаться при дяде до конца", "🫱", "не покидать правителя", "p", "night_flight",
         "Юноша решает разделить судьбу старших — и попадает в плен вместе с ними",
         [("nguyen_anh_vn", "племянник"), ("dinh_vuong_thuan_vn", "правитель")], [(0, "caught_vn")]),
    (bait("anh_siam_flight_vn", "Уплыть за море, в Сиам", "v_flee", 1, "exile_road", ["беглец"]), None),
)
b.RU = [r for r in b.RU if r]
b.level("nguyen_anh_escape_vn", 920, T, "t", "anh_returns_vn", 3,
        ["two_lords_gia_dinh_vn", "gia_dinh_1777_vn", "anh_returns_vn", "stay_with_uncle_vn", "anh_siam_flight_vn"],
        ["nguyen_anh_vn", "nguyen_hue_vn", "dinh_vuong_thuan_vn", "nguyen_phuc_duong_vn"], {}, [],
        [flag("nguyen_anh_vn", "commander_vn"), nflag("nguyen_anh_vn", "caught_vn"), nflag("nguyen_anh_vn", "away")],
        [("two_lords_gia_dinh_vn", ["dinh_vuong_thuan_vn", "nguyen_phuc_duong_vn"]),
         ("gia_dinh_1777_vn", ["nguyen_hue_vn", "dinh_vuong_thuan_vn", "nguyen_phuc_duong_vn"]),
         ("anh_returns_vn", ["nguyen_hue_vn", "nguyen_anh_vn"])], "simplification")
b.text("nguyen_anh_escape_vn", "Последний из рода",
       "Тэйшоны берут Gia Định, оба правителя Нгуен гибнут — но пятнадцатилетний племянник ускользает и возвращается",
       "Его спасает не бой и не дальнее бегство. Нужно не попасться вместе со старшими — и дождаться, пока флот победителя уйдёт.",
       "1777 год. Старую столицу лордов Нгуен, Phú Xuân, заняли северяне Чинь; правитель Nguyễn Phúc Thuần бежал на дальний юг, в Gia Định. С ним племянники — Nguyễn Phúc Dương и пятнадцатилетний Nguyễn Ánh. С моря подходит флот Тэйшонов.",
       "В 1776 году в Gia Định власть разделили: Nguyễn Phúc Dương стал «новым правителем», а его дядя Thuần — «верховным». Двоевластие не помогло: в 1777 году войско Тэйшонов, которое вели Nguyễn Lữ и Nguyễn Huệ, взяло Gia Định, и осенью оба правителя были схвачены и казнены. Дом, правивший югом больше двух столетий, почти пресёкся. Nguyễn Ánh спасся — придворная хроника уверяет, что путь его лодке трижды преграждал крокодил, уводя от засады, — и укрылся на острове Thổ Chu. Когда главные силы Тэйшонов ушли, он вернулся, собрал сторонников и отбил Sài Gòn; в 1778 году шестнадцатилетнего принца провозгласили главнокомандующим. Сторонники Нгуенов видели в этом чудесное спасение законного наследника, сторонники Тэйшонов — конец дома, который довёл страну до восстания. Война между ними продлится ещё четверть века.",
       "«Đại Nam thực lục»; K. W. Taylor, «A History of the Vietnamese» (2013)")

# ---------------------------------------------------------------- rach_gam_vn (1785)
b.chars(C("chieu_tang_vn", "Сиамский принц Chiêu Tăng", "⛵"), C("chieu_suong_vn", "Сиамский принц Chiêu Sương", "🐘"))
b.beats(
    beat("bangkok_request_vn", "Проситель при сиамском дворе", "🙏", "просить войско", "a", "court_present",
         "Изгнанник просит у Сиама флот, чтобы вернуть себе юг",
         [("nguyen_anh_vn", "проситель"), ("chieu_tang_vn", "сиамский принц")], [(1, "allied_vn")]),
    beat("siam_fleet_delta_vn", "Триста кораблей в дельте Меконга", "⛵", "идти вверх по реке", "d", "line_of_battle_a",
         "Сиамский флот занимает запад дельты и идёт к Mỹ Tho; солдаты грабят деревни",
         [("chieu_tang_vn", "командующий", ["allied_vn"]), ("chieu_suong_vn", "второй принц")], [(0, "advancing_vn")]),
    beat("my_tho_ambush_vn", "Ночь между Rạch Gầm и Xoài Mút", "🌙", "заманить в засаду", "d", "black_river",
         "Притворное отступление выманивает флот в узкое место реки — к островам, где ждут лодки и пушки",
         [("nguyen_hue_vn", "полководец", None, ["sunk_vn", "walled_vn"]), ("chieu_tang_vn", "командующий флотом", ["advancing_vn"])],
         [(0, "won_vn"), (1, "routed_vn")]),
    beat("wide_water_battle_vn", "Встретить флот на широкой воде", "🌊", "дать бой борт к борту", "p", "harbor",
         "Он выводит свои лодки против трёхсот кораблей там, где им есть где развернуться",
         [("nguyen_hue_vn", "полководец"), ("chieu_suong_vn", "сиамский принц")], [(0, "sunk_vn")]),
    beat("gia_dinh_walls_wait_vn", "Ждать за стенами Gia Định", "🧱", "запереться", "p", "camp_walls_m",
         "Он запирается в городе и отдаёт врагу реку — а с ней всю дельту",
         [("nguyen_hue_vn", "полководец")], [(0, "walled_vn")]),
)
b.level("rach_gam_vn", 930, T, "b", "my_tho_ambush_vn", 3,
        ["bangkok_request_vn", "siam_fleet_delta_vn", "my_tho_ambush_vn", "wide_water_battle_vn", "gia_dinh_walls_wait_vn"],
        ["nguyen_hue_vn", "chieu_tang_vn", "chieu_suong_vn", "nguyen_anh_vn"], {}, [],
        [flag("nguyen_hue_vn", "won_vn"), nflag("nguyen_hue_vn", "sunk_vn"), nflag("nguyen_hue_vn", "walled_vn")],
        [("bangkok_request_vn", ["nguyen_anh_vn", "chieu_tang_vn"]), ("siam_fleet_delta_vn", ["chieu_tang_vn", "chieu_suong_vn"]),
         ("my_tho_ambush_vn", ["nguyen_hue_vn", "chieu_tang_vn"])], "fact")
b.text("rach_gam_vn", "Засада на реке Mỹ Tho",
       "Nguyễn Ánh приводит на юг сиамский флот, а Nguyễn Huệ заманивает его в засаду между Rạch Gầm и Xoài Mút",
       "Триста кораблей не остановить ни стенами, ни боем на широкой воде. Пусть флот сам войдёт туда, где ему не развернуться.",
       "1784 год. Разбитый Тэйшонами Nguyễn Ánh живёт в Бангкоке и просит помощи у короля Сиама. Тот даёт флот и войско под началом двух принцев — вьетнамские хроники зовут их Chiêu Tăng и Chiêu Sương.",
       "По вьетнамским хроникам, Сиам послал 20 тысяч человек и 300 кораблей; сиамские источники называют меньшие числа. За несколько месяцев союзники заняли запад дельты Меконга, но сиамские солдаты грабили население — на это жаловался и сам Nguyễn Ánh. В ночь на 20 января 1785 года Nguyễn Huệ притворным отступлением выманил флот на участок реки Mỹ Tho между протоками Rạch Gầm и Xoài Mút, где у островов в засаде стояли его лодки и пушки. К утру флота не стало; домой, по хроникам, вернулись лишь несколько тысяч человек — пешком, через Камбоджу. Nguyễn Ánh снова бежал в Бангкок. Во Вьетнаме эту ночь ставят в один ряд с победами на реке Bạch Đằng.",
       "«Đại Nam thực lục»; George Dutton, «The Tây Sơn Uprising» (2006)")

# ---------------------------------------------------------------- north_march_wedding_vn (1786)
b.chars(C("nguyen_huu_chinh_vn", "Nguyễn Hữu Chỉnh", "🦅"), C("le_hien_tong_vn", "Император Lê Hiển Tông", "👴"),
        C("le_ngoc_han_vn", "Принцесса Lê Ngọc Hân", "🌸"), C("trinh_khai_vn", "Правитель Trịnh Khải", "🗡️"))
b.beats(
    beat("chinh_counsel_vn", "Совет перебежчика", "🦅", "идти дальше на север", "a", "court_whisper",
         "Перебежчик с севера подсказывает лозунг: «Поддержать Lê, уничтожить Чинь» — и дорогу на Thăng Long",
         [("nguyen_huu_chinh_vn", "советчик"), ("nguyen_hue_vn", "полководец", None, ["halted_vn"])], [(1, "north_vn")]),
    beat("thang_long_1786_vn", "Флот на Красной реке", "⚔️", "свергнуть дом Чинь", "d", "open_battle_s",
         "Тэйшоны входят в Thăng Long; последний сильный правитель Чинь бежит, схвачен и кончает с собой",
         [("nguyen_hue_vn", "полководец", ["north_vn"]), ("trinh_khai_vn", "правитель Чинь")], [(1, "dead"), (0, "master_vn")]),
    beat("le_court_wedding_vn", "Власть — императору, дочь — победителю", "💍", "вернуть власть и жениться", "c", "polish_wedding",
         "Победитель возвращает императору власть над страной, а тот отдаёт ему в жёны дочь",
         [("le_hien_tong_vn", "император"), ("nguyen_hue_vn", "победитель", ["master_vn"], ["throne_vn"]),
          ("le_ngoc_han_vn", "принцесса")], [(1, "son_in_law_vn"), (2, "wed_vn")]),
    beat("take_throne_1786_vn", "Сесть на трон самому", "👑", "объявить себя государем", "p", "coronation_b",
         "Столица в его руках — зачем ему старый император?",
         [("nguyen_hue_vn", "победитель", ["master_vn"])], [(0, "throne_vn")]),
    beat("halt_phu_xuan_vn", "Остановиться в Phú Xuân, как велел брат", "✋", "выполнить приказ", "p", "fort_t",
         "Старший брат велел взять Phú Xuân и не идти дальше",
         [("nguyen_hue_vn", "полководец")], [(0, "halted_vn")]),
)
b.level("north_march_wedding_vn", 940, T, "c", "le_court_wedding_vn", 3,
        ["chinh_counsel_vn", "thang_long_1786_vn", "le_court_wedding_vn", "take_throne_1786_vn", "halt_phu_xuan_vn"],
        ["nguyen_hue_vn", "nguyen_huu_chinh_vn", "le_hien_tong_vn", "le_ngoc_han_vn", "trinh_khai_vn"], {}, [],
        [flag("nguyen_hue_vn", "son_in_law_vn"), nflag("nguyen_hue_vn", "throne_vn"), nflag("nguyen_hue_vn", "halted_vn")],
        [("chinh_counsel_vn", ["nguyen_huu_chinh_vn", "nguyen_hue_vn"]), ("thang_long_1786_vn", ["nguyen_hue_vn", "trinh_khai_vn"]),
         ("le_court_wedding_vn", ["le_hien_tong_vn", "nguyen_hue_vn", "le_ngoc_han_vn"])], "fact")
b.text("north_march_wedding_vn", "Зять императора",
       "Nguyễn Huệ идёт на север, свергает дом Чинь, возвращает власть императору Lê — и женится на его дочери",
       "Он пришёл «помочь дому Lê», а не занять его место. И зашёл дальше, чем разрешал старший брат.",
       "1786 год. Nguyễn Huệ только что взял Phú Xuân — дальше приказ старшего брата идти не велит. Но при нём перебежчик с севера, Nguyễn Hữu Chỉnh: там голод и смута, а императоры Lê уже больше двух веков лишь украшение при правителях Чинь.",
       "Nguyễn Hữu Chỉnh предложил лозунг «Поддержать Lê, уничтожить Чинь», и Huệ, не дожидаясь разрешения брата, повёл флот на север. 21 июля 1786 года он вошёл в Thăng Long; Trịnh Khải бежал, был схвачен и покончил с собой. Huệ явился к императору Lê Hiển Tông, которому шёл семидесятый год, и вернул ему власть над страной; император дал победителю титул и руку шестнадцатилетней дочери Lê Ngọc Hân. Через несколько дней старик умер — он просидел на троне 46 лет и почти ни дня не правил сам. Встревоженный Nguyễn Nhạc примчался на север и увёл брата домой. Придворные сцены мы знаем главным образом по «Hoàng Lê nhất thống chí» — историческому роману, написанному современниками событий.",
       "«Hoàng Lê nhất thống chí»; «Khâm định Việt sử thông giám cương mục»")

# ---------------------------------------------------------------- versailles_treaty_vn (1787)
b.chars(C("pigneau_vn", "Епископ Pigneau de Béhaine", "✝️"), C("prince_canh_vn", "Принц Cảnh", "👦"),
        C("louis_xvi_vn", "Людовик XVI", "⚜️"), C("montmorin_vn", "Министр Montmorin", "🖋️"))
b.beats(
    beat("entrust_prince_vn", "Сын и печать — епископу", "🤲", "доверить сына", "a", "harbor",
         "Отец отдаёт епископу четырёхлетнего наследника и государственную печать: просить помощи за морем",
         [("nguyen_anh_vn", "отец"), ("pigneau_vn", "епископ", None, ["solo_vn"]), ("prince_canh_vn", "сын")], [(1, "envoy_vn")]),
    beat("versailles_audience_vn", "Приём в Версале", "⚜️", "представить принца", "c", "throne",
         "Король принимает епископа и маленького принца в восточном наряде — двор в восторге",
         [("louis_xvi_vn", "король"), ("pigneau_vn", "посланник", ["envoy_vn"])], [(1, "heard_vn")]),
    beat("treaty_1787_vn", "Договор 28 ноября", "🖋️", "подписать союз", "c", "concordat_table",
         "Министр и епископ подписывают договор: корабли и солдаты в обмен на порт и остров",
         [("montmorin_vn", "министр", None, ["refused_vn"]), ("pigneau_vn", "епископ", ["heard_vn"])], [(1, "treaty_vn")]),
    beat("bishop_alone_vn", "Плыть одному, без принца", "⛵", "не рисковать ребёнком", "p", "exile_road",
         "Епископ жалеет ребёнка и едет один — миссионер без полномочий и без наследника",
         [("pigneau_vn", "епископ")], [(0, "solo_vn")]),
    beat("empty_coffers_vn", "«Казна пуста»", "🪙", "отказать просителю", "p", "empty_treasury",
         "Министр докладывает королю: денег на заморские походы нет",
         [("montmorin_vn", "министр"), ("louis_xvi_vn", "король")], [(0, "refused_vn")]),
)
b.level("versailles_treaty_vn", 950, T, "c", "versailles_audience_vn", 3,
        ["entrust_prince_vn", "versailles_audience_vn", "treaty_1787_vn", "bishop_alone_vn", "empty_coffers_vn"],
        ["nguyen_anh_vn", "pigneau_vn", "prince_canh_vn", "louis_xvi_vn", "montmorin_vn"], {}, [],
        [flag("pigneau_vn", "treaty_vn"), nflag("pigneau_vn", "solo_vn"), nflag("montmorin_vn", "refused_vn")],
        [("entrust_prince_vn", ["nguyen_anh_vn", "pigneau_vn", "prince_canh_vn"]),
         ("versailles_audience_vn", ["louis_xvi_vn", "pigneau_vn"]), ("treaty_1787_vn", ["montmorin_vn", "pigneau_vn"])], "fact")
b.text("versailles_treaty_vn", "Принц в Версале",
       "Епископ везёт маленького сына Nguyễn Ánh во Францию и подписывает с королём союзный договор",
       "Одному епископу в Версале не поверят: нужны полномочия от отца и живой наследник рядом. А отказать может не только король.",
       "1784 год. Nguyễn Ánh разбит и ищет помощи где только можно. Рядом с ним — французский миссионер Pierre Pigneau de Béhaine, епископ Адранский, давний друг и советник. У Ánh есть четырёхлетний сын, принц Cảnh.",
       "Nguyễn Ánh отдал епископу сына и государственную печать. Дорога заняла больше двух лет: в феврале 1787 года они добрались до Франции, в мае Людовик XVI принял их в Версале. 28 ноября 1787 года министр Montmorin и Pigneau подписали договор: Франция обещала четыре фрегата и около 1650 солдат в обмен на порт Tourane (Đà Nẵng), остров Poulo Condore (Côn Lôn) и торговые привилегии. Исполнен он не был: накануне революции казна была пуста, решение оставили губернатору Пондишери, и тот отказал. Тогда епископ на частные деньги купил оружие, нанял добровольцев и в 1789 году вернулся к Nguyễn Ánh. У миссионера, у князя и у французской короны цели были разные — а сам договор так и остался бумагой. Pigneau умер во Вьетнаме в 1799 году, принц Cảnh — двумя годами позже, от оспы, не дожив до победы отца.",
       "Версальский договор 28 ноября 1787 г.; Frédéric Mantienne, «Pierre Pigneaux, évêque d'Adran et mandarin de Cochinchine» (2012)")

# ---------------------------------------------------------------- dong_da_vn (1788–1789) ⚠️
b.chars(C("ton_si_nghi_vn", "Наместник Tôn Sĩ Nghị", "🐉"), C("le_chieu_thong_vn", "Император Lê Chiêu Thống", "🏵️"),
        C("ngo_van_so_vn", "Полководец Ngô Văn Sở", "🛡️"), C("ngo_thi_nham_vn", "Советник Ngô Thì Nhậm", "📜"))
b.beats(
    beat("tam_diep_withdraw_vn", "Отойти к перевалу Tam Điệp", "⛰️", "сберечь войско", "a", "alps_pass",
         "Советник убеждает полководца оставить столицу без боя и сохранить армию до прихода главных сил",
         [("ngo_thi_nham_vn", "советник"), ("ngo_van_so_vn", "полководец", None, ["crushed_vn"])], [(1, "withdrew_vn")]),
    beat("tam_diep_meeting_vn", "Император приходит с юга", "🐎", "соединить войска", "c", "militia_muster",
         "Приняв титул Quang Trung, он стремительным маршем приводит армию к перевалу — и хвалит тех, кто отступил",
         [("nguyen_hue_vn", "император Quang Trung"), ("ngo_van_so_vn", "полководец", ["withdrew_vn"])], [(0, "ready_vn")]),
    beat("tet_strike_dong_da_vn", "Удар в дни Тета", "🎆", "ударить в праздник", "d", "fire_night",
         "Пока в столице празднуют Новый год, его войско берёт укрепления Ngọc Hồi и Đống Đa",
         [("nguyen_hue_vn", "император Quang Trung", ["ready_vn"], ["waited_vn"]), ("ton_si_nghi_vn", "полководец Цин"),
          ("le_chieu_thong_vn", "император Lê")], [(0, "won_vn"), (1, "routed_vn"), (2, "away")]),
    beat("hold_thang_long_vn", "Принять бой за Thăng Long", "🏯", "защищать столицу", "p", "breach_wall",
         "Небольшое войско встречает всю цинскую армию у стен столицы",
         [("ngo_van_so_vn", "полководец"), ("ton_si_nghi_vn", "полководец Цин")], [(0, "crushed_vn")]),
    beat("wait_after_tet_vn", "Переждать праздник", "🏮", "дать войску отдохнуть", "p", "camp_walls_m",
         "Солдаты прошли полстраны — пусть встретят Новый год как положено, а воевать потом",
         [("nguyen_hue_vn", "император Quang Trung", ["ready_vn"])], [(0, "waited_vn")]),
)
b.level("dong_da_vn", 960, T, "b", "tet_strike_dong_da_vn", 3,
        ["tam_diep_withdraw_vn", "tam_diep_meeting_vn", "tet_strike_dong_da_vn", "hold_thang_long_vn", "wait_after_tet_vn"],
        ["nguyen_hue_vn", "ton_si_nghi_vn", "le_chieu_thong_vn", "ngo_van_so_vn", "ngo_thi_nham_vn"], {}, [],
        [flag("nguyen_hue_vn", "won_vn"), nflag("ngo_van_so_vn", "crushed_vn"), nflag("nguyen_hue_vn", "waited_vn")],
        [("tam_diep_withdraw_vn", ["ngo_thi_nham_vn", "ngo_van_so_vn"]), ("tam_diep_meeting_vn", ["nguyen_hue_vn", "ngo_van_so_vn"]),
         ("tet_strike_dong_da_vn", ["nguyen_hue_vn", "ton_si_nghi_vn", "le_chieu_thong_vn"])], "fact")
b.text("dong_da_vn", "Тет у Đống Đa",
       "Полководцы сберегают войско, император Quang Trung приходит с юга и в дни Тета разбивает армию Цин",
       "Столицу можно отдать — армию нельзя. А бить надо тогда, когда противник празднует и никого не ждёт.",
       "Конец 1788 года. Император Lê Chiêu Thống, лишившийся престола, просит помощи у империи Цин, и наместник Tôn Sĩ Nghị (Сунь Шии) ведёт армию через границу. В Thăng Long стоит небольшое войско Тэйшонов под началом Ngô Văn Sở; при нём — советник Ngô Thì Nhậm.",
       "По совету Ngô Thì Nhậm войско без боя отошло к перевалу Tam Điệp, и цинская армия заняла Thăng Long; вьетнамские хроники говорят о 290 тысячах, цинские документы — о гораздо меньшем числе. 22 декабря 1788 года Nguyễn Huệ провозгласил себя императором Quang Trung и стремительным маршем двинулся на север, набирая по дороге солдат. В Tam Điệp он, по преданию, велел отпраздновать Тет заранее и пообещал войску пир в столице. Удар пришёлся на праздничные дни: 30 января 1789 года, на пятый день нового года, пали укрепления Ngọc Hồi и Đống Đa, и Quang Trung вошёл в город. Tôn Sĩ Nghị бежал за Красную реку. Lê Chiêu Thống — последний император Lê, искавший военной поддержки Цин, чтобы вернуть престол, — ушёл в изгнание и умер в Пекине в 1793 году. Уже в 1789-м Цин признала Quang Trung правителем, а пятый день Тета у холма Đống Đa празднуют до сих пор.",
       "«Hoàng Lê nhất thống chí»; «Khâm định Việt sử thông giám cương mục»; George Dutton, «The Tây Sơn Uprising» (2006)")

# ---------------------------------------------------------------- la_son_teacher_vn (1789–1792)
b.chars(C("nguyen_thiep_vn", "Учитель Nguyễn Thiếp", "🏔️"))
b.beats(
    beat("qing_peace_letters_vn", "Письма в Пекин", "🕊️", "заключить мир", "a", "treaty_king",
         "Послания советника убеждают двор Цин признать победителя — война кончается миром",
         [("ngo_thi_nham_vn", "дипломат"), ("nguyen_hue_vn", "император", None, ["demand_vn"])], [(1, "peace_vn")]),
    beat("hermit_invited_vn", "Четвёртое письмо отшельнику", "🏔️", "уговорить учителя", "c", "codex_book",
         "Учёный, трижды отказавший, приходит ко двору: говорит о сердце народа и возглавляет академию Sùng Chính",
         [("nguyen_hue_vn", "император", ["peace_vn"]), ("nguyen_thiep_vn", "отшельник", None, ["forced_vn"])], [(0, "academy_vn")]),
    beat("ai_tu_van_vn", "Плач императрицы", "🥀", "оплакать", "d", "deathbed",
         "Император внезапно умирает, не дожив до сорока; вдова слагает плач по нему",
         [("le_ngoc_han_vn", "императрица"), ("nguyen_hue_vn", "император", ["academy_vn"])], [(1, "dead"), (0, "lament_vn")]),
    beat("summon_by_force_vn", "Привезти мудреца под стражей", "⛓️", "приказать", "p", "arrest_d",
         "Император теряет терпение и посылает за отшельником солдат",
         [("nguyen_hue_vn", "император"), ("nguyen_thiep_vn", "отшельник")], [(1, "forced_vn")]),
    beat("demand_guangs_vn", "Требовать у Цин две провинции", "🗺️", "послать требование", "p", "court_refuse",
         "Победитель требует у побеждённой империи земли за горами — и получает новую войну",
         [("nguyen_hue_vn", "император"), ("ngo_thi_nham_vn", "посол")], [(0, "demand_vn")]),
)
b.level("la_son_teacher_vn", 970, T, "c", "hermit_invited_vn", 3,
        ["qing_peace_letters_vn", "hermit_invited_vn", "ai_tu_van_vn", "summon_by_force_vn", "demand_guangs_vn"],
        ["nguyen_hue_vn", "nguyen_thiep_vn", "ngo_thi_nham_vn", "le_ngoc_han_vn"], {}, [],
        [flag("le_ngoc_han_vn", "lament_vn"), nflag("nguyen_thiep_vn", "forced_vn"), nflag("nguyen_hue_vn", "demand_vn")],
        [("qing_peace_letters_vn", ["ngo_thi_nham_vn", "nguyen_hue_vn"]), ("hermit_invited_vn", ["nguyen_hue_vn", "nguyen_thiep_vn"]),
         ("ai_tu_van_vn", ["le_ngoc_han_vn", "nguyen_hue_vn"])], "simplification")
b.text("la_son_teacher_vn", "Император и отшельник",
       "Quang Trung заключает мир с Цин, зовёт в советники горного отшельника — и умирает, едва начав перестраивать страну",
       "Мудреца не приводят под стражей — его уговаривают. И зовут его строить, когда война уже окончена.",
       "1789 год. Армия Цин разбита, но страна разорена долгой смутой. В горах Thiên Nhẫn живёт Nguyễn Thiếp — учёный, которого зовут La Sơn phu tử, «учитель из La Sơn». Он уже трижды отказал Nguyễn Huệ, когда тот звал его на службу.",
       "Мир устроил Ngô Thì Nhậm: его послания убедили двор Цин, и в 1789 году Quang Trung был признан правителем. Nguyễn Thiếp, трижды отказавший в 1786–1787 годах, всё же стал его советником. В 1791 году он подал доклад о трёх вещах — добродетели государя, сердце народа и способе учиться, — где написал: «Народ — корень страны; крепок корень — спокойна страна». Тогда же император учредил академию Sùng Chính во главе с Thiếp: она переводила китайскую классику на chữ Nôm — письмо для вьетнамского языка, которое Quang Trung хотел ввести в школу и делопроизводство. Замысел остался замыслом: 16 сентября 1792 года император внезапно умер, не дожив до сорока. По преданию, он собирался просить у Цин руки принцессы и две южные провинции — посольство не успело. Его вдове Lê Ngọc Hân приписывают «Ai tư vãn» — плач в 164 строки, одну из вершин поэзии на Nôm.",
       "Hoàng Xuân Hãn, «La Sơn phu tử» (1952); «Đại Nam chính biên liệt truyện»")

# ---------------------------------------------------------------- gia_long_unifies_vn (1801–1802) ⚠️
b.chars(C("bui_thi_xuan_vn", "Bùi Thị Xuân", "🐘"), C("tran_quang_dieu_vn", "Полководец Trần Quang Diệu", "⚔️"),
        C("canh_thinh_vn", "Император Cảnh Thịnh", "🏵️"), C("le_van_duyet_vn", "Lê Văn Duyệt", "🐅"))
b.beats(
    beat("thi_nai_fire_vn", "Огонь в бухте Thị Nại", "🔥", "сжечь флот", "d", "fire_night",
         "Ночная атака брандеров: флот Тэйшонов сгорает на якоре — море теперь за Нгуенами",
         [("le_van_duyet_vn", "флотоводец"), ("nguyen_anh_vn", "князь")], [(1, "sea_vn")]),
    beat("phu_xuan_1801_vn", "Обойти осаду — взять столицу", "🏯", "идти на Phú Xuân", "c", "liege_ride",
         "Пока лучшая армия противника стоит под Quy Nhơn, он морем идёт прямо на столицу; юный император бежит на север",
         [("nguyen_anh_vn", "князь", ["sea_vn"], ["stuck_vn"]), ("canh_thinh_vn", "император Тэйшонов", None, ["guarded_vn"])],
         [(0, "capital_vn"), (1, "fled_vn")]),
    beat("tran_ninh_wall_vn", "Вал Trấn Ninh", "🐘", "отбить последний удар", "d", "open_battle_s",
         "Тэйшоны пытаются вернуть столицу; атаку на вал ведёт женщина-полководец. Вал устоял — путь на север открыт",
         [("bui_thi_xuan_vn", "атакует вал"), ("nguyen_anh_vn", "держит вал", ["capital_vn"])], [(1, "united_vn"), (0, "fallen_vn")]),
    beat("relieve_quy_nhon_vn", "Идти на выручку Quy Nhơn", "🛡️", "спасать осаждённых", "p", "camp_walls_m",
         "Он бросает все силы на помощь своему полководцу — и увязает под стенами рядом с лучшей армией врага",
         [("nguyen_anh_vn", "князь"), ("tran_quang_dieu_vn", "осаждающий")], [(0, "stuck_vn")]),
    beat("recall_dieu_vn", "Вернуть армию к столице", "↩️", "снять осаду", "p", "council_b",
         "Император отзывает лучшего полководца от Quy Nhơn — и столица снова под защитой",
         [("canh_thinh_vn", "император Тэйшонов"), ("tran_quang_dieu_vn", "полководец")], [(0, "guarded_vn")]),
)
b.level("gia_long_unifies_vn", 980, T, "b", "phu_xuan_1801_vn", 3,
        ["thi_nai_fire_vn", "phu_xuan_1801_vn", "tran_ninh_wall_vn", "relieve_quy_nhon_vn", "recall_dieu_vn"],
        ["nguyen_anh_vn", "bui_thi_xuan_vn", "tran_quang_dieu_vn", "canh_thinh_vn", "le_van_duyet_vn"], {}, [],
        [flag("nguyen_anh_vn", "united_vn"), nflag("nguyen_anh_vn", "stuck_vn"), nflag("canh_thinh_vn", "guarded_vn")],
        [("thi_nai_fire_vn", ["le_van_duyet_vn", "nguyen_anh_vn"]), ("phu_xuan_1801_vn", ["nguyen_anh_vn", "canh_thinh_vn"]),
         ("tran_ninh_wall_vn", ["bui_thi_xuan_vn", "nguyen_anh_vn"])], "fact")
b.text("gia_long_unifies_vn", "От границы до залива",
       "Nguyễn Ánh сжигает флот Тэйшонов, обходит осаждённый Quy Nhơn, берёт столицу — и объединяет под своей властью земли от севера до юга",
       "Лучшая армия противника занята осадой. Спасать осаждённых — значит увязнуть рядом с ней; столица тем временем почти пуста.",
       "1801 год. Quang Trung девять лет как умер; на троне его сын, юный император Cảnh Thịnh. Nguyễn Ánh год за годом наступает с юга. Его полководец Võ Tánh заперт в Quy Nhơn: город осаждают лучшие войска Тэйшонов во главе с Trần Quang Diệu.",
       "В начале 1801 года флот Нгуенов, в котором сражался Lê Văn Duyệt, сжёг корабли Тэйшонов в бухте Thị Nại. Осаждённый Võ Tánh сам написал Nguyễn Ánh: не трать силы на меня, бери столицу, пока армия врага здесь. В июне 1801 года Phú Xuân пал, Cảnh Thịnh бежал на север; Quy Nhơn вскоре сдался, а Võ Tánh сжёг себя, попросив победителей пощадить солдат, — и Trần Quang Diệu просьбу исполнил. В начале 1802 года Тэйшоны попытались вернуть столицу; у вала Trấn Ninh, по рассказам современников, пять тысяч воинов вела в бой Bùi Thị Xuân, жена Diệu. Атака не удалась. 1 июня 1802 года Nguyễn Ánh принял девиз правления Gia Long, в июле вошёл в Thăng Long; Cảnh Thịnh, Trần Quang Diệu и Bùi Thị Xuân были казнены. Это была гражданская война, где каждая сторона считала законной себя: Тэйшоны отразили Сиам и Цин и начали реформы, Nguyễn Ánh восстановил власть своего дома и впервые собрал под одной властью земли от китайской границы до Сиамского залива — итог не только этой войны, но и веков продвижения на юг, в земли чамов и кхмеров.",
       "«Đại Nam thực lục»; George Dutton, «The Tây Sơn Uprising» (2006); K. W. Taylor, «A History of the Vietnamese» (2013)")

# ======================================================================= Акт X · Империя Нгуен
# ---------------------------------------------------------------- viet_nam_name_vn (1802–1815)
b.chars(C("le_quang_dinh_vn", "Посол Lê Quang Định", "📜"), C("gia_khanh_vn", "Император Gia Khánh (Цзяцин)", "🐉"),
        C("nguyen_van_thanh_vn", "Nguyễn Văn Thành", "⚖️"))
b.beats(
    beat("name_swap_beijing_vn", "«Nam Việt»? Лучше «Việt Nam»", "🔄", "переставить слова", "a", "treaty_king",
         "Императору не нравится имя древнего царства, владевшего его землями, — и два слова меняют местами",
         [("gia_khanh_vn", "император Цин"), ("le_quang_dinh_vn", "посол", None, ["stubborn_vn"])], [(1, "named_vn")]),
    beat("investiture_1804_vn", "Имя привезли домой", "🏮", "объявить имя страны", "c", "court_present",
         "Посол возвращается с признанием и новым именем: отныне страна зовётся Việt Nam",
         [("le_quang_dinh_vn", "посол", ["named_vn"]), ("nguyen_anh_vn", "император Gia Long")], [(1, "vietnam_vn")]),
    beat("hoang_viet_code_vn", "398 статей", "⚖️", "составить свод законов", "c", "decree_c",
         "Император поручает старому соратнику написать единый закон для всей страны",
         [("nguyen_anh_vn", "император Gia Long", ["vietnam_vn"]), ("nguyen_van_thanh_vn", "составитель", None, ["old_code_vn"])],
         [(1, "code_vn")]),
    beat("insist_nam_viet_vn", "Велеть послу не уступать ни слова", "🪨", "настаивать", "p", "court_refuse",
         "Имя выбрано — пусть в Пекине соглашаются или обходятся без посольств",
         [("nguyen_anh_vn", "император Gia Long"), ("le_quang_dinh_vn", "посол")], [(1, "stubborn_vn")]),
    beat("keep_le_code_vn", "Оставить законы прежней династии", "📚", "ничего не менять", "p", "codex_book",
         "Старый кодекс служил три века — послужит и ещё",
         [("nguyen_van_thanh_vn", "сановник")], [(0, "old_code_vn")]),
)
b.level("viet_nam_name_vn", 1010, N, "c", "name_swap_beijing_vn", 3,
        ["name_swap_beijing_vn", "investiture_1804_vn", "hoang_viet_code_vn", "insist_nam_viet_vn", "keep_le_code_vn"],
        ["nguyen_anh_vn", "le_quang_dinh_vn", "gia_khanh_vn", "nguyen_van_thanh_vn"], {}, [],
        [flag("nguyen_van_thanh_vn", "code_vn"), nflag("le_quang_dinh_vn", "stubborn_vn"), nflag("nguyen_van_thanh_vn", "old_code_vn")],
        [("name_swap_beijing_vn", ["gia_khanh_vn", "le_quang_dinh_vn"]), ("investiture_1804_vn", ["le_quang_dinh_vn", "nguyen_anh_vn"]),
         ("hoang_viet_code_vn", ["nguyen_anh_vn", "nguyen_van_thanh_vn"])], "fact")
b.text("viet_nam_name_vn", "Два слова местами",
       "Gia Long просит у Цин имя «Nam Việt», получает «Việt Nam» — и даёт новой стране единый свод законов",
       "Иногда выгоднее согласиться на перестановку слов, чем остаться без признания. А закон пишут, когда у государства уже есть имя.",
       "1802 год. Gia Long объединил страну и шлёт в Пекин посольство во главе с Lê Quang Định: просит признания и нового имени для державы — Nam Việt, «Южный Вьет».",
       "Императору Gia Khánh (Цзяцин) имя не понравилось: так называлось древнее царство Triệu Đà, владевшее землями нынешних Гуандуна и Гуанси, — не притязание ли это? Слова переставили: Việt Nam. В 1804 году цинский посол привёз инвеституру в Thăng Long, и название стало официальным. В 1811 году Gia Long поручил Nguyễn Văn Thành составить свод законов; «Hoàng Việt luật lệ» — 398 статей в 22 книгах — обнародовали в 1815 году. В отличие от кодекса эпохи Lê он очень близко следовал цинскому. Сам составитель кончил плохо: из-за стихотворения его сына, Nguyễn Văn Thuyên, отца обвинили в измене, и в 1817 году он принял яд. А имя прожило недолго — в 1838 году Minh Mạng переименовал страну в Đại Nam. «Việt Nam» вернулось в обиход лишь в XX веке.",
       "«Đại Nam thực lục»; «Hoàng Việt luật lệ» (1815)")

# ---------------------------------------------------------------- truyen_kieu_vn (1802–1820)
b.chars(C("nguyen_du_vn", "Nguyễn Du", "🖌️"), C("pham_quy_thich_vn", "Phạm Quý Thích", "🪵"),
        C("minh_mang_vn", "Император Minh Mạng", "👑"))
b.beats(
    beat("du_summoned_vn", "Новая династия зовёт на службу", "📯", "призвать ко двору", "a", "court_present",
         "Сына министра прежней династии вызывают из деревни: новому двору нужны образованные северяне",
         [("nguyen_anh_vn", "император Gia Long"), ("nguyen_du_vn", "учёный")], [(1, "served_vn")]),
    beat("kieu_nom_vn", "3254 строки на родном языке", "🖌️", "писать поэму", "c", "back_room",
         "Он пересказывает китайский роман вьетнамским стихом — на языке, на котором говорят дома и на рынке",
         [("nguyen_du_vn", "поэт", ["served_vn"], ["han_vn"])], [(0, "kieu_vn")]),
    beat("thich_woodblocks_vn", "Друг несёт поэму резчикам", "🪵", "пустить по рукам", "a", "merchant_deal_pl",
         "Друг-учёный пишет о поэме стихи и отдаёт её ханойским резчикам досок — её начинают переписывать и петь",
         [("pham_quy_thich_vn", "друг"), ("nguyen_du_vn", "поэт", ["kieu_vn"])], [(1, "famous_vn")]),
    beat("han_verse_only_vn", "Писать по-китайски, как положено учёному", "🀄", "писать для учёных", "p", "codex_book",
         "Серьёзные книги пишут иероглифами и для равных — а не для лодочников и торговок",
         [("nguyen_du_vn", "поэт")], [(0, "han_vn")]),
    beat("second_embassy_1820_vn", "Возглавить новое посольство в Пекин", "🐎", "назначить послом", "d", "exile_road",
         "1820 год: назначенный послом, он заболевает в дни эпидемии и умирает, не успев выехать",
         [("minh_mang_vn", "император"), ("nguyen_du_vn", "посол")], [(1, "dead")]),
)
b.level("truyen_kieu_vn", 1020, N, "r", "kieu_nom_vn", 3,
        ["du_summoned_vn", "kieu_nom_vn", "thich_woodblocks_vn", "han_verse_only_vn", "second_embassy_1820_vn"],
        ["nguyen_du_vn", "nguyen_anh_vn", "pham_quy_thich_vn", "minh_mang_vn"], {}, [],
        [flag("nguyen_du_vn", "famous_vn"), nflag("nguyen_du_vn", "han_vn")],
        [("du_summoned_vn", ["nguyen_anh_vn", "nguyen_du_vn"]), ("kieu_nom_vn", ["nguyen_du_vn"]),
         ("thich_woodblocks_vn", ["pham_quy_thich_vn", "nguyen_du_vn"])], "simplification")
b.text("truyen_kieu_vn", "Повесть о Kiều",
       "Чиновник поневоле пишет на родном языке поэму о девушке, продавшей себя ради семьи, — и она становится главной книгой страны",
       "Учёные пишут по-китайски. Он выбрал язык, на котором говорят на рынке. И успеть надо до последней дороги.",
       "1802 год. Nguyễn Du — сын первого министра при прежней династии Lê; его род служил ей поколениями. Десять лет он прожил в деревне, в бедности. Теперь страной правит Gia Long, и новому двору нужны образованные люди с севера.",
       "Nguyễn Du служил династии Нгуен без охоты, но дослужился до высоких чинов и в 1813 году возглавил посольство в Пекин. Сюжет он взял из китайского романа о девушке Thúy Kiều, которая продаёт себя, чтобы спасти отца, — и пересказал его в 3254 строках вьетнамского стиха lục bát, записанных письмом chữ Nôm. Когда именно — до посольства или после — спорят до сих пор. По традиции, его друг Phạm Quý Thích написал о поэме стихи и отдал её резчикам досок в Ханое; прижизненных изданий не сохранилось. В 1820 году Minh Mạng снова назначил Nguyễn Du послом, но тот умер во время эпидемии, не успев выехать. «Kiều» знали наизусть неграмотные крестьяне, по ней гадают, её строками объясняются в любви. А в одном из стихотворений поэт спрашивал: «Через триста с лишним лет кто в мире заплачет о Tố Như?» — это его литературное имя.",
       "Nguyễn Du, «Truyện Kiều» и «Độc Tiểu Thanh ký»; «Đại Nam chính biên liệt truyện»")

# ---------------------------------------------------------------- kim_son_tien_hai_vn (1827–1829)
b.chars(C("nguyen_cong_tru_vn", "Nguyễn Công Trứ", "🌾"), C("coast_peasant_vn", "Безземельный крестьянин", "🧺"),
        C("land_surveyor_vn", "Землемер", "📏"))
b.beats(
    beat("wasteland_memorial_vn", "Доклад о ничьей земле", "📜", "предложить план", "a", "council",
         "Чиновник пишет императору: бедняки бунтуют от голода, а у моря лежит земля, которую некому пахать",
         [("nguyen_cong_tru_vn", "чиновник", None, ["punitive_vn"]), ("minh_mang_vn", "император")], [(0, "commissioner_vn")]),
    beat("survey_mudflats_vn", "Сетка каналов на отмели", "📏", "разметить землю", "c", "plough_field",
         "Отмель размечают дамбами и каналами: солёную воду — в море, пресную — на поля",
         [("nguyen_cong_tru_vn", "уполномоченный", ["commissioner_vn"]), ("land_surveyor_vn", "землемер")], [(1, "mapped_vn")]),
    beat("settle_coast_vn", "Надел, буйвол и три года без налогов", "🐃", "поселить", "c", "deulino_village",
         "Безземельные получают участки, буйволов и инструмент от казны — на отмели вырастают деревни",
         [("land_surveyor_vn", "землемер", ["mapped_vn"]), ("coast_peasant_vn", "поселенец", None, ["flooded_vn"])], [(1, "settled_vn")]),
    beat("punitive_coast_vn", "Ещё один карательный поход", "⚔️", "усмирить силой", "p", "burnt_fields",
         "С голодными разговор короткий: войско уже однажды навело здесь порядок",
         [("nguyen_cong_tru_vn", "чиновник"), ("coast_peasant_vn", "бедняк")], [(0, "punitive_vn")]),
    beat("sow_salt_flat_vn", "Сеять на отмели без дамб", "🌊", "не ждать землемеров", "p", "black_river",
         "Крестьянин сам уходит на отмель и сеет рис — первый же прилив заливает поле солёной водой",
         [("coast_peasant_vn", "бедняк")], [(0, "flooded_vn")]),
)
b.level("kim_son_tien_hai_vn", 1030, N, "c", "settle_coast_vn", 3,
        ["wasteland_memorial_vn", "survey_mudflats_vn", "settle_coast_vn", "punitive_coast_vn", "sow_salt_flat_vn"],
        ["nguyen_cong_tru_vn", "minh_mang_vn", "coast_peasant_vn", "land_surveyor_vn"], {}, [],
        [flag("coast_peasant_vn", "settled_vn"), nflag("nguyen_cong_tru_vn", "punitive_vn"), nflag("coast_peasant_vn", "flooded_vn")],
        [("wasteland_memorial_vn", ["nguyen_cong_tru_vn", "minh_mang_vn"]), ("survey_mudflats_vn", ["nguyen_cong_tru_vn", "land_surveyor_vn"]),
         ("settle_coast_vn", ["land_surveyor_vn", "coast_peasant_vn"])], "simplification")
b.text("kim_son_tien_hai_vn", "Земля, отнятая у моря",
       "Чиновник-поэт вместо карательных походов даёт безземельным беднякам новую землю на морской отмели",
       "Голодного можно наказать, а можно накормить. Но на солёной отмели рис не вырастет, пока нет дамб и каналов.",
       "1827 год. На побережье дельты Красной реки только что подавлено большое восстание бедняков. Усмирял его, среди прочих, Nguyễn Công Trứ — чиновник и поэт. Он видел, кто шёл в мятежники: люди без земли. А рядом река каждый год намывает в море новые отмели.",
       "Nguyễn Công Trứ написал императору Minh Mạng: бедняки бунтуют оттого, что им нечем кормиться, а у моря лежит ничья земля. В 1828 году его назначили уполномоченным по освоению земель. Он собрал безземельных, выдал от казны буйволов, инструмент и рис на первое время, а отмели разметил сеткой каналов и дамб. Так появились два новых уезда: в 1828 году Tiền Hải — 18 970 mẫu пашни и больше двух тысяч поселенцев, в 1829-м Kim Sơn — 14 620 mẫu и больше тысячи. Вместе это около 12 тысяч гектаров. Kim Sơn значит «Золотая гора», а Tiền Hải назван по отмели Tiền Châu, на которой вырос. Благодарные поселенцы, по преданию, поставили ему храм ещё при жизни. Сам он служил до глубокой старости, не раз бывал разжалован, а в восемьдесят лет просился на войну с французами.",
       "«Đại Nam thực lục»; «Đại Nam chính biên liệt truyện»")

# ---------------------------------------------------------------- provinces_reform_vn (1826–1832)
b.chars(C("le_chat_vn", "Наместник Lê Chất", "🦁"), C("new_tong_doc_vn", "Новый губернатор", "🖋️"))
b.beats(
    beat("north_viceroy_dies_vn", "Смерть наместника Севера", "🕯️", "дождаться", "d", "deathbed",
         "Старый соратник отца умирает — и преемника с прежней властью император уже не назначит",
         [("minh_mang_vn", "император", None, ["frozen_vn"]), ("le_chat_vn", "наместник Севера")], [(1, "dead"), (0, "north_vn")]),
    beat("bac_thanh_abolished_vn", "Север — на провинции", "🗺️", "назначить губернатора", "c", "decree_c",
         "Наместничество упразднено: вместо него — провинции с губернаторами, которых назначает и смещает столица",
         [("minh_mang_vn", "император", ["north_vn"]), ("new_tong_doc_vn", "губернатор")], [(1, "posted_vn"), (0, "half_vn")]),
    beat("gia_dinh_abolished_vn", "Смерть наместника Юга", "🕯️", "завершить реформу", "d", "palace_chapel",
         "Умирает и хозяин Юга; его наместничество делят на шесть провинций",
         [("le_van_duyet_vn", "наместник Юга"), ("minh_mang_vn", "император", ["half_vn"], ["clash_vn"])], [(0, "dead"), (1, "reformed_vn")]),
    beat("remove_duyet_alive_vn", "Сместить Lê Văn Duyệt при жизни", "⚡", "отозвать в столицу", "p", "court_refuse",
         "Император приказывает герою войны сдать Юг — а у того своя армия и свой край",
         [("minh_mang_vn", "император"), ("le_van_duyet_vn", "наместник Юга")], [(0, "clash_vn")]),
    beat("keep_fathers_order_vn", "Не трогать порядок отца", "🧱", "оставить как есть", "p", "throne",
         "Отец правил через наместников — так тому и быть",
         [("minh_mang_vn", "император")], [(0, "frozen_vn")]),
)
b.level("provinces_reform_vn", 1040, N, "t", "bac_thanh_abolished_vn", 3,
        ["north_viceroy_dies_vn", "bac_thanh_abolished_vn", "gia_dinh_abolished_vn", "remove_duyet_alive_vn", "keep_fathers_order_vn"],
        ["minh_mang_vn", "le_van_duyet_vn", "le_chat_vn", "new_tong_doc_vn"], {}, [],
        [flag("minh_mang_vn", "reformed_vn"), nflag("minh_mang_vn", "clash_vn"), nflag("minh_mang_vn", "frozen_vn")],
        [("north_viceroy_dies_vn", ["minh_mang_vn", "le_chat_vn"]), ("bac_thanh_abolished_vn", ["minh_mang_vn", "new_tong_doc_vn"]),
         ("gia_dinh_abolished_vn", ["le_van_duyet_vn", "minh_mang_vn"])], "simplification")
b.text("provinces_reform_vn", "Конец наместников",
       "Minh Mạng упраздняет два наместничества, доставшиеся от отца, и делит страну на провинции с назначенными губернаторами",
       "Наместники — боевые товарищи отца, с ними не спорят. Но император молод, а они стары: время работает на него.",
       "1820 год. На трон вступает Minh Mạng. Его отец Gia Long оставил Север и Юг в руках двух наместников с почти королевской властью: в Thăng Long сидит Lê Chất, в Gia Định — Lê Văn Duyệt. Оба — герои гражданской войны, и оба привыкли решать сами.",
       "Minh Mạng ждал. В 1826 году умер Lê Chất, и в 1831-м наместничество Bắc Thành было упразднено: Север поделили на провинции. Тогда на карте впервые появилась провинция Hà Nội — «внутри рек». Летом 1832 года умер Lê Văn Duyệt, и через несколько месяцев та же судьба постигла Gia Định Thành — Юг стал шестью провинциями. Всего вышло тридцать провинций и столичный округ Thừa Thiên. Во главе встали назначаемые из столицы губернаторы tổng đốc и tuần phủ; при них — отдельные чиновники по финансам, суду и войску, так что никто не держал всю власть в одних руках. Сетка, начерченная в 1831–1832 годах, во многом узнаётся на карте Вьетнама и сегодня. Но на Юге резкая перемена и посмертное следствие над Lê Văn Duyệt уже через год обернулись большим мятежом.",
       "«Đại Nam thực lục»; Choi Byung Wook, «Southern Vietnam under the Reign of Minh Mạng» (2004)")

# ---------------------------------------------------------------- phien_an_revolt_vn (1833–1835) ⚠️
b.chars(C("le_van_khoi_vn", "Lê Văn Khôi", "🔥"), C("marchand_vn", "Отец Joseph Marchand", "✝️"),
        C("truong_minh_giang_vn", "Полководец Trương Minh Giảng", "⚔️"))
b.beats(
    beat("duyet_posthumous_trial_vn", "Следствие над мёртвым наместником", "⛓️", "арестовать его людей", "d", "arrest_d",
         "Новые чиновники судят покойного хозяина Юга и бросают в тюрьму его приближённых",
         [("minh_mang_vn", "император"), ("le_van_khoi_vn", "приёмный сын наместника")], [(1, "jailed_vn")]),
    beat("phien_an_night_vn", "Ночь в Phiên An", "🔥", "вырваться и восстать", "c", "night_flight",
         "Он вырывается из тюрьмы и занимает крепость; за месяц поднимаются все шесть провинций Юга",
         [("le_van_khoi_vn", "узник", ["jailed_vn"], ["sentenced_vn"])], [(0, "risen_vn")]),
    beat("phien_an_ring_vn", "Кольцо вокруг крепости", "🏯", "окружить и ждать", "d", "camp_walls_m",
         "Армия отбивает провинции и запирает восставших в крепости; вождь умирает от болезни, осада тянется два года",
         [("truong_minh_giang_vn", "полководец", None, ["repulsed_vn"]), ("le_van_khoi_vn", "вождь восставших", ["risen_vn"]),
          ("marchand_vn", "миссионер в крепости")], [(0, "ring_vn"), (1, "dead"), (2, "trapped_vn")]),
    beat("plead_emperor_vn", "Просить императора о справедливости", "🙇", "подать прошение", "p", "court_refuse",
         "Узник пишет в столицу и ждёт ответа — приговор уже готов",
         [("le_van_khoi_vn", "узник", ["jailed_vn"]), ("minh_mang_vn", "император")], [(0, "sentenced_vn")]),
    beat("storm_phien_an_vn", "Взять крепость с ходу", "⚔️", "штурмовать", "p", "breach_wall",
         "Он бросает солдат на бастионы, построенные по европейским чертежам",
         [("truong_minh_giang_vn", "полководец"), ("le_van_khoi_vn", "вождь восставших", ["risen_vn"])], [(0, "repulsed_vn")]),
)
b.level("phien_an_revolt_vn", 1050, N, "b", "phien_an_night_vn", 3,
        ["duyet_posthumous_trial_vn", "phien_an_night_vn", "phien_an_ring_vn", "plead_emperor_vn", "storm_phien_an_vn"],
        ["le_van_khoi_vn", "minh_mang_vn", "marchand_vn", "truong_minh_giang_vn"], {}, [],
        [flag("truong_minh_giang_vn", "ring_vn"), nflag("le_van_khoi_vn", "sentenced_vn"), nflag("truong_minh_giang_vn", "repulsed_vn")],
        [("duyet_posthumous_trial_vn", ["minh_mang_vn", "le_van_khoi_vn"]), ("phien_an_night_vn", ["le_van_khoi_vn"]),
         ("phien_an_ring_vn", ["truong_minh_giang_vn", "le_van_khoi_vn", "marchand_vn"])], "simplification")
b.text("phien_an_revolt_vn", "Крепость Phiên An",
       "Приёмный сын опального наместника поднимает весь Юг — и армия императора запирает восставших в крепости",
       "Из тюрьмы он не станет просить милости. А бастионы, построенные по европейским чертежам, с ходу не взять — только окружить и ждать.",
       "1833 год. Наместник Юга Lê Văn Duyệt умер, наместничество упразднено. Новые чиновники начинают следствие над покойным и арестовывают его людей. Среди них — его приёмный сын, офицер Lê Văn Khôi.",
       "В июле 1833 года Lê Văn Khôi вырвался из тюрьмы, убил чиновников, которые вели следствие, и занял крепость Phiên An в Сайгоне; за месяц восстали все шесть южных провинций. К нему шли очень разные люди: бывшие солдаты Lê Văn Duyệt, ссыльные с севера, китайские переселенцы, часть местных христиан. Правительственные войска, в которых отличился Trương Minh Giảng, отбили провинции, отразили сиамскую армию, пришедшую по зову восставших, и окружили крепость. Khôi умер от болезни в 1834 году — источники расходятся, в начале года или в конце, — но Phiên An, построенный в 1790 году по европейским чертежам, держался до сентября 1835-го. После штурма были казнены почти две тысячи человек. В крепости находился французский миссионер Joseph Marchand: двор счёл его соучастником и казнил, сам он участие отрицал, и историки оценивают его роль по-разному. Могилу Lê Văn Duyệt сровняли с землёй; доброе имя ему вернули при следующих императорах.",
       "«Đại Nam thực lục»; Choi Byung Wook, «Southern Vietnam under the Reign of Minh Mạng» (2004)")

# ---------------------------------------------------------------- locust_revolt_vn (1854–1855)
b.chars(C("cao_ba_quat_vn", "Cao Bá Quát", "🦗"), C("tu_duc_vn", "Император Tự Đức", "📜"), C("le_duy_cu_vn", "Lê Duy Cự", "🏵️"))
b.beats(
    beat("quoc_oai_post_vn", "Должность в глуши", "📜", "услать подальше", "p", "exile_road",
         "Знаменитого и неудобного поэта отправляют учителем в бедный уезд — подальше от столицы",
         [("tu_duc_vn", "император"), ("cao_ba_quat_vn", "поэт")], [(1, "posted_vn")]),
    beat("locust_year_vn", "Год саранчи", "🦗", "бросить службу", "d", "burnt_fields",
         "Саранча съедает урожай, начинается голод. Учитель оставляет должность",
         [("cao_ba_quat_vn", "уездный учитель", ["posted_vn"], ["petition_vn"])], [(0, "quit_vn")]),
    beat("my_luong_rising_vn", "Знамя дома Lê в Mỹ Lương", "🚩", "поднять восстание", "c", "militia_muster",
         "Потомка старой династии объявляют государем, поэт становится при нём наставником — голодные идут за ними",
         [("le_duy_cu_vn", "потомок дома Lê"), ("cao_ba_quat_vn", "наставник", ["quit_vn"], ["solo_vn"])],
         [(1, "rebel_vn"), (0, "banner_vn")]),
    beat("famine_petition_vn", "Доложить о голоде и ждать ответа", "🖋️", "подать доклад", "p", "court_refuse",
         "Он пишет в столицу о бедствии — как положено чиновнику — и ждёт",
         [("cao_ba_quat_vn", "уездный учитель", ["posted_vn"]), ("tu_duc_vn", "император")], [(0, "petition_vn")]),
    beat("rise_without_banner_vn", "Подняться от своего имени", "🗡️", "обойтись без знамени", "p", "forest_ambush",
         "Зачем ему чужое имя? Его стихи знает вся страна",
         [("cao_ba_quat_vn", "поэт", ["quit_vn"])], [(0, "solo_vn")]),
)
b.level("locust_revolt_vn", 1060, N, "t", "locust_year_vn", 3,
        ["quoc_oai_post_vn", "locust_year_vn", "my_luong_rising_vn", "famine_petition_vn", "rise_without_banner_vn"],
        ["cao_ba_quat_vn", "tu_duc_vn", "le_duy_cu_vn"], {}, [],
        [flag("cao_ba_quat_vn", "rebel_vn"), nflag("cao_ba_quat_vn", "petition_vn"), nflag("cao_ba_quat_vn", "solo_vn")],
        [("quoc_oai_post_vn", ["tu_duc_vn", "cao_ba_quat_vn"]), ("locust_year_vn", ["cao_ba_quat_vn"]),
         ("my_luong_rising_vn", ["le_duy_cu_vn", "cao_ba_quat_vn"])], "simplification")
b.text("locust_revolt_vn", "Восстание саранчи",
       "Лучший поэт своего времени бросает службу в голодный год и поднимает восстание под знаменем старой династии",
       "Доклады в столицу идут долго, а голод не ждёт. Но за одним поэтом не пойдут — нужно имя, которому верят.",
       "Начало 1850-х. Cao Bá Quát — поэт, чьи стихи знает вся страна, и неудачник по службе: на высших экзаменах его раз за разом проваливают, а однажды едва не казнили — проверяя чужие работы, он исправил в них ошибки, за которые авторам грозило наказание. Правит молодой император Tự Đức.",
       "Cao Bá Quát отправили учителем в уезд Quốc Oai — подальше от столицы. В 1854 году на провинции Sơn Tây и Bắc Ninh напала саранча, начался голод. Он оставил должность и вместе с Lê Duy Cự, потомком династии Lê, которого объявили законным государем, поднял в Mỹ Lương восстание; сам поэт стал при нём «наставником государства». Заговор раскрыли до срока, выступать пришлось наспех, и в первые недели 1855 года Cao Bá Quát погиб — по хронике, в бою; предание говорит о плене и казни. Род его был наказан, брат-близнец Cao Bá Đạt покончил с собой. Двор презрительно назвал мятеж «разбоем саранчи». А о таланте его ходила поговорка, которую приписывают самому Tự Đức: рядом с прозой Nguyễn Văn Siêu и Cao Bá Quát меркнет словесность эпохи Хань.",
       "«Đại Nam thực lục»; «Đại Nam chính biên liệt truyện»")

CH, SC, RU, LV, TX = b.CH, b.SC, b.RU, b.LV, b.TX

if __name__ == "__main__":
    b.run()
