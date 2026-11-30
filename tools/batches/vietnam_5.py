#!/usr/bin/env python3
"""Глава «Вьетнам», пачка 5: акты «Французское завоевание» (1847–1896) и «Новый век» (1887–1918), 17 уровней.

    python3 tools/batches/vietnam_5.py [repo_root]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vietnam_common import Batch, C, beat, bait, flag, nflag, PARLEY, BATTLE

b = Batch()
F, N = 11, 12   # номера актов

# ======================================================================= Акт XI · Французское завоевание
# ---------------------------------------------------------------- da_nang_1858_vn (1847–1860)
b.chars(C("thieu_tri_vn", "Император Thiệu Trị", "👑"), C("tu_duc_vn", "Император Tự Đức", "📜"),
        C("nguyen_tri_phuong_vn", "Nguyễn Tri Phương", "🛡️"), C("lapierre_vn", "Капитан Lapierre", "⚓"),
        C("rigault_vn", "Rigault de Genouilly", "🚢"))
b.beats(
    beat("tourane_volley_vn", "Залп в бухте, 1847", "💥", "открыть огонь", "d", "cannonade",
         "Два французских корабля требуют свободы для епископа, которого уже отпустили, — и топят пять вьетнамских судов",
         [("lapierre_vn", "командир отряда"), ("rigault_vn", "капитан корвета"), ("thieu_tri_vn", "император")],
         [(1, "knows_bay_vn"), (2, "shelled_vn")]),
    beat("son_tra_landing_vn", "Десант у Sơn Trà, 1858", "🚢", "высадиться", "c", "tonkin_fleet_fr",
         "Через одиннадцать лет он возвращается адмиралом: 14 кораблей, французы и испанцы. Форты бухты взяты за день",
         [("rigault_vn", "адмирал", ["knows_bay_vn"], ["hue_vn"])], [(0, "landed_vn")]),
    beat("lien_tri_line_vn", "Земляные валы Liên Trì", "🧱", "запереть в бухте", "a", "entrench_it",
         "Старый полководец не штурмует лагерь, а окружает его валами. Жара и холера делают остальное — адмирал уходит на юг",
         [("nguyen_tri_phuong_vn", "командующий", None, ["rash_vn"]), ("rigault_vn", "адмирал", ["landed_vn"], ["hue_vn"])],
         [(0, "held_vn"), (1, "away")]),
    beat("rash_order_vn", "«Атаковать немедленно!»", "📜", "торопить", "p", "decree_c",
         "Император недоволен медлительностью: он требует сбросить чужаков в море одним ударом",
         [("tu_duc_vn", "император"), ("nguyen_tri_phuong_vn", "командующий")], [(1, "rash_vn")]),
    beat("march_on_hue_vn", "Идти на столицу Huế", "🏯", "идти вверх по реке", "p", "liege_ride",
         "До столицы — сто километров. Но у адмирала нет мелкосидящих лодок для реки и людей для похода",
         [("rigault_vn", "адмирал", ["landed_vn"])], [(0, "hue_vn")]),
)
b.level("da_nang_1858_vn", 1110, F, "b", "son_tra_landing_vn", 3,
        ["tourane_volley_vn", "son_tra_landing_vn", "lien_tri_line_vn", "rash_order_vn", "march_on_hue_vn"],
        ["thieu_tri_vn", "tu_duc_vn", "nguyen_tri_phuong_vn", "lapierre_vn", "rigault_vn"], {}, [],
        [flag("nguyen_tri_phuong_vn", "held_vn"), nflag("nguyen_tri_phuong_vn", "rash_vn"), nflag("rigault_vn", "hue_vn")],
        [("tourane_volley_vn", ["lapierre_vn", "rigault_vn", "thieu_tri_vn"]), ("son_tra_landing_vn", ["rigault_vn"]),
         ("lien_tri_line_vn", ["nguyen_tri_phuong_vn", "rigault_vn"])], "fact")
b.text("da_nang_1858_vn", "Залп в бухте Đà Nẵng",
       "Французские корабли дважды приходят в бухту Đà Nẵng: в 1847 году — с залпом, в 1858-м — с десантом, который упирается в земляные валы",
       "Адмирал возвращается туда, где уже стрелял капитаном. Остановит его не атака, а терпение: валы, жара и время.",
       "1847 год. Император Thiệu Trị, как и его отец, запрещает христианскую проповедь; миссионеров арестовывают и высылают. В бухту Đà Nẵng входят два французских корабля — требовать свободы для епископа, которого, как потом выяснится, уже отпустили.",
       "15 апреля 1847 года фрегат «Gloire» капитана Lapierre и корвет «Victorieuse» капитана Rigault de Genouilly примерно за час потопили в бухте пять вьетнамских кораблей и ушли. Осенью Thiệu Trị умер, трон занял Tự Đức. 1 сентября 1858 года Rigault de Genouilly вернулся адмиралом — с 14 кораблями и примерно тремя тысячами французских и испанских солдат. Поводом были казни миссионеров, но Париж искал ещё и торговлю, и опорный порт в Азии. Форты бухты пали за день, а дальше дело встало: Nguyễn Tri Phương окружил лагерь земляными валами и не принимал большого боя, а десант косили холера и лихорадка. В феврале 1859 года адмирал оставил в бухте гарнизон и ушёл на юг — брать Сайгон; в марте 1860-го французы покинули Đà Nẵng совсем.",
       "«Đại Nam thực lục»; Mark W. McLeod, «The Vietnamese Response to French Intervention, 1862–1874» (1991); K. W. Taylor, «A History of the Vietnamese» (2013)")

# ---------------------------------------------------------------- ky_hoa_nhat_tao_vn (1861)
b.chars(C("charner_vn", "Адмирал Charner", "⚓"), C("truong_dinh_vn", "Trương Định", "🌾"),
        C("nguyen_trung_truc_vn", "Nguyễn Trung Trực", "🔥"))
b.beats(
    beat("ky_hoa_lines_vn", "Штурм линий Kỳ Hòa", "💥", "взять укрепления", "d", "breach_wall",
         "За два февральских дня французы и испанцы берут километры валов под Сайгоном; командующий ранен",
         [("charner_vn", "адмирал"), ("nguyen_tri_phuong_vn", "командующий"), ("truong_dinh_vn", "командир ополчения")],
         [(1, "wounded_vn"), (2, "retreated_vn"), (0, "won_vn")]),
    beat("go_cong_reeds_vn", "Война в протоках Gò Công", "🌾", "уйти в дельту", "a", "forest_ambush",
         "Ополченцы не уходят с армией: они растворяются в деревнях и протоках, куда не пройдут тяжёлые пушки",
         [("truong_dinh_vn", "командир ополчения", ["retreated_vn"], ["withdrew_vn"]), ("nguyen_trung_truc_vn", "рыбак-ополченец")],
         [(0, "partisan_vn"), (1, "partisan_vn")]),
    beat("nhat_tao_fire_vn", "Огонь на реке Nhật Tảo", "🔥", "сжечь корабль", "d", "fireships",
         "Лодки подходят к французскому кораблю «Espérance» вплотную — и через несколько минут он горит",
         [("nguyen_trung_truc_vn", "вожак отряда", ["partisan_vn"], ["defeated"])], [(0, "burned_vn")]),
    beat("bien_hoa_retreat_vn", "Отойти с армией в Biên Hòa", "🚶", "отступить", "p", "exile_road",
         "Командир ополчения уводит людей вслед за регулярными войсками — подальше от Сайгона",
         [("nguyen_tri_phuong_vn", "командующий"), ("truong_dinh_vn", "командир ополчения", ["retreated_vn"])], [(1, "withdrew_vn")]),
    (bait("ky_hoa_retake_vn", "Отбивать Kỳ Hòa в открытом поле", "v_battle", 2, "open_battle", BATTLE), None),
)
b.RU = [r for r in b.RU if r]
b.level("ky_hoa_nhat_tao_vn", 1120, F, "b", "nhat_tao_fire_vn", 3,
        ["ky_hoa_lines_vn", "go_cong_reeds_vn", "nhat_tao_fire_vn", "bien_hoa_retreat_vn", "ky_hoa_retake_vn"],
        ["charner_vn", "nguyen_tri_phuong_vn", "truong_dinh_vn", "nguyen_trung_truc_vn"],
        {"charner_vn": ["strong", "standing"]},
        [("enemy_of", "nguyen_trung_truc_vn", "charner_vn"), ("enemy_of", "truong_dinh_vn", "charner_vn")],
        [flag("nguyen_trung_truc_vn", "burned_vn"), nflag("truong_dinh_vn", "withdrew_vn"),
         nflag("nguyen_trung_truc_vn", "defeated"), nflag("truong_dinh_vn", "defeated")],
        [("ky_hoa_lines_vn", ["charner_vn", "nguyen_tri_phuong_vn", "truong_dinh_vn"]),
         ("go_cong_reeds_vn", ["truong_dinh_vn", "nguyen_trung_truc_vn"]), ("nhat_tao_fire_vn", ["nguyen_trung_truc_vn"])], "simplification")
b.text("ky_hoa_nhat_tao_vn", "Огонь на реке Nhật Tảo",
       "Французы берут линии Kỳ Hòa у Сайгона — а через десять месяцев рыбак Nguyễn Trung Trực сжигает их корабль «Espérance»",
       "Крепость пала, но война не кончилась. Она уходит туда, где тяжёлым пушкам нет дороги, — в протоки и камыши.",
       "Февраль 1861 года. Сайгон уже два года в руках французов, но город запирают укрепления Kỳ Hòa — километры валов, за которыми стоит армия Nguyễn Tri Phương. Из Китая с подкреплениями приходит адмирал Charner.",
       "24–25 февраля 1861 года около четырёх тысяч французских и испанских солдат адмирала Léonard Charner взяли линии Kỳ Hòa. Nguyễn Tri Phương был ранен, его брат Nguyễn Duy погиб; армия отошла к Biên Hòa. Командир ополчения Trương Định увёл своих людей в Gò Công и продолжил войну в дельте. 10 декабря 1861 года один из таких отрядов во главе с Nguyễn Trung Trực, выходцем из рыбацкой семьи, подошёл на лодках к французскому кораблю «Espérance», стоявшему на реке у деревни Nhật Tảo, и сжёг его; большая часть команды погибла. Nguyễn Trung Trực воевал ещё семь лет и был казнён в 1868 году. По преданию, перед казнью он сказал: «Когда французы выполют всю траву на земле Юга, тогда и не останется южан, готовых с ними драться».",
       "«Đại Nam thực lục»; Léopold Pallu de la Barrière, «Histoire de l'expédition de Cochinchine en 1861» (1864); Mark W. McLeod, «The Vietnamese Response to French Intervention» (1991)")

# ---------------------------------------------------------------- saigon_treaty_vn (1862–1867)
b.chars(C("phan_thanh_gian_vn", "Phan Thanh Giản", "🕊️"), C("bonard_vn", "Адмирал Bonard", "⚓"),
        C("la_grandiere_vn", "Адмирал de La Grandière", "🚢"))
b.beats(
    beat("saigon_treaty_1862_vn", "Сайгонский договор, 1862", "✒️", "подписать", "c", "concordat_table",
         "Двору нужен мир: на севере мятеж. Посол отдаёт три восточные провинции юга и обещает четыре миллиона пиастров",
         [("bonard_vn", "адмирал"), ("phan_thanh_gian_vn", "посол")], [(1, "signed_vn")]),
    beat("binh_tay_marshal_vn", "«Главнокомандующий, усмиряющий Запад»", "⚔️", "не сложить оружие", "a", "militia_muster",
         "Посол привозит приказ распустить отряды. Люди Trương Định не отпускают командира — и он остаётся воевать без приказа",
         [("phan_thanh_gian_vn", "посланец двора", ["signed_vn"]), ("truong_dinh_vn", "командир ополчения", None, ["obeyed_vn"])],
         [(1, "marshal_vn"), (0, "unheard_vn")]),
    beat("vinh_long_1867_vn", "Vĩnh Long без единого выстрела", "🏳️", "занять", "d", "abdication_table",
         "Флот встаёт у стен. Старый наместник сдаёт три западные провинции, чтобы не губить людей, — и отказывается жить дальше",
         [("la_grandiere_vn", "адмирал"), ("phan_thanh_gian_vn", "наместник", ["unheard_vn"], ["ransom_vn"])],
         [(0, "six_vn"), (1, "dead")]),
    beat("an_giang_post_vn", "Принять должность в An Giang", "📜", "подчиниться", "p", "decree_c",
         "Император велит распустить ополчение и ехать на новое место службы — подальше от французской границы",
         [("tu_duc_vn", "император"), ("truong_dinh_vn", "командир ополчения")], [(1, "obeyed_vn")]),
    beat("paris_ransom_vn", "Выкупить провинции в Париже", "💰", "договориться о выкупе", "p", "pay_ransom",
         "Посольство 1863 года почти уговорило Париж вернуть земли за деньги. Если бы уговорило — флоту незачем было бы идти на запад",
         [("phan_thanh_gian_vn", "посол", ["signed_vn"]), ("tu_duc_vn", "император")], [(0, "ransom_vn")]),
)
b.level("saigon_treaty_vn", 1130, F, "t", "saigon_treaty_1862_vn", 3,
        ["saigon_treaty_1862_vn", "binh_tay_marshal_vn", "vinh_long_1867_vn", "an_giang_post_vn", "paris_ransom_vn"],
        ["phan_thanh_gian_vn", "bonard_vn", "truong_dinh_vn", "la_grandiere_vn", "tu_duc_vn"], {}, [],
        [flag("truong_dinh_vn", "marshal_vn"), flag("la_grandiere_vn", "six_vn"),
         nflag("truong_dinh_vn", "obeyed_vn"), nflag("phan_thanh_gian_vn", "ransom_vn")],
        [("saigon_treaty_1862_vn", ["bonard_vn", "phan_thanh_gian_vn"]), ("binh_tay_marshal_vn", ["phan_thanh_gian_vn", "truong_dinh_vn"]),
         ("vinh_long_1867_vn", ["la_grandiere_vn", "phan_thanh_gian_vn"])], "fact")
b.text("saigon_treaty_vn", "Три провинции и ещё три",
       "Двор отдаёт Франции три провинции юга, ополченец Trương Định отказывается сложить оружие — а через пять лет потеряны и три оставшиеся",
       "Договор подписывает один и тот же человек — и он же привозит приказ, которого не послушают. Третья встреча будет для него последней.",
       "1862 год. Французы держат Сайгон и три восточные провинции юга, а на севере страны вспыхнул мятеж. Император Tự Đức решает, что воевать на два фронта нельзя, и посылает в Сайгон 66-летнего сановника Phan Thanh Giản — просить мира.",
       "5 июня 1862 года Phan Thanh Giản и Lâm Duy Hiệp подписали договор с адмиралом Bonard и испанским представителем Carlos Palanca: Франция получила три восточные провинции юга и остров Côn Lôn; двор обещал свободу проповеди, три открытых порта и 4 миллиона пиастров контрибуции Франции и Испании. Двор приказал Trương Định распустить отряды и ехать на должность в An Giang. Он отказался, принял от своих людей звание Bình Tây Đại Nguyên Soái — «главнокомандующий, усмиряющий Запад» — и воевал ещё два года; в августе 1864-го, окружённый и раненый, он покончил с собой. В 1863 году Phan Thanh Giản ездил в Париж выкупать провинции, но проект соглашения не утвердили. В июне 1867 года адмирал de La Grandière подошёл с флотом к Vĩnh Long. 71-летний Phan Thanh Giản сдал три западные провинции без боя, чтобы избежать напрасных жертв, отказался от пищи и принял яд.",
       "«Đại Nam thực lục»; Mark W. McLeod, «The Vietnamese Response to French Intervention» (1991); Milton E. Osborne, «The French Presence in Cochinchina and Cambodia» (1969)")

# ---------------------------------------------------------------- nguyen_truong_to_memos_vn (1863–1871)
b.chars(C("nguyen_truong_to_vn", "Nguyễn Trường Tộ", "🖋️"), C("tran_tien_thanh_vn", "Министр Trần Tiễn Thành", "📜"),
        C("gauthier_vn", "Епископ Gauthier", "✝️"))
b.beats(
    beat("world_memo_vn", "Записка о делах мира", "🖋️", "подать записку", "a", "memo_ru",
         "Учёный без чина пишет двору, как устроен мир за морем и что нужно менять дома; министр берётся передать",
         [("nguyen_truong_to_vn", "автор", None, ["saigon_vn"]), ("tran_tien_thanh_vn", "министр")], [(0, "heard_vn")]),
    beat("machines_mission_vn", "За учителями и приборами", "⚙️", "ехать во Францию", "a", "machines_a",
         "Двор посылает его с епископом в Европу — нанять учителей и купить приборы для технической школы",
         [("gauthier_vn", "епископ"), ("nguyen_truong_to_vn", "посланец двора", ["heard_vn"])], [(1, "machines_vn")]),
    beat("school_shelved_vn", "Школа, которой не будет", "🗄️", "отложить", "p", "court_refuse",
         "Книги и приборы привезены. Но юг только что потерян, двор не верит ничему заморскому — и школу не открывают",
         [("tu_duc_vn", "император", None, ["reformed_vn"]), ("nguyen_truong_to_vn", "автор проектов", ["machines_vn"])],
         [(0, "shelved_vn"), (1, "unheard_vn")]),
    beat("eight_urgent_vn", "Принять «Восемь неотложных дел»", "📖", "начать реформы", "p", "reform_plan",
         "Император ставит подпись под программой: новые школы, новое войско, новые налоги",
         [("nguyen_truong_to_vn", "автор проектов", ["heard_vn"]), ("tu_duc_vn", "император")], [(1, "reformed_vn")]),
    beat("saigon_interpreter_vn", "Остаться переводчиком в Сайгоне", "⚓", "служить адмиралу", "p", "harbor",
         "У французов в Сайгоне для знающего языки человека есть работа и жалованье",
         [("nguyen_truong_to_vn", "переводчик")], [(0, "saigon_vn")]),
)
b.level("nguyen_truong_to_memos_vn", 1140, F, "t", "world_memo_vn", 3,
        ["world_memo_vn", "machines_mission_vn", "school_shelved_vn", "eight_urgent_vn", "saigon_interpreter_vn"],
        ["nguyen_truong_to_vn", "tu_duc_vn", "tran_tien_thanh_vn", "gauthier_vn"], {}, [],
        [flag("tu_duc_vn", "shelved_vn"), flag("nguyen_truong_to_vn", "machines_vn"),
         nflag("tu_duc_vn", "reformed_vn"), nflag("nguyen_truong_to_vn", "saigon_vn")],
        [("world_memo_vn", ["nguyen_truong_to_vn", "tran_tien_thanh_vn"]), ("machines_mission_vn", ["gauthier_vn", "nguyen_truong_to_vn"]),
         ("school_shelved_vn", ["tu_duc_vn", "nguyen_truong_to_vn"])], "simplification")
b.text("nguyen_truong_to_memos_vn", "Шестьдесят записок императору",
       "Учёный-католик без чина годами шлёт двору проекты реформ, привозит из Европы книги и приборы — и почти ничего не сбывается",
       "Его читают и даже посылают за море. Беда в другом: время, когда двор был готов доверять заморскому, уже ушло.",
       "1863 год. Юг потерян, казна пуста. В Nghệ An живёт Nguyễn Trường Tộ — католик, знаток иероглифов, человек, видевший чужие страны. Чиновником он не был ни дня, но ему есть что сказать императору Tự Đức.",
       "Nguyễn Trường Tộ родился около 1830 года в Nghệ An. С 1863 года он слал двору записки — их сохранилось около шестидесяти: открыть страну для торговли, учить в школах математике, механике и земледелию, разрабатывать рудники, пересмотреть налоги, не преследовать за веру. В 1866 году Tự Đức отправил его с епископом Gauthier во Францию — нанять учителей и купить приборы для технической школы в Huế. Они вернулись в 1868 году с книгами и инструментами, но после потери всего юга двор не доверял ничему французскому, и школу не открыли. Самая известная его записка, «Восемь неотложных дел» (1867), осталась на бумаге. Он умер в 1871 году, немногим старше сорока. Его судьба — напоминание, что в спорах той поры вера и верность стране не были одним и тем же вопросом.",
       "Trương Bá Cần, «Nguyễn Trường Tộ: con người và di thảo» (1988); Mark W. McLeod, «The Vietnamese Response to French Intervention» (1991)")

# ---------------------------------------------------------------- garnier_hanoi_vn (1873)
b.chars(C("garnier_vn", "Francis Garnier", "🧭"), C("dupuis_vn", "Купец Jean Dupuis", "🧂"),
        C("luu_vinh_phuc_vn", "Lưu Vĩnh Phúc", "🏴"))
b.beats(
    beat("red_river_dispute_vn", "Спор на Красной реке", "🧂", "запретить торговлю", "p", "black_river",
         "Купец везёт по реке в Китай оружие и соль; мандарины Ханоя соль не пропускают — это казённая монополия",
         [("dupuis_vn", "купец"), ("nguyen_tri_phuong_vn", "уполномоченный двора")], [(1, "dispute_vn"), (0, "blocked_vn")]),
    beat("hanoi_citadel_1873_vn", "Цитадель Ханоя пала за час", "🏯", "штурмовать", "d", "citadel_gate_t",
         "Лейтенант, присланный рассудить спор, встаёт на сторону купца и с двумя сотнями людей берёт крепость",
         [("garnier_vn", "лейтенант", None, ["arbiter_vn"]), ("nguyen_tri_phuong_vn", "защитник", ["dispute_vn"])],
         [(0, "citadel_vn"), (1, "dead")]),
    beat("cau_giay_1873_vn", "Засада у моста Cầu Giấy, 1873", "🏴", "заманить", "d", "ambush_b",
         "«Чёрные флаги» подходят к самым стенам. Лейтенант бросается в погоню — и не возвращается",
         [("luu_vinh_phuc_vn", "вождь «Чёрных флагов»"), ("garnier_vn", "лейтенант", ["citadel_vn"], ["waited_vn"])],
         [(0, "won_vn"), (1, "dead")]),
    beat("expel_dupuis_vn", "Выслать купца, как приказано", "⚖️", "рассудить", "p", "council_b",
         "В инструкции из Сайгона сказано ясно: разобраться в споре и убрать купца с реки",
         [("garnier_vn", "арбитр"), ("dupuis_vn", "купец")], [(0, "arbiter_vn"), (1, "away")]),
    beat("wait_inside_1873_vn", "Ждать подкреплений за стенами", "⏳", "не выходить", "p", "fort_t",
         "У него двести человек на целую дельту. Разумнее сидеть в цитадели и ждать кораблей из Сайгона",
         [("garnier_vn", "лейтенант", ["citadel_vn"])], [(0, "waited_vn")]),
)
b.level("garnier_hanoi_vn", 1150, F, "b", "hanoi_citadel_1873_vn", 3,
        ["red_river_dispute_vn", "hanoi_citadel_1873_vn", "cau_giay_1873_vn", "expel_dupuis_vn", "wait_inside_1873_vn"],
        ["garnier_vn", "nguyen_tri_phuong_vn", "dupuis_vn", "luu_vinh_phuc_vn"], {}, [],
        [flag("luu_vinh_phuc_vn", "won_vn"), flag("garnier_vn", "citadel_vn"),
         nflag("garnier_vn", "arbiter_vn"), nflag("garnier_vn", "waited_vn")],
        [("red_river_dispute_vn", ["dupuis_vn", "nguyen_tri_phuong_vn"]), ("hanoi_citadel_1873_vn", ["garnier_vn", "nguyen_tri_phuong_vn"]),
         ("cau_giay_1873_vn", ["luu_vinh_phuc_vn", "garnier_vn"])], "fact")
b.text("garnier_hanoi_vn", "Арбитр берёт Ханой",
       "Лейтенант Garnier, посланный рассудить торговый спор, берёт цитадель Ханоя — и через месяц гибнет в засаде «Чёрных флагов»",
       "Его прислали убрать купца с реки. Он сделал наоборот — и успех погубил его: с победителем случается то, чего не случилось бы с осторожным.",
       "1873 год. Купец Jean Dupuis нашёл дорогу в китайскую Юньнань по Красной реке и застрял в Ханое: мандарины не пропускают его груз. Адмирал Dupré в Сайгоне посылает разобраться лейтенанта Francis Garnier — исследователя Меконга. Севером от имени двора управляет 73-летний Nguyễn Tri Phương.",
       "Garnier было 34 года, и людей у него было около двухсот. Вместо того чтобы выслать купца, он объявил Красную реку открытой для торговли и 20 ноября 1873 года меньше чем за час взял ханойскую цитадель. Nguyễn Tri Phương был ранен, попал в плен, отказался от перевязок и пищи и умер 20 декабря; его сын Nguyễn Lâm погиб на стене. За три недели маленькие отряды Garnier заняли главные города дельты. 21 декабря он выехал из цитадели преследовать «Чёрные флаги» — китайское вольное войско Lưu Vĩnh Phúc, служившее вьетнамскому двору, — и был убит в засаде у моста Cầu Giấy. В Сайгоне его поход сочли самоуправством: через несколько недель города вернули.",
       "«Đại Nam thực lục»; Jean Dupuis, «Les Origines de la question du Tong-kin» (1896); Henry McAleavy, «Black Flags in Vietnam» (1968)")

# ---------------------------------------------------------------- giap_tuat_vn (1874)
b.chars(C("nguyen_van_tuong_vn", "Nguyễn Văn Tường", "🦊"), C("le_tuan_vn", "Посол Lê Tuấn", "📜"),
        C("philastre_vn", "Paul Philastre", "⚖️"), C("dupre_vn", "Адмирал Dupré", "⚓"))
b.beats(
    beat("envoy_orders_vn", "Наказ послу", "📜", "послать на переговоры", "a", "court_present",
         "Император посылает на север самого ловкого из своих сановников: вернуть города без войны",
         [("tu_duc_vn", "император", None, ["qing_vn"]), ("nguyen_van_tuong_vn", "посол")], [(1, "envoy_vn")]),
    beat("hanoi_returned_vn", "Ханой возвращён", "🗝️", "вернуть города", "a", "gate",
         "Французский инспектор считает захват дельты разбоем — и вместе с послом возвращает цитадели одну за другой",
         [("philastre_vn", "инспектор", None, ["kept_vn"]), ("nguyen_van_tuong_vn", "посол", ["envoy_vn"])],
         [(1, "hanoi_back_vn"), (0, "evacuated_vn")]),
    beat("giap_tuat_signing_vn", "Договор года Giáp Tuất", "✒️", "подписать", "c", "treaty_king",
         "Цена возвращённого севера: весь юг — французский, Красная река открыта, а слово «покровительство» можно читать по-разному",
         [("dupre_vn", "адмирал"), ("le_tuan_vn", "глава посольства"), ("nguyen_van_tuong_vn", "второй посол", ["hanoi_back_vn"])],
         [(0, "treaty_vn"), (1, "signed_vn")]),
    beat("keep_delta_vn", "Удержать завоёванную дельту", "🚩", "не уходить", "p", "council",
         "Города взяты почти без потерь. Многие офицеры считают: отдавать их — безумие",
         [("dupre_vn", "адмирал"), ("philastre_vn", "инспектор")], [(1, "kept_vn")]),
    beat("ask_qing_vn", "Звать на помощь армию Цин", "🐉", "просить сюзерена", "p", "throne",
         "Вьетнам платит дань Пекину — пусть Пекин и выгоняет французов",
         [("tu_duc_vn", "император")], [(0, "qing_vn")]),
)
b.level("giap_tuat_vn", 1160, F, "t", "giap_tuat_signing_vn", 3,
        ["envoy_orders_vn", "hanoi_returned_vn", "giap_tuat_signing_vn", "keep_delta_vn", "ask_qing_vn"],
        ["tu_duc_vn", "nguyen_van_tuong_vn", "le_tuan_vn", "philastre_vn", "dupre_vn"], {}, [],
        [flag("dupre_vn", "treaty_vn"), nflag("philastre_vn", "kept_vn"), nflag("tu_duc_vn", "qing_vn")],
        [("envoy_orders_vn", ["tu_duc_vn", "nguyen_van_tuong_vn"]), ("hanoi_returned_vn", ["philastre_vn", "nguyen_van_tuong_vn"]),
         ("giap_tuat_signing_vn", ["dupre_vn", "le_tuan_vn", "nguyen_van_tuong_vn"])], "fact")
b.text("giap_tuat_vn", "Цена возвращённого Ханоя",
       "Франция возвращает захваченный Ханой — в обмен на договор, по которому весь юг становится французским, а Красная река открытой",
       "Сначала города возвращают — и только потом подписывают. У адмирала нет приказа на большую войну, а у императора нет армии, чтобы её выиграть.",
       "Январь 1874 года. Garnier убит, но его отряды сидят в городах дельты. Адмирал Dupré не получал из Парижа разрешения на завоевание севера: Франция едва оправилась от войны с Пруссией. Он посылает в Ханой инспектора Paul Philastre; с ним едет сановник Nguyễn Văn Tường.",
       "Paul Philastre, знаток вьетнамского права — позднее он перевёл на французский кодекс Gia Long, — считал поход Garnier самоуправством. В январе–феврале 1874 года он вместе с Nguyễn Văn Tường вернул вьетнамским властям цитадели дельты и Ханой. 15 марта в Сайгоне адмирал Dupré, Lê Tuấn и Nguyễn Văn Tường подписали договор, который во Вьетнаме зовут по году лунного календаря — Giáp Tuất. Двор признал все шесть южных провинций французскими и открыл для торговли Красную реку, Ханой и два порта. Франция простила остаток контрибуции, подарила пять пароходов, сто пушек и тысячу ружей и объявила Вьетнам «независимым от любой иностранной державы» — то есть от Китая. Lê Tuấn умер через несколько месяцев. А слова договора о «покровительстве» в Париже вскоре стали читать как протекторат.",
       "«Đại Nam thực lục»; текст договора 15 марта 1874 г.; Pierre Brocheux, Daniel Hémery, «Indochina: An Ambiguous Colonization» (2009)")

# ---------------------------------------------------------------- hoang_dieu_riviere_vn (1882–1883)
b.chars(C("hoang_dieu_vn", "Наместник Hoàng Diệu", "🏯"), C("riviere_vn", "Henri Rivière", "⚓"),
        C("ton_that_ba_vn", "Судья Tôn Thất Bá", "🪢"))
b.beats(
    beat("citadel_readied_vn", "Цитадель готовят к осаде", "🧱", "укрепить", "a", "camp_walls_m",
         "В город пришли французские солдаты. Наместник велит закладывать ворота и ставить пушки на стены",
         [("hoang_dieu_vn", "наместник", None, ["opened_vn"]), ("ton_that_ba_vn", "судья")], [(0, "ready_vn")]),
    beat("riviere_ultimatum_vn", "Ультиматум на рассвете", "💥", "штурмовать", "d", "bombardment_en",
         "Три часа на ответ, потом залп с реки. В крепости взрывается пороховой склад; наместник пишет императору последнее донесение",
         [("riviere_vn", "капитан"), ("hoang_dieu_vn", "наместник", ["ready_vn"])],
         [(0, "citadel_vn"), (1, "loyal_vn"), (1, "dead")]),
    beat("cau_giay_1883_vn", "Снова мост Cầu Giấy, 1883", "🏴", "заманить", "d", "forest_ambush",
         "«Чёрные флаги» расклеивают вызов на бой. Капитан принимает его — у того же моста, что и десять лет назад",
         [("luu_vinh_phuc_vn", "вождь «Чёрных флагов»"), ("riviere_vn", "капитан", ["citadel_vn"], ["ignored_vn"])],
         [(0, "won_vn"), (1, "dead")]),
    beat("obey_ultimatum_vn", "Явиться к капитану, как он требует", "🏳️", "подчиниться", "p", "ultimatum",
         "Ультиматум велит разоружить стены и прийти в лагерь французов. Так можно сберечь город и людей",
         [("hoang_dieu_vn", "наместник"), ("riviere_vn", "капитан")], [(0, "opened_vn")]),
    beat("ignore_challenge_vn", "Не отвечать на вызов", "⏳", "ждать", "p", "fort_t",
         "Подкрепления уже плывут. Вызов на бой — приманка, и капитан это понимает",
         [("riviere_vn", "капитан", ["citadel_vn"])], [(0, "ignored_vn")]),
)
b.level("hoang_dieu_riviere_vn", 1170, F, "b", "riviere_ultimatum_vn", 3,
        ["citadel_readied_vn", "riviere_ultimatum_vn", "cau_giay_1883_vn", "obey_ultimatum_vn", "ignore_challenge_vn"],
        ["hoang_dieu_vn", "riviere_vn", "ton_that_ba_vn", "luu_vinh_phuc_vn"], {}, [],
        [flag("hoang_dieu_vn", "loyal_vn"), flag("luu_vinh_phuc_vn", "won_vn"),
         nflag("hoang_dieu_vn", "opened_vn"), nflag("riviere_vn", "ignored_vn")],
        [("citadel_readied_vn", ["hoang_dieu_vn", "ton_that_ba_vn"]), ("riviere_ultimatum_vn", ["riviere_vn", "hoang_dieu_vn"]),
         ("cau_giay_1883_vn", ["luu_vinh_phuc_vn", "riviere_vn"])], "fact")
b.text("hoang_dieu_riviere_vn", "Последнее донесение",
       "Ханой во второй раз взят с реки, его наместник Hoàng Diệu не переживает крепость — а победитель через год гибнет у того же моста, что и Garnier",
       "История повторяется почти дословно. Наместник знает, чем кончится штурм, и всё равно не откроет ворота; капитан знает про мост — и всё равно выедет.",
       "Апрель 1882 года. По договору французы вправе охранять своих торговцев в Ханое. С отрядом в несколько сотен человек приходит capitaine de vaisseau Henri Rivière — моряк и романист. Наместник Hoàng Diệu помнит 1873 год и не верит, что гости пришли просто так.",
       "Hoàng Diệu стал укреплять цитадель. На рассвете 25 апреля 1882 года Rivière прислал ультиматум: разоружить стены и явиться к нему в лагерь; через три часа корабли открыли огонь. Судья Tôn Thất Bá, посланный на переговоры, в крепость не вернулся; внутри взорвался пороховой склад. Hoàng Diệu написал императору прощальное донесение и повесился на дереве у храма Võ Miếu. Ему было 53 года. Год спустя Lưu Vĩnh Phúc расклеил у Ханоя вызов на бой. Rivière вышел из города и 19 мая 1883 года погиб у моста Cầu Giấy — там же, где десятью годами раньше Garnier. В Париже его гибель стала доводом за большую экспедицию в Тонкин.",
       "«Đại Nam thực lục»; Hoàng Diệu, «Di biểu» (1882); Henry McAleavy, «Black Flags in Vietnam» (1968)")

# ---------------------------------------------------------------- three_kings_vn (1883–1884)
b.chars(C("ton_that_thuyet_vn", "Регент Tôn Thất Thuyết", "🗡️"), C("duc_duc_vn", "Dục Đức", "👑"),
        C("hiep_hoa_vn", "Император Hiệp Hòa", "🍵"), C("kien_phuc_vn", "Kiến Phúc", "👦"))
b.beats(
    beat("three_days_king_vn", "Три дня на троне", "⛓️", "низложить", "d", "arrest_d",
         "Регент обвиняет наследника в том, что тот исказил завещание и нарушил траур, — и отправляет его под стражу",
         [("ton_that_thuyet_vn", "регент"), ("duc_duc_vn", "наследник", None, ["crowned_vn"])],
         [(1, "deposed_vn"), (0, "kingmaker_vn")]),
    beat("poison_cup_vn", "Чаша для второго короля", "🍵", "заставить выпить яд", "d", "poison_vial",
         "При нём флот обстрелял столичные форты и подписан договор Harmand. Он ищет у французов защиты от регентов — и не успевает",
         [("ton_that_thuyet_vn", "регент", ["kingmaker_vn"], ["sidelined_vn"]), ("hiep_hoa_vn", "император")],
         [(1, "dead"), (0, "second_vn")]),
    beat("kien_phuc_throne_vn", "Мальчик на троне", "👦", "возвести на трон", "c", "coronation_b",
         "Третий король за четыре месяца — подросток. При нём подпишут договор Patenôtre и расплавят печать, полученную от Китая",
         [("ton_that_thuyet_vn", "регент", ["second_vn"]), ("kien_phuc_vn", "юный король")],
         [(1, "king_vn")]),
    beat("curb_regents_vn", "Отнять у регента войско", "📜", "сместить", "p", "court_whisper",
         "Император переводит грозного регента из военного ведомства в гражданское — подальше от солдат",
         [("hiep_hoa_vn", "император"), ("ton_that_thuyet_vn", "регент")], [(1, "sidelined_vn")]),
    beat("honor_will_vn", "Исполнить завещание до буквы", "🕯️", "короновать наследника", "p", "deathbed",
         "Покойный император назвал преемника. Второй регент, глава канцелярии, читает завещание целиком — и подчиняется ему",
         [("nguyen_van_tuong_vn", "регент"), ("duc_duc_vn", "наследник")], [(1, "crowned_vn")]),
)
b.level("three_kings_vn", 1180, F, "t", "poison_cup_vn", 3,
        ["three_days_king_vn", "poison_cup_vn", "kien_phuc_throne_vn", "curb_regents_vn", "honor_will_vn"],
        ["ton_that_thuyet_vn", "nguyen_van_tuong_vn", "duc_duc_vn", "hiep_hoa_vn", "kien_phuc_vn"], {}, [],
        [flag("kien_phuc_vn", "king_vn"), nflag("duc_duc_vn", "crowned_vn"), nflag("ton_that_thuyet_vn", "sidelined_vn")],
        [("three_days_king_vn", ["ton_that_thuyet_vn", "duc_duc_vn"]), ("poison_cup_vn", ["ton_that_thuyet_vn", "hiep_hoa_vn"]),
         ("kien_phuc_throne_vn", ["ton_that_thuyet_vn", "kien_phuc_vn"])], "fact")
b.text("three_kings_vn", "В четыре месяца — три короля",
       "После смерти Tự Đức регенты за четыре месяца меняют на троне трёх королей — пока Франция двумя договорами оформляет протекторат",
       "Королей назначает и снимает тот, у кого войско. Тронуть его самого — значит выпасть из этой очереди раньше срока.",
       "Июль 1883 года. Умирает император Tự Đức. Детей у него нет — только приёмные сыновья. В Тонкине идёт война, французский флот готовится идти к столице, а во дворце всё решают регенты: Tôn Thất Thuyết, за которым армия, и Nguyễn Văn Tường, за которым канцелярия.",
       "Tự Đức назначил наследником приёмного сына Dục Đức — и сам же приписал в завещании, что тот дурного нрава. Регенты низложили его через три дня; он умер в заточении. Следующим стал брат покойного императора, Hiệp Hòa. При нём французский флот обстрелял форты Thuận An у столицы, и 25 августа 1883 года двор подписал договор, привезённый комиссаром Harmand: протекторат. Hiệp Hòa попытался избавиться от регентов — и 29 ноября его заставили принять яд. На трон посадили 14-летнего Kiến Phúc; он умер через восемь месяцев. При нём, 6 июня 1884 года, посол Patenôtre подписал окончательный договор о протекторате, а серебряную печать, когда-то полученную от китайского императора, расплавили прямо на церемонии. Это время вьетнамцы запомнили строкой: «в четыре месяца — три короля».",
       "«Đại Nam thực lục»; тексты договоров 25 августа 1883 г. и 6 июня 1884 г.; K. W. Taylor, «A History of the Vietnamese» (2013)")

# ---------------------------------------------------------------- can_vuong_vn (1885–1888)
b.chars(C("ham_nghi_vn", "Император Hàm Nghi", "👑"), C("de_courcy_vn", "Генерал de Courcy", "🎖️"),
        C("truong_quang_ngoc_vn", "Trương Quang Ngọc", "🗝️"), C("ton_that_dam_vn", "Tôn Thất Đạm", "⛰️"))
b.beats(
    beat("hue_night_attack_vn", "Ночная атака в Huế", "🔥", "ударить первым", "d", "fire_night",
         "Генерал требует принять его через императорские ворота. В ночь на 5 июля регент бьёт по гарнизону первым — и проигрывает",
         [("ton_that_thuyet_vn", "регент"), ("de_courcy_vn", "генерал")], [(0, "fled_vn"), (1, "holds_hue_vn")]),
    beat("can_vuong_edict_vn", "Эдикт «На помощь королю»", "📜", "призвать страну", "c", "exile_tent",
         "Из горной крепости от имени тринадцатилетнего императора расходится призыв: учёные и крестьяне, поднимайтесь",
         [("ham_nghi_vn", "император", None, ["returned_vn"]), ("ton_that_thuyet_vn", "регент", ["fled_vn"])],
         [(0, "can_vuong_vn")]),
    beat("mountain_betrayal_vn", "Ночь в горной хижине", "🗝️", "выдать", "d", "capture_c",
         "Три года в горах. Начальник его охраны переходит к французам и ночью приводит своих людей к хижине",
         [("truong_quang_ngoc_vn", "начальник охраны"), ("ham_nghi_vn", "император", ["can_vuong_vn"], ["hidden_vn"])],
         [(1, "captive_vn"), (0, "turned_vn")]),
    beat("return_to_hue_vn", "Вернуться во дворец", "🏯", "вернуться", "p", "throne",
         "Французы и вдовствующие императрицы зовут его обратно: трон ждёт, никто не будет наказан",
         [("ham_nghi_vn", "император"), ("de_courcy_vn", "генерал")], [(0, "returned_vn")]),
    beat("deeper_mountains_vn", "Уйти ещё дальше, за перевалы", "⛰️", "увести", "p", "mountain_detour_pl",
         "Сын регента предлагает оставить ненадёжное убежище и уйти туда, где не найдёт никто",
         [("ton_that_dam_vn", "сын регента"), ("ham_nghi_vn", "император", ["can_vuong_vn"])], [(1, "hidden_vn")]),
)
b.level("can_vuong_vn", 1190, F, "t", "can_vuong_edict_vn", 3,
        ["hue_night_attack_vn", "can_vuong_edict_vn", "mountain_betrayal_vn", "return_to_hue_vn", "deeper_mountains_vn"],
        ["ham_nghi_vn", "ton_that_thuyet_vn", "de_courcy_vn", "truong_quang_ngoc_vn", "ton_that_dam_vn"], {}, [],
        [flag("ham_nghi_vn", "captive_vn"), nflag("ham_nghi_vn", "returned_vn"), nflag("ham_nghi_vn", "hidden_vn")],
        [("hue_night_attack_vn", ["ton_that_thuyet_vn", "de_courcy_vn"]), ("can_vuong_edict_vn", ["ham_nghi_vn", "ton_that_thuyet_vn"]),
         ("mountain_betrayal_vn", ["truong_quang_ngoc_vn", "ham_nghi_vn"])], "fact")
b.text("can_vuong_vn", "На помощь королю",
       "Юный император Hàm Nghi бежит из столицы, зовёт страну к оружию, три года скрывается в горах — и выдан начальником собственной охраны",
       "Во дворец его зовут, и он не идёт. В горах его не найти — пока рядом не окажется человек, который знает дорогу.",
       "Июль 1885 года. Протекторат подписан, но регент Tôn Thất Thuyết тайно строит в горах крепость и свозит туда казну и пушки. В Huế прибывает генерал de Courcy с тысячей солдат. На троне — тринадцатилетний Hàm Nghi.",
       "De Courcy потребовал, чтобы его со свитой приняли через главные ворота дворца, предназначенные для императора. В ночь на 5 июля 1885 года Tôn Thất Thuyết ударил по французскому гарнизону первым — и проиграл; к утру дворец был взят и разграблен. Регент увёз императора в горы, и 13 июля от имени Hàm Nghi вышел эдикт Cần Vương — «На помощь королю»: поднялись отряды учёных и крестьян, прежде всего в центре и на севере страны. Французы возвели на трон его брата Đồng Khánh. Tôn Thất Thuyết ушёл в Китай просить помощи, оставив при императоре сыновей. В ночь на 1 ноября 1888 года начальник охраны Trương Quang Ngọc, перешедший к французам, схватил Hàm Nghi. Tôn Thất Thiệp погиб, защищая его; его брат Tôn Thất Đạm, узнав о случившемся, покончил с собой. Семнадцатилетнего императора выслали в Алжир — там он прожил всю жизнь и стал художником.",
       "«Đại Nam thực lục»; эдикт Cần Vương (13 июля 1885 г.); David G. Marr, «Vietnamese Anticolonialism 1885–1925» (1971)")

# ---------------------------------------------------------------- huong_khe_rifles_vn (1886–1896)
b.chars(C("dinh_cong_trang_vn", "Đinh Công Tráng", "🎋"), C("phan_dinh_phung_vn", "Phan Đình Phùng", "📜"),
        C("cao_thang_vn", "Cao Thắng", "🔧"), C("hoang_cao_khai_vn", "Наместник Hoàng Cao Khải", "✉️"),
        C("french_colonel_vn", "Французский полковник", "🎖️"))
b.beats(
    beat("ba_dinh_siege_vn", "Осада Ba Đình", "🎋", "взять крепость", "d", "siege",
         "Три деревни среди затопленных полей, бамбук и валы из корзин с глиной. Пушки ломают их за месяц",
         [("french_colonel_vn", "осаждающий"), ("dinh_cong_trang_vn", "защитник", None, ["defeated"])],
         [(1, "fallen_vn"), (0, "badinh_vn")]),
    beat("trophy_rifles_vn", "Трофейные винтовки", "🎯", "отбить оружие", "a", "ambush_b",
         "В горах воюют иначе: налёт на колонну — и в руках повстанцев скорострельные ружья образца 1874 года",
         [("cao_thang_vn", "командир отряда"), ("french_colonel_vn", "колонна на марше", ["badinh_vn"])], [(0, "rifles_vn")]),
    beat("mountain_forge_vn", "Кузница в горах Hương Khê", "🔧", "скопировать ружьё", "a", "militia_muster",
         "Ружьё разбирают до винтика. Деревенские кузнецы делают три с половиной сотни таких же",
         [("cao_thang_vn", "оружейник", ["rifles_vn"]), ("phan_dinh_phung_vn", "вождь", None, ["surrendered_vn"])],
         [(1, "armed_vn")]),
    beat("countryman_letter_vn", "Послушать письмо земляка", "✉️", "сложить оружие", "p", "answer_letter",
         "Наместник родом из той же деревни. Он пишет: довольно крови, пожалей родные места — возвращайся",
         [("hoang_cao_khai_vn", "наместник"), ("phan_dinh_phung_vn", "вождь")], [(1, "surrendered_vn")]),
    (bait("ba_dinh_sortie_vn", "Выйти из крепости в открытое поле", "v_battle", 2, "open_battle_s", BATTLE), None),
)
b.RU = [r for r in b.RU if r]
b.level("huong_khe_rifles_vn", 1200, F, "b", "mountain_forge_vn", 3,
        ["ba_dinh_siege_vn", "trophy_rifles_vn", "mountain_forge_vn", "countryman_letter_vn", "ba_dinh_sortie_vn"],
        ["dinh_cong_trang_vn", "phan_dinh_phung_vn", "cao_thang_vn", "hoang_cao_khai_vn", "french_colonel_vn"],
        {"french_colonel_vn": ["strong", "standing"]}, [("enemy_of", "dinh_cong_trang_vn", "french_colonel_vn")],
        [flag("phan_dinh_phung_vn", "armed_vn"), flag("dinh_cong_trang_vn", "fallen_vn"),
         nflag("phan_dinh_phung_vn", "surrendered_vn"), nflag("dinh_cong_trang_vn", "defeated")],
        [("ba_dinh_siege_vn", ["french_colonel_vn", "dinh_cong_trang_vn"]), ("trophy_rifles_vn", ["cao_thang_vn", "french_colonel_vn"]),
         ("mountain_forge_vn", ["cao_thang_vn", "phan_dinh_phung_vn"])], "simplification")
b.text("huong_khe_rifles_vn", "Ружья Cao Thắng",
       "Крепость Ba Đình на равнине пала за месяц — а в горах Hương Khê повстанцы сами делают винтовки и держатся десять лет",
       "Крепость на равнине — мишень для пушек. В горах выживает тот, кто умеет добыть оружие у противника и повторить его своими руками.",
       "1886 год. Император Hàm Nghi скрывается в горах, и на его призыв откликнулись многие провинции центра и севера. В Thanh Hóa Đinh Công Tráng строит крепость прямо среди рисовых полей. В Hà Tĩnh учёный Phan Đình Phùng, когда-то первый на столичных экзаменах, уходит в горы; при нём — молодой Cao Thắng.",
       "Ba Đình — три деревни среди затопленных полей; Đinh Công Tráng и Phạm Bành обнесли их бамбуком и валами из корзин с глиной. Осада длилась с декабря 1886 года по 20 января 1887-го: у полковника Brissaud было около 3 500 солдат с артиллерией, а среди его офицеров — капитан-инженер Joffre, будущий маршал. Крепость пала, деревни стёрли с карты. В Hương Khê поступили иначе. Cao Thắng разобрал трофейные французские винтовки образца 1874 года и вместе с деревенскими кузнецами изготовил около 350 копий. Французский офицер Gosselin писал, что они отличались от настоящих лишь тем, что стволы не имели нарезов, а пружины были слабее. Cao Thắng погиб в 1893 году, в 29 лет. Наместник Hoàng Cao Khải, земляк Phan Đình Phùng, письмом звал его сложить оружие и получил учтивый отказ. Phan Đình Phùng умер от дизентерии в конце 1895 года; в 1896-м движение Cần Vương угасло.",
       "Charles Gosselin, «L'Empire d'Annam» (1904); David G. Marr, «Vietnamese Anticolonialism 1885–1925» (1971); «Đại Nam thực lục»")

# ======================================================================= Акт XII · Новый век
# ---------------------------------------------------------------- doumer_bridge_vn (1887–1902)
b.chars(C("doumer_vn", "Paul Doumer", "🌉"), C("thanh_thai_vn", "Император Thành Thái", "👑"),
        C("bridge_engineer_vn", "Инженер-мостостроитель", "📐"), C("coolie_vn", "Крестьянин из дельты", "🧺"))
b.beats(
    beat("court_treasury_vn", "Казна двора — под управлением", "💰", "забрать финансы", "p", "empty_treasury",
         "Генерал-губернатор вводит общий бюджет Индокитая; налоги Аннама отныне собирают французы, а двору платят содержание",
         [("doumer_vn", "генерал-губернатор", None, ["subsidy_vn"]), ("thanh_thai_vn", "император", None, ["resisted_vn"])],
         [(0, "budget_vn")]),
    beat("three_monopolies_vn", "Соль, опиум, рисовое вино", "🧂", "ввести монополии", "p", "salt_tax_ru",
         "Три казённые монополии наполняют бюджет. Крестьянину теперь нужны деньги — и он идёт на стройку",
         [("doumer_vn", "генерал-губернатор", ["budget_vn"]), ("coolie_vn", "налогоплательщик")],
         [(0, "monopoly_vn"), (1, "taxed_vn")]),
    beat("red_river_bridge_vn", "Мост через Красную реку", "🌉", "построить", "c", "caisson_disease_us",
         "Девятнадцать пролётов стали, опоры на тридцатиметровой глубине. Три тысячи рабочих, четыре года",
         [("doumer_vn", "генерал-губернатор", ["monopoly_vn"]), ("bridge_engineer_vn", "инженер"), ("coolie_vn", "рабочий", ["taxed_vn"])],
         [(0, "bridge_vn")]),
    beat("paris_subsidy_vn", "Просить дотацию у Парижа", "🏦", "жить в долг", "p", "bank_loan",
         "Так делали все прежние губернаторы: колония убыточна, пусть платит метрополия",
         [("doumer_vn", "генерал-губернатор")], [(0, "subsidy_vn")]),
    beat("emperor_refuses_vn", "Не отдавать казну", "🚫", "отказать", "p", "court_refuse",
         "Молодой император не ставит печать под указом о передаче налогов",
         [("thanh_thai_vn", "император"), ("doumer_vn", "генерал-губернатор")], [(0, "resisted_vn")]),
)
b.level("doumer_bridge_vn", 1210, N, "c", "red_river_bridge_vn", 3,
        ["court_treasury_vn", "three_monopolies_vn", "red_river_bridge_vn", "paris_subsidy_vn", "emperor_refuses_vn"],
        ["doumer_vn", "thanh_thai_vn", "bridge_engineer_vn", "coolie_vn"], {}, [],
        [flag("doumer_vn", "bridge_vn"), nflag("doumer_vn", "subsidy_vn"), nflag("thanh_thai_vn", "resisted_vn")],
        [("court_treasury_vn", ["doumer_vn", "thanh_thai_vn"]), ("three_monopolies_vn", ["doumer_vn", "coolie_vn"]),
         ("red_river_bridge_vn", ["doumer_vn", "bridge_engineer_vn", "coolie_vn"])], "simplification")
b.text("doumer_bridge_vn", "Мост Doumer",
       "Генерал-губернатор Doumer заставляет Индокитай платить за себя — и на эти деньги перекидывает через Красную реку мост длиной почти два километра",
       "Мост — последнее звено. Сначала нужна казна, потом — доходы в неё, и только потом сталь и рабочие руки.",
       "В 1887 году Франция объединила свои владения в Индокитайский союз, но десять лет он жил на дотации из Парижа. В 1897 году в Ханой приезжает новый генерал-губернатор — Paul Doumer, сын железнодорожного рабочего, бывший министр финансов. На троне в Huế — юный Thành Thái.",
       "За пять лет Doumer сделал колонию самоокупаемой: общий бюджет Индокитая, финансы двора в Huế — под французским управлением, казённые монополии на соль, опиум и рисовое вино. Для крестьян это означало новые платежи деньгами и дорогую соль. На эти доходы и на заём в 200 миллионов франков строили железные дороги и мост через Красную реку в Ханое по проекту фирмы Daydé et Pillé: 19 стальных пролётов, почти 1 700 метров. Строили его с 1899 по 1902 год более трёх тысяч вьетнамских рабочих; опоры ставили в кессонах на глубине до 30 метров. Мост открыли 28 февраля 1902 года в присутствии императора Thành Thái и назвали именем генерал-губернатора. Сегодня это мост Long Biên — по нему до сих пор ходят поезда.",
       "Paul Doumer, «L'Indo-Chine française (Souvenirs)» (1905); Pierre Brocheux, Daniel Hémery, «Indochina: An Ambiguous Colonization» (2009)")

# ---------------------------------------------------------------- yen_the_tiger_vn (1884–1913)
b.chars(C("hoang_hoa_tham_vn", "Hoàng Hoa Thám", "🐅"), C("ba_ba_can_vn", "Bà Ba Cẩn", "🌿"),
        C("gallieni_vn", "Полковник Gallieni", "🎖️"), C("le_hoan_1909_vn", "Наместник Lê Hoan", "📜"))
b.beats(
    beat("gallieni_columns_vn", "Колонны идут на Yên Thế", "🌲", "взять укрепления", "p", "forest_ambush",
         "Полковник берёт лесные форты один за другим — и находит их пустыми: вождь ушёл тропами",
         [("gallieni_vn", "полковник"), ("hoang_hoa_tham_vn", "вождь", None, ["official_vn", "defeated"])], [(1, "slipped_vn")]),
    beat("phon_xuong_truce_vn", "Плуг в Phồn Xương", "🌾", "заключить перемирие", "a", "return_plough",
         "Колонии дешевле договориться. Вождь получает землю, пашет и строит; рядом — третья жена, его советница",
         [("hoang_hoa_tham_vn", "вождь", ["slipped_vn"]), ("ba_ba_can_vn", "жена и советница")], [(0, "farmer_vn")]),
    beat("yen_the_1909_vn", "Большая облава 1909 года", "⚔️", "окружить", "d", "open_battle_s",
         "После одиннадцати лет мира на Yên Thế идут тысячи солдат и отряды наместника. Вождь снова уходит в лес — теперь уже навсегда",
         [("le_hoan_1909_vn", "наместник"), ("hoang_hoa_tham_vn", "вождь", ["farmer_vn"])], [(1, "hunted_vn")]),
    beat("take_rank_vn", "Принять чин и уехать из Yên Thế", "🎗️", "пойти на службу", "p", "court_purse",
         "Другие лесные вожди уже взяли должности и жалованье. Предлагают и ему",
         [("hoang_hoa_tham_vn", "вождь"), ("le_hoan_1909_vn", "наместник")], [(0, "official_vn")]),
    (bait("yen_the_field_vn", "Принять бой в открытом поле", "v_battle", 2, "battlefield", BATTLE), None),
)
b.RU = [r for r in b.RU if r]
b.level("yen_the_tiger_vn", 1220, N, "b", "phon_xuong_truce_vn", 3,
        ["gallieni_columns_vn", "phon_xuong_truce_vn", "yen_the_1909_vn", "take_rank_vn", "yen_the_field_vn"],
        ["hoang_hoa_tham_vn", "ba_ba_can_vn", "gallieni_vn", "le_hoan_1909_vn"],
        {"gallieni_vn": ["strong", "standing"]}, [("enemy_of", "hoang_hoa_tham_vn", "gallieni_vn")],
        [flag("hoang_hoa_tham_vn", "farmer_vn"), flag("hoang_hoa_tham_vn", "hunted_vn"),
         nflag("hoang_hoa_tham_vn", "official_vn"), nflag("hoang_hoa_tham_vn", "defeated")],
        [("gallieni_columns_vn", ["gallieni_vn", "hoang_hoa_tham_vn"]), ("phon_xuong_truce_vn", ["hoang_hoa_tham_vn", "ba_ba_can_vn"]),
         ("yen_the_1909_vn", ["le_hoan_1909_vn", "hoang_hoa_tham_vn"])], "simplification")
b.text("yen_the_tiger_vn", "Тигр Yên Thế",
       "Лесной вождь Hoàng Hoa Thám ускользает от колонн, выторговывает себе одиннадцать лет мира — и воюет почти тридцать лет",
       "Его сила — не в победах, а в том, что его нельзя поймать. Пока он неуловим, с ним выгоднее договориться; чин и открытое поле лишают его главного.",
       "1890-е годы. Движение «На помощь королю» разбито, но в лесистых холмах Yên Thế к северу от Ханоя держится крестьянский вождь Hoàng Hoa Thám — Đề Thám. Усмирять край послан полковник Gallieni.",
       "В 1894 году люди Đề Thám захватили на железной дороге французского подрядчика Chesnay и обменяли его на выкуп и первое перемирие. Осенью 1895 года полковник Joseph Gallieni — будущий защитник Парижа 1914 года — взял его укрепления, но не его самого. В 1897 году заключили второе перемирие: Đề Thám получил землю у Phồn Xương и одиннадцать лет пахал, строил и принимал у себя противников колониальной власти. Его третья жена Đặng Thị Nho, известная как Bà Ba Cẩn, по преданию была ему советницей и сама ходила в бой. В 1909 году против него двинули тысячи солдат и отряды наместника Lê Hoan. Bà Ba Cẩn схватили и в 1910 году отправили в ссылку в Гвиану — в пути она погибла. Đề Thám убили 10 февраля 1913 года. В народе его звали «священным тигром Yên Thế».",
       "Claude Gendre, «Le Dê Thám: un résistant vietnamien à la colonisation française» (2007); David G. Marr, «Vietnamese Anticolonialism 1885–1925» (1971)")

# ---------------------------------------------------------------- dong_du_vn (1905–1912)
b.chars(C("phan_boi_chau_vn", "Phan Bội Châu", "🖌️"), C("cuong_de_vn", "Принц Cường Để", "👑"),
        C("liang_qichao_vn", "Лян Цичао", "📰"), C("tang_bat_ho_vn", "Tăng Bạt Hổ", "🧭"),
        C("nguyen_thuong_hien_vn", "Nguyễn Thượng Hiền", "📜"))
b.beats(
    beat("secret_passage_vn", "Тайный путь в Японию", "⛵", "уплыть", "a", "night_flight",
         "Япония только что победила Россию. Дорогу туда знает старый повстанец, уже бывавший на островах",
         [("tang_bat_ho_vn", "проводник"), ("phan_boi_chau_vn", "путник")], [(1, "japan_vn")]),
    beat("brush_talk_vn", "Беседа кистью в Иокогаме", "🖌️", "выслушать совет", "a", "codex_book",
         "Общего языка у них нет — они пишут друг другу иероглифами. Совет изгнанника: не оружие, а книги и ученики",
         [("liang_qichao_vn", "изгнанник-реформатор"), ("phan_boi_chau_vn", "гость", ["japan_vn"], ["arms_vn"])],
         [(1, "dongdu_vn")]),
    beat("canton_1912_vn", "Кантон, 1912: республика", "🚩", "основать общество", "c", "council_b",
         "Студентов из Японии выслали, но в Китае пала империя. Изгнанники голосуют: цель — не трон, а республика",
         [("phan_boi_chau_vn", "основатель", ["dongdu_vn"], ["monarchist_vn"]), ("nguyen_thuong_hien_vn", "соратник")],
         [(0, "republic_vn")]),
    beat("wait_rifles_vn", "Ждать японских винтовок", "⏳", "просить оружие", "p", "harbor",
         "Он приехал за оружием и солдатами. Можно обивать пороги министров, пока не дадут",
         [("phan_boi_chau_vn", "проситель", ["japan_vn"])], [(0, "arms_vn")]),
    beat("prince_throne_vn", "Вернуть трон принцу", "👑", "стоять за монархию", "p", "throne",
         "Принц — прямой потомок основателя династии. Старая программа проста: изгнать французов и посадить его на трон",
         [("cuong_de_vn", "принц"), ("phan_boi_chau_vn", "вождь движения", ["dongdu_vn"])], [(1, "monarchist_vn")]),
)
b.level("dong_du_vn", 1230, N, "t", "brush_talk_vn", 3,
        ["secret_passage_vn", "brush_talk_vn", "canton_1912_vn", "wait_rifles_vn", "prince_throne_vn"],
        ["phan_boi_chau_vn", "cuong_de_vn", "liang_qichao_vn", "tang_bat_ho_vn", "nguyen_thuong_hien_vn"], {}, [],
        [flag("phan_boi_chau_vn", "republic_vn"), nflag("phan_boi_chau_vn", "arms_vn"), nflag("phan_boi_chau_vn", "monarchist_vn")],
        [("secret_passage_vn", ["tang_bat_ho_vn", "phan_boi_chau_vn"]), ("brush_talk_vn", ["liang_qichao_vn", "phan_boi_chau_vn"]),
         ("canton_1912_vn", ["phan_boi_chau_vn", "nguyen_thuong_hien_vn"])], "fact")
b.text("dong_du_vn", "Путешествие на Восток",
       "Phan Bội Châu едет в Японию за оружием, а привозит оттуда идею: учить молодёжь — и через семь лет приходит от монархии к республике",
       "Он ехал за винтовками. Тот, кто его принял, предложил другое оружие. А принц останется знаменем, но уже не целью.",
       "1905 год. Маленькая азиатская Япония разбила огромную Россию — и вся Азия смотрит на Токио. Phan Bội Châu, лучший на экзаменах в Nghệ An и основатель тайного общества, решает плыть туда за помощью. С ним — Tăng Bạt Hổ, знающий дорогу.",
       "В Иокогаме его принял китайский реформатор-изгнанник Лян Цичао. Говорить им было не на чем, и они беседовали письменно, иероглифами — такую беседу называют «разговор кистью». Лян отсоветовал звать в страну чужую армию и предложил писать и учить. Так появились книга «История утраты Вьетнама» (1905) и движение Đông Du — «Путешествие на Восток»: к 1908 году в японских школах учились около двухсот вьетнамцев, а знаменем движения стал принц Cường Để, потомок основателя династии. Но в 1907 году Япония заключила соглашение с Францией; студентов распустили, а в 1909-м Phan Bội Châu выслали. После китайской революции он в 1912 году основал в Кантоне Việt Nam Quang Phục Hội — «Общество возрождения Вьетнама». Большинством голосов оно выбрало целью не монархию, а республику; Cường Để остался его председателем.",
       "Phan Bội Châu, «Ngục trung thư» (1914) и «Phan Bội Châu niên biểu»; David G. Marr, «Vietnamese Anticolonialism 1885–1925» (1971)")

# ---------------------------------------------------------------- dong_kinh_school_vn (1907–1908)
b.chars(C("luong_van_can_vn", "Lương Văn Can", "🏫"), C("phan_chau_trinh_vn", "Phan Châu Trinh", "🗣️"),
        C("tran_quy_cap_vn", "Trần Quý Cáp", "🖋️"), C("huynh_thuc_khang_vn", "Huỳnh Thúc Kháng", "📜"),
        C("resident_vn", "Французский резидент", "🎩"))
b.beats(
    beat("hang_dao_school_vn", "Школа на улице Hàng Đào", "🏫", "открыть школу", "a", "free_school_fr",
         "Бесплатно, латиницей вместо иероглифов, с географией и арифметикой — и с лекциями о том, как народу встать на ноги",
         [("luong_van_can_vn", "директор", None, ["old_school_vn"]), ("phan_chau_trinh_vn", "лектор", None, ["arms_vn"])],
         [(0, "school_vn"), (1, "lectured_vn")]),
    beat("quang_nam_learning_vn", "Новое учение в Quảng Nam", "✂️", "нести в деревни", "a", "deulino_village",
         "Школы, торговые товарищества, короткая стрижка вместо пучка — движение обновления идёт по центру страны",
         [("phan_chau_trinh_vn", "проповедник обновления", ["lectured_vn"]), ("huynh_thuc_khang_vn", "земляк и соратник")],
         [(1, "movement_vn")]),
    beat("tax_trials_1908_vn", "Суды после налоговых протестов", "⛓️", "осудить", "d", "arrest_d",
         "Тысячи крестьян просят убавить подати. Власти ищут зачинщиков среди учёных: одному — казнь, другому — каторжный остров",
         [("resident_vn", "резидент"), ("huynh_thuc_khang_vn", "обвиняемый", ["movement_vn"]), ("tran_quy_cap_vn", "обвиняемый")],
         [(1, "condao_vn"), (2, "dead")]),
    beat("exam_school_vn", "Учить по-старому — к экзаменам", "📚", "держаться канона", "p", "codex_book",
         "Конфуцианские экзамены ещё не отменены, и чин по-прежнему дают за знание классиков",
         [("luong_van_can_vn", "учитель")], [(0, "old_school_vn")]),
    beat("overseas_arms_vn", "Искать оружие за морем", "⚓", "готовить восстание", "p", "harbor",
         "Он был в Японии и видел, чем заняты изгнанники. Можно пойти их дорогой: тайные общества и винтовки",
         [("phan_chau_trinh_vn", "изгнанник")], [(0, "arms_vn")]),
)
b.level("dong_kinh_school_vn", 1240, N, "t", "hang_dao_school_vn", 3,
        ["hang_dao_school_vn", "quang_nam_learning_vn", "tax_trials_1908_vn", "exam_school_vn", "overseas_arms_vn"],
        ["luong_van_can_vn", "phan_chau_trinh_vn", "tran_quy_cap_vn", "huynh_thuc_khang_vn", "resident_vn"], {}, [],
        [flag("luong_van_can_vn", "school_vn"), flag("huynh_thuc_khang_vn", "condao_vn"),
         nflag("luong_van_can_vn", "old_school_vn"), nflag("phan_chau_trinh_vn", "arms_vn")],
        [("hang_dao_school_vn", ["luong_van_can_vn", "phan_chau_trinh_vn"]), ("quang_nam_learning_vn", ["phan_chau_trinh_vn", "huynh_thuc_khang_vn"]),
         ("tax_trials_1908_vn", ["resident_vn", "huynh_thuc_khang_vn", "tran_quy_cap_vn"])], "simplification")
b.text("dong_kinh_school_vn", "Бесплатная школа",
       "Учёные открывают в Ханое бесплатную школу нового типа — а после налоговых протестов 1908 года оказываются на каторжном острове",
       "Их оружие — не винтовки, а азбука. Но когда за податями придут крестьяне, отвечать за это будут учителя.",
       "1907 год. Старые экзамены по конфуцианским книгам доживают последние годы. Phan Châu Trinh, оставивший чиновничью службу, объезжает страну с простой мыслью: силой французов не прогнать, сначала надо выучить народ. В Ханое его слушает купец и учёный Lương Văn Can.",
       "В марте 1907 года в доме Lương Văn Can на улице Hàng Đào открылась Đông Kinh Nghĩa Thục — «Общедоступная школа Тонкина». Учили бесплатно, латиницей quốc ngữ вместо иероглифов, с географией, арифметикой и естествознанием; были и классы для девочек. Учеников набралось около тысячи. Phan Châu Trinh читал там лекции; его девиз — «просвещать народ, поднимать его дух, улучшать его жизнь». Через девять месяцев школу закрыли. Весной 1908 года в Quảng Nam тысячи крестьян пришли к властям просить убавить налоги и повинности, и протесты охватили весь центр страны. Виновными объявили реформаторов: Trần Quý Cáp казнили, Huỳnh Thúc Kháng провёл на каторжном острове Côn Đảo тринадцать лет. Phan Châu Trinh был приговорён к смерти, помилован и отправлен на тот же остров; в 1910 году по ходатайству французской Лиги прав человека его вернули с каторги, а в 1911-м он уехал во Францию.",
       "Huỳnh Thúc Kháng, «Thi tù tùng thoại» (1939); Vũ Đức Bằng, «The Dong Kinh Free School Movement, 1907–1908» (1973); David G. Marr, «Vietnamese Anticolonialism 1885–1925» (1971)")

# ---------------------------------------------------------------- van_ba_vn (1911)
b.chars(C("nguyen_tat_thanh_vn", "Nguyễn Tất Thành", "🧳"), C("saigon_friend_vn", "Друг из Сайгона", "🤝"),
        C("ship_recruiter_vn", "Вербовщик пароходной компании", "📋"), C("ship_captain_vn", "Капитан парохода", "⚓"))
b.beats(
    beat("saigon_quay_vn", "Разговор у причала", "🤝", "решиться", "a", "harbor",
         "Он хочет увидеть Францию и другие страны своими глазами и зовёт с собой друга. Друг остаётся — он поедет один",
         [("nguyen_tat_thanh_vn", "уезжающий", None, ["teacher_vn", "east_vn"]), ("saigon_friend_vn", "друг")],
         [(0, "decided_vn")]),
    beat("galley_hire_vn", "Помощник повара Văn Ba", "📋", "наняться", "a", "royal_kitchen",
         "Денег на билет нет. Зато на пароходе нужны руки на кухне — он записывается под именем Văn Ba",
         [("ship_recruiter_vn", "вербовщик"), ("nguyen_tat_thanh_vn", "новичок", ["decided_vn"])], [(1, "hired_vn")]),
    beat("latouche_sails_vn", "«Amiral Latouche-Tréville» отходит", "🚢", "отплыть", "c", "emigrant_aid_us",
         "5 июня 1911 года пароход выходит из Сайгона в Марсель",
         [("ship_captain_vn", "капитан"), ("nguyen_tat_thanh_vn", "помощник повара", ["hired_vn"])], [(1, "sailed_vn")]),
    beat("duc_thanh_school_vn", "Остаться учителем в Phan Thiết", "🏫", "учить детей", "p", "free_school_fr",
         "В школе Dục Thanh его помнят и ждут: учить детей — тоже достойное дело",
         [("nguyen_tat_thanh_vn", "учитель")], [(0, "teacher_vn")]),
    beat("eastern_road_vn", "Ехать на Восток, в Японию", "🗾", "выбрать другой путь", "p", "exile_road",
         "Путь, которым шло поколение его отца. Но к 1911 году вьетнамских студентов из Японии уже выслали",
         [("nguyen_tat_thanh_vn", "путник")], [(0, "east_vn")]),
)
b.level("van_ba_vn", 1250, N, "c", "latouche_sails_vn", 3,
        ["saigon_quay_vn", "galley_hire_vn", "latouche_sails_vn", "duc_thanh_school_vn", "eastern_road_vn"],
        ["nguyen_tat_thanh_vn", "saigon_friend_vn", "ship_recruiter_vn", "ship_captain_vn"], {}, [],
        [flag("nguyen_tat_thanh_vn", "sailed_vn"), nflag("nguyen_tat_thanh_vn", "teacher_vn"), nflag("nguyen_tat_thanh_vn", "east_vn")],
        [("saigon_quay_vn", ["nguyen_tat_thanh_vn", "saigon_friend_vn"]), ("galley_hire_vn", ["ship_recruiter_vn", "nguyen_tat_thanh_vn"]),
         ("latouche_sails_vn", ["ship_captain_vn", "nguyen_tat_thanh_vn"])], "fact")
b.text("van_ba_vn", "Văn Ba покидает Сайгон",
       "Молодой учитель Nguyễn Tất Thành нанимается на французский пароход помощником повара и уплывает увидеть мир",
       "Билета у него нет и не будет. Чтобы уплыть, нужно место в команде — а ещё раньше нужно решиться.",
       "Июнь 1911 года, Сайгон. Nguyễn Tất Thành двадцать один год; его отец, учёный и бывший чиновник, уволен со службы. Сам он недавно оставил место учителя в Phan Thiết и хочет своими глазами увидеть Францию и другие страны. У причала стоит пароход «Amiral Latouche-Tréville».",
       "3 июня 1911 года в списки команды парохода «Amiral Latouche-Tréville» компании Chargeurs Réunis вписали нового помощника повара по имени Văn Ba. 5 июня судно вышло из Сайгона и через Сингапур, Коломбо и Порт-Саид 6 июля пришло в Марсель. По поздним воспоминаниям, он звал с собой друга, но тот не решился. Работа на кухне была тяжёлой, а в свободные часы он читал и учил язык. Следующие годы он провёл в плаваниях и на заработках в разных странах; об этом времени известно немного. Домой он вернётся только через тридцать лет. Позднее он станет известен как Hồ Chí Minh. Причал, от которого ушёл пароход, сохранился — это Nhà Rồng, «Дом дракона».",
       "Список команды парохода «Amiral Latouche-Tréville» (1911); William J. Duiker, «Ho Chi Minh: A Life» (2000); Sophie Quinn-Judge, «Ho Chi Minh: The Missing Years, 1919–1941» (2002)")

# ---------------------------------------------------------------- duy_tan_plot_vn (1916)
b.chars(C("duy_tan_vn", "Император Duy Tân", "🎣"), C("tran_cao_van_vn", "Trần Cao Vân", "📜"),
        C("thai_phien_vn", "Thái Phiên", "🕯️"), C("ton_that_de_vn", "Страж Tôn Thất Đề", "🛡️"))
b.beats(
    beat("hau_ho_fishing_vn", "Рыбалка на озере Hậu Hồ", "🎣", "сговориться", "a", "black_river",
         "Двое заговорщиков приходят к дворцовому озеру под видом рыболовов. Третий рыболов — император",
         [("tran_cao_van_vn", "учёный"), ("thai_phien_vn", "организатор"), ("duy_tan_vn", "император", None, ["petition_vn"])],
         [(2, "joined_vn")]),
    beat("palace_night_exit_vn", "Ночью из дворца", "🌙", "уйти к восставшим", "a", "night_flight",
         "Переодетый император выходит за стены Запретного города: сигнал к восстанию должен дать он сам",
         [("ton_that_de_vn", "страж"), ("duy_tan_vn", "император", ["joined_vn"], ["stayed_vn"])], [(1, "out_vn")]),
    beat("disarmed_barracks_vn", "Казармы заперты", "⛓️", "схватить", "d", "disarm_garrison_pl",
         "О заговоре узнали: у солдат отобрали оружие. Сигнала нет. Через три дня беглеца находят",
         [("resident_vn", "резидент"), ("duy_tan_vn", "император", ["out_vn"])], [(1, "exiled_vn")]),
    beat("stay_in_palace_vn", "Остаться во дворце", "🏯", "переждать", "p", "palace_chapel",
         "План раскрыт. Если никуда не выходить, доказать его участие будет нечем",
         [("duy_tan_vn", "император", ["joined_vn"])], [(0, "stayed_vn")]),
    beat("treaty_petition_vn", "Требовать пересмотра договора", "📜", "спорить по закону", "p", "court_refuse",
         "Юный император хочет говорить с резидентом о договоре 1884 года. Его вежливо выслушают",
         [("duy_tan_vn", "император"), ("resident_vn", "резидент")], [(0, "petition_vn")]),
)
b.level("duy_tan_plot_vn", 1260, N, "t", "hau_ho_fishing_vn", 3,
        ["hau_ho_fishing_vn", "palace_night_exit_vn", "disarmed_barracks_vn", "stay_in_palace_vn", "treaty_petition_vn"],
        ["duy_tan_vn", "tran_cao_van_vn", "thai_phien_vn", "ton_that_de_vn", "resident_vn"], {}, [],
        [flag("duy_tan_vn", "exiled_vn"), nflag("duy_tan_vn", "stayed_vn"), nflag("duy_tan_vn", "petition_vn")],
        [("hau_ho_fishing_vn", ["tran_cao_van_vn", "thai_phien_vn", "duy_tan_vn"]), ("palace_night_exit_vn", ["ton_that_de_vn", "duy_tan_vn"]),
         ("disarmed_barracks_vn", ["resident_vn", "duy_tan_vn"])], "fact")
b.text("duy_tan_plot_vn", "Император-заговорщик",
       "Пятнадцатилетний император Duy Tân тайно уходит из дворца, чтобы возглавить восстание, — и платит за это троном",
       "Заговор держится на солдатах, которых вот-вот увезут в Европу. Император мог бы пересидеть провал за стенами — но он уже сделал выбор.",
       "1916 год. В Европе идёт война, и Франция набирает в Индокитае солдат и рабочих. На троне в Huế — Duy Tân: его посадили туда ребёнком, когда низложили его отца Thành Thái. Теперь ему пятнадцать, и к нему ищут дорогу люди из тайного общества.",
       "Весной 1916 года с императором тайно связались Trần Cao Vân и Thái Phiên из «Общества возрождения Вьетнама»: они встретились у озера Hậu Hồ под видом рыболовов. План опирался на вьетнамских солдат, собранных в Huế и соседних провинциях перед отправкой на фронт. Восстание назначили на ночь с 3 на 4 мая, но о нём узнали: солдат заперли в казармах и разоружили. Duy Tân всё же ушёл из дворца — и 6 мая был схвачен. Trần Cao Vân, Thái Phiên, Tôn Thất Đề и Nguyễn Quang Siêu были казнены 17 мая; перед казнью Trần Cao Vân просил возложить всю вину на него и пощадить императора. Duy Tân был низложен и в ноябре 1916 года вместе с отцом выслан на остров Реюньон в Индийском океане.",
       "«Đại Nam thực lục chính biên đệ lục kỷ phụ biên»; David G. Marr, «Vietnamese Anticolonialism 1885–1925» (1971); Pierre Brocheux, Daniel Hémery, «Indochina: An Ambiguous Colonization» (2009)")

# ---------------------------------------------------------------- thai_nguyen_1917_vn (1917–1918) — финал главы
b.chars(C("trinh_van_can_vn", "Сержант Trịnh Văn Cấn", "🎖️"), C("luong_ngoc_quyen_vn", "Lương Ngọc Quyến", "⛓️"),
        C("do_huu_vi_vn", "Капитан Đỗ Hữu Vị", "✈️"), C("darles_vn", "Резидент Darles", "🎩"))
b.beats(
    beat("garde_grievance_vn", "Служба под началом резидента", "⛓️", "терпеть", "p", "genoa_prison",
         "Сержант служит в колониальной страже. Резидент провинции крут и с узниками, и с охраной",
         [("darles_vn", "резидент"), ("trinh_van_can_vn", "сержант стражи", None, ["shipped_vn", "waited_vn"])],
         [(1, "resentful_vn")]),
    beat("chained_prisoner_vn", "Узник в кандалах", "🕯️", "сговориться", "a", "uncle_jail_ru",
         "В тюрьме сидит офицер, учившийся военному делу в Японии. Сержант, который его стережёт, приходит к нему за советом",
         [("luong_ngoc_quyen_vn", "узник"), ("trinh_van_can_vn", "сержант стражи", ["resentful_vn"])],
         [(1, "plan_vn"), (0, "adviser_vn")]),
    beat("thai_nguyen_night_vn", "Ночь на 31 августа", "🚩", "поднять знамя", "c", "storm_barracks_pl",
         "Стража открывает камеры и занимает город. Над Thái Nguyên — знамя с пятью звёздами; оно провисит до 5 сентября",
         [("trinh_van_can_vn", "вождь восстания", ["plan_vn"], ["shipped_vn", "waited_vn"]), ("luong_ngoc_quyen_vn", "советник", ["adviser_vn"])],
         [(0, "held_vn")]),
    beat("sail_to_front_vn", "Уплыть на войну во Францию", "✈️", "записаться на фронт", "p", "verdun_shelling_fr",
         "Девяносто тысяч земляков уже там — в окопах и на заводах. Среди них был и лётчик, капитан из Chợ Lớn",
         [("do_huu_vi_vn", "офицер"), ("trinh_van_can_vn", "сержант стражи")], [(1, "shipped_vn")]),
    beat("wait_war_end_vn", "Ждать конца войны", "⏳", "отложить", "p", "back_room",
         "Выступление уже откладывали. Можно отложить ещё раз — до лучших времён",
         [("trinh_van_can_vn", "сержант стражи")], [(0, "waited_vn")]),
)
b.level("thai_nguyen_1917_vn", 1270, N, "b", "thai_nguyen_night_vn", 3,
        ["garde_grievance_vn", "chained_prisoner_vn", "thai_nguyen_night_vn", "sail_to_front_vn", "wait_war_end_vn"],
        ["trinh_van_can_vn", "luong_ngoc_quyen_vn", "do_huu_vi_vn", "darles_vn"], {}, [],
        [flag("trinh_van_can_vn", "held_vn"), nflag("trinh_van_can_vn", "shipped_vn"), nflag("trinh_van_can_vn", "waited_vn")],
        [("garde_grievance_vn", ["darles_vn", "trinh_van_can_vn"]), ("chained_prisoner_vn", ["luong_ngoc_quyen_vn", "trinh_van_can_vn"]),
         ("thai_nguyen_night_vn", ["trinh_van_can_vn", "luong_ngoc_quyen_vn"])], "simplification")
b.text("thai_nguyen_1917_vn", "Знамя над Thái Nguyên",
       "Сержант колониальной стражи и узник в кандалах на несколько дней поднимают над городом своё знамя — пока девяносто тысяч их земляков воюют и работают во Франции",
       "Восстание рождается там, где власть сама свела вместе тех, кто с оружием, и тех, кто знает, что с ним делать.",
       "1917 год. Третий год Великой войны. Десятки тысяч вьетнамцев увезены во Францию — солдатами и рабочими. В городе Thái Nguyên к северу от Ханоя стоит большая тюрьма; её стережёт туземная стража, где служит сержант Trịnh Văn Cấn. Среди узников — Lương Ngọc Quyến, сын директора закрытой ханойской школы.",
       "В ночь на 31 августа 1917 года стража тюрьмы во главе с сержантом Trịnh Văn Cấn — Đội Cấn — убила своего командира Noël, открыла камеры и заняла город. Советником восставших стал Lương Ngọc Quyến, учившийся в японской военной школе; кандалы искалечили ему ноги. Над городом подняли знамя с пятью звёздами. 5 сентября французские войска вернули Thái Nguyên, Lương Ngọc Quyến погиб, а Đội Cấn отбивался в горах до января 1918 года. Резидент провинции Darles, известный жестокостью к охране и узникам, получил официальное взыскание. А во Франции в те годы находилось около девяноста тысяч вьетнамцев — солдат и рабочих военных заводов; лётчик, капитан Đỗ Hữu Vị, погиб на Сомме в 1916 году. В ноябре 1918 года война кончилась. Десятки тысяч человек поплыли домой, повидав окопы, заводы и города Европы, — и что они привезут с собой, в 1918 году не знал ещё никто.",
       "Peter Zinoman, «Colonial Prisons and Anti-Colonial Resistance in French Indochina: The Thai Nguyen Rebellion, 1917» (Modern Asian Studies, 2000); Kimloan Vu-Hill, «Coolies into Rebels: Impact of World War I on French Indochina» (2011)")

CH, SC, RU, LV, TX = b.CH, b.SC, b.RU, b.LV, b.TX

if __name__ == "__main__":
    b.run()
