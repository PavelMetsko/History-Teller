"""Vietnam editorial pass, order 79–116. Card identities remain stable."""
def apply(n, s, captions, subs, directions):
    if not 79 <= n <= 116:
        return
    key = s['key']
    ru, vi, en = (s['copy'][lang] for lang in ('ru', 'vi', 'en'))

    def put(field, russian, vietnamese, english):
        # Numeric suffixes index the card, clue or outcome within this puzzle.
        for lang, value in zip(('ru', 'vi', 'en'), (russian, vietnamese, english)):
            t = s['copy'][lang]
            if field.startswith('beat'):
                if captions is not None:
                    captions[key][lang][int(field[-1])] = value
            elif field[-1].isdigit():
                t[field[:-1]][int(field[-1])] = value
            else:
                t[field] = value

    if n == 79:
        # https://www.iseas.edu.sg/wp-content/uploads/pdfs/nscwps25.pdf#page=22
        put('names1', 'Советник Чан Тху До', 'Thái sư Trần Thủ Độ', 'Adviser Trần Thủ Độ')
        put('names2', 'Воин Ле Фу Чан', 'Tướng Lê Phụ Trần', 'Warrior Lê Phụ Trần')
        put('names3', 'Урянхадай', 'Ngột Lương Hợp Thai', 'Uriyangkhadai')
        put('scenes1', 'Совет после поражения', 'Bàn kế sau trận thua', 'Advice after defeat')
        put('intro',
            'За пять лет многое изменилось. Монголы захватили Юньнань и требуют покорности от Дайвьета. В январе 1258 года всадники Урянхадая идут к столице. Король Чан Кань выводит боевых слонов. Рядом с ним воин Ле Фу Чан. Кто прикроет короля, если слоны испугаются стрел?',
            'Năm năm sau, quân Mông Cổ đã chiếm Vân Nam và đòi Đại Việt quy phục. Tháng 1 năm 1258, kỵ binh của Ngột Lương Hợp Thai tiến về Thăng Long. Vua Trần Cảnh đưa voi chiến ra trận. Bên cạnh vua có tướng Lê Phụ Trần. Nếu voi hoảng sợ trước làn tên, ai sẽ che chở cho vua?',
            'Five years later, the Mongols have taken Yunnan and demand that Đại Việt submit. In January 1258 Uriyangkhadai’s riders advance on the capital. King Trần Cảnh leads out his elephants with Lê Phụ Trần at his side. Who will protect the king if the arrows panic the elephants?')
        put('prompts0', 'Кто рядом с королём под обстрелом? Кто командует лучниками?', 'Ai ở bên vua dưới làn tên? Ai chỉ huy quân bắn tên?', 'Who stands beside the king under fire? Who leads the archers?')
        put('prompts1', 'С кем король посоветуется после отступления?', 'Vua bàn kế với vị thái sư nào sau khi rút quân?', 'Which adviser can the king turn to after retreating?')
    elif n == 81:
        put('beat2', 'Крестьянин работает на земле князя.', 'Người nông dân làm trên đất của vương hầu.', 'The farmer works on the prince’s land.')
    elif n == 82:
        put('beat0', 'Писец собрал записи. Дальше историк пишет сам.', 'Người chép sách đã gom đủ tài liệu. Sử gia tự viết bộ sử.', 'The scribe gathered the records. The historian writes alone.')
        put('prompts1', 'Писец собрал свитки. Кто сам напишет летопись?', 'Tài liệu đã đủ. Ai đích thân viết bộ sử?', 'The records are ready. Who writes the chronicle himself?')
        ru['fact'] = ru['fact'].replace('историю в 30 книгах', '«Историю Дайвьета» в 30 книгах')
        en['fact'] = en['fact'].replace('a history in 30 volumes', 'a 30-volume History of Đại Việt')
    elif n == 84:
        # https://baotanglichsu.vn/VI/Articles/3096/12006/tran-djanh-kinh-djong-ca-the-gioi-cua-nguoi-viet.html
        put('names1', 'Юный князь Чан Куок Тоан', 'Trần Quốc Toản còn trẻ', 'Young prince Trần Quốc Toản')
        put('names2', 'Полководец Чан Хынг Дао', 'Tướng Trần Hưng Đạo', 'General Trần Hưng Đạo')
        put('intro',
            'В 1282 году Хубилай, покоривший Сун, требует пропустить войска Юань на юг для нападения на Чампу. Дайвьет отказывает. Чан Тхань Тонг уже передал трон сыну Чан Нян Тонгу. Молодой король созывает князей. Один из них ещё подросток. Пустят ли его на совет?',
            'Năm 1282, sau khi thôn tính nhà Tống, Hốt Tất Liệt đòi mượn đường qua Đại Việt để đưa quân Nguyên xuống đánh Champa. Đại Việt từ chối. Trần Thánh Tông đã nhường ngôi cho con là Trần Nhân Tông. Vua trẻ triệu các vương hầu. Có người còn ở tuổi thiếu niên. Liệu chàng có được dự bàn?',
            'In 1282 Kublai Khan, conqueror of the Song, demands passage for his Yuan army through Đại Việt to attack Champa to the south. Đại Việt refuses. Trần Thánh Tông has passed the throne to his son Trần Nhân Tông. The new king summons the princes. One is still a boy. Will they let him join the council?')
        put('scenes2', 'Накануне вторжения 1285 года', 'Trước cuộc xâm lược năm 1285', 'Before the invasion of 1285')
        put('prompts2', 'Кто выслушает старейшин вместе с отцом, старшим королём?', 'Ai cùng vua cha nghe các bô lão trả lời?', 'Who hears the elders’ answer alongside his father, the senior king?')
    elif n == 85:
        ru['intro'] = ru['intro'].replace('их командиру?', 'офицеру?')
    elif n == 86:
        put('beat1', 'Рис уже в лодке. Гонцу тоже нужно переправиться.', 'Gạo đã xuống thuyền. Người đưa tin cũng cần qua sông.', 'The rice is aboard. The messenger also needs to cross.')
        put('prompts2', 'Гонец тоже ждёт переправы. С кем он отплывёт?', 'Người đưa tin cũng cần qua sông. Ai đi cùng anh?', 'The messenger needs a lift too. Who sails with him?')
    elif n == 87:
        ru['intro'] = ru['intro'].replace('Согету с юга', 'Согету с юга, из Чампы')
        vi['intro'] = vi['intro'].replace('Toa Đô từ phía nam đánh lên', 'Toa Đô từ Champa ở phía nam đánh lên')
        en['intro'] = en['intro'].replace('Toa Đô from the south', 'Toa Đô from Champa to the south')
        put('scenes0', 'Плен у северной армии', 'Bị đạo quân phía bắc bắt khi rút lui', 'Captured by the northern army')
        put('prompts0', 'Кто прикрывает отход Чан Хынг Дао и чей отряд их преследует? Нужны все трое.', 'Ai chặn hậu cho Trần Hưng Đạo? Ai dẫn quân đuổi theo? Cần cả ba người.', 'Who covers Trần Hưng Đạo’s retreat, and who gives chase? Include all three.')
        put('scenes1', 'Тэйкет. Бой с южной армией', 'Tây Kết, đánh đạo quân phía nam', 'Tây Kết against the southern army')
        put('prompts1', 'Чьи войска столкнутся у Тэйкета на юге?', 'Quân của hai vị tướng nào giao chiến ở Tây Kết?', 'Whose armies meet at Tây Kết in the south?')
    elif n == 88:
        put('scenes1', 'Рождение стихов', 'Làm thơ', 'Writing the poem')
        ru['intro'] = ru['intro'].replace('глазами Чан', 'глазами полководца Чан')
    elif n == 89:
        # Trần Khánh Dư spoke to the envoy, not to the senior king in person.
        # https://baotanglichsu.vn/vi/Articles/3096/12006/tran-djanh-kinh-djong-ca-the-gioi-cua-nguoi-viet.html
        s['cast'][3] = 9
        put('names3', 'Гонец старшего короля', 'Trung sứ của Thượng hoàng', 'Senior king’s messenger')
        put('beat0', 'Омар прорвался. За стражем выслали гонца.', 'Ô Mã Nhi vượt qua. Thượng hoàng sai người bắt vị tướng giữ biển.', 'Ô Mã Nhi broke through. A messenger came to arrest the defender.')
        put('prompts1', 'Кого прислали за стражем пролива? У него страж попросит отсрочку.', 'Ai đến bắt Trần Khánh Dư và nghe ông xin hoãn?', 'Who came for the defender and heard his plea for more time?')
        ru['fact'] = ru['fact'].replace('Старший король велел арестовать Чан Кхань Зы, но тот выпросил несколько дней.', 'Старший король послал гонца арестовать Чан Кхань Зы. Тот попросил у гонца несколько дней.')
        vi['fact'] = vi['fact'].replace('ông xin khất vài ngày', 'ông xin trung sứ hoãn vài ngày')
        en['fact'] = en['fact'].replace('who begged for a few days', 'who asked the royal messenger for a few days')
    elif n == 90:
        put('beat1', 'Омар над кольями. Следом идёт второй отряд.', 'Thuyền Ô Mã Nhi ở trên bãi cọc. Cánh thứ hai đang tới.', 'Ô Mã Nhi is over the stakes. The second group is closing in.')
    elif n == 91:
        put('intro',
            'После победы над Юань чиновник и писец открывают сундук. Внутри письма тех, кто хотел сдаться врагу. Писец уже взялся за кисть, чтобы составить список имён. Чиновник спешит доложить о находке старшему королю. Что будет, если судить каждого?',
            'Sau chiến thắng quân Nguyên, một viên quan và người chép sách mở chiếc hòm. Trong hòm có thư của những người từng định xin hàng. Người chép sách đã cầm bút ghi tên. Viên quan vội đi trình Thượng hoàng. Nếu xét tội từng người thì sao?',
            'After the Yuan defeat, an official and a scribe open a chest. Inside are letters from people who wanted to surrender. The scribe reaches for his brush to list their names. The official hurries to tell the senior king. What if everyone on the list faces trial?')
        put('scenes2', 'Судьба писем', 'Số phận những lá thư', 'The fate of the letters')
    elif n == 92:
        put('scenes0', 'Осмотр затопленных полей', 'Đi xem ruộng ngập', 'Inspecting flooded fields')
        ru['intro'] = ru['intro'].replace('Вода затопила поля.', 'Чиновник объезжает затопленные деревни.')
        vi['intro'] = vi['intro'].replace('Nước tràn qua ruộng.', 'Viên quan đi xem các làng bị ngập.')
        en['intro'] = en['intro'].replace('Water covered the fields.', 'An official visits the flooded villages.')
    elif n == 93:
        put('scenes2', 'Три учителя школы Чуклам', 'Ba vị tổ Trúc Lâm', 'Three teachers of Trúc Lâm')
        put('beat2', 'Этих троих будут чтить как первых учителей.', 'Đời sau tôn cả ba là tổ của thiền phái.', 'Later generations honoured them as the first three teachers.')
    elif n == 94:
        put('scenes1', 'Отпустить домой к посевной', 'Xin về nhà kịp vụ gieo trồng', 'Leave to go home for planting')
    elif n == 95:
        ru['intro'] = ru['intro'].replace('бывший король, уже монах,', 'бывший король Чан Нян Тонг, ставший монахом,')
        en['intro'] = en['intro'].replace('the former king, now a monk,', 'former king Trần Nhân Tông, now a monk,')
        ru['epilogue'] = 'Что стало с принцессой и землями, которые подарил жених?'
        put('beat1', 'Через год муж принцессы умер. Брат отправил посла.', 'Một năm sau, Chế Mân mất. Vua anh phái sứ giả sang.', 'Her husband died a year later. Her brother sent an envoy.')
    elif n == 97:
        # Preserve the annals’ attribution without inventing a specific cause of war.
        put('intro',
            'Мир после свадьбы оказался недолгим. Два двора по-прежнему спорят, кто будет распоряжаться на границе. В 1312 году Чан Ань Тонг ведёт войско на юг. Кто сможет договориться с новым королём Чампы Те Ти? В лагере есть Доан Ньы Хай, уже бывавший в этих краях.',
            'Cuộc hôn nhân không giữ được hòa bình lâu dài. Hai bên vẫn tranh giành ảnh hưởng ở vùng biên giới. Năm 1312, Trần Anh Tông dẫn quân về phía nam. Ai có thể thương lượng với vua mới của Champa là Chế Chí? Trong trại có Đoàn Nhữ Hài từng đến vùng này.',
            'Peace after the wedding did not last. Both courts still want control of the border region. In 1312 Trần Anh Tông leads an army south. Who can negotiate with Chế Chí, the new king of Champa? Đoàn Nhữ Hài is in camp and knows the region.')
    elif n == 98:
        # https://medialib.qlgd.edu.vn/Uploads/THU_VIEN/shn/2/838/UserFiles/Cai-cach-Ho-Quy-Li-e85a5e1c-47f7-469e-9c5e-486964e484af.pdf#page=23
        put('scenes2', '1358 год. Возвращение Нго Бе', '1358. Ngô Bệ trở lại', '1358. Ngô Bệ returns')
        put('beat2', 'Через 14 лет Нго Бе обещает помощь беднякам.', '14 năm sau, Ngô Bệ hứa cứu giúp dân nghèo.', 'Fourteen years later Ngô Bệ promises help for the poor.')
        put('epilogue', 'Что Нго Бе пообещал беднякам?', 'Ngô Bệ hứa gì với dân nghèo?', 'What did Ngô Bệ promise the poor?')
        ru['intro'] = ru['intro'].replace('За тридцать лет после похода в Чампу', 'За три с лишним десятилетия после похода в Чампу')
    elif n == 99:
        # No exact year is assigned to the petition in the in-game text.
        put('title', 'Выбор учителя', 'Lựa chọn của người thầy', 'The teacher’s choice')
    elif n == 100:
        # https://baotanglichsu.vn/vi/Articles/3096/13013/bai-phuc-cong-chua-dep-loan-cuu-trieu-tran.html
        put('scenes0', 'Два претендента', 'Hai người tranh ngôi', 'Two claimants')
        ru['intro'] = ru['intro'].replace('умер без наследника', 'умер, не оставив родных детей')
        en['intro'] = en['intro'].replace('without an heir', 'without children of his own')
    elif n == 101:
        directions[key][2] = 'chase'
        put('beat2', 'Король покинул Тханглонг. Город разграбили.', 'Vua Trần rời Thăng Long. Kinh thành bị cướp phá.', 'The Trần king fled. His capital was looted.')
    elif n == 102:
        put('title', 'Как остановили флот Чампы?', 'Ai chặn được thủy quân Champa?', 'Who stopped Champa’s fleet?')
        put('names2', 'Министр Хо Куи Ли', 'Đại thần Hồ Quý Ly', 'Minister Hồ Quý Ly')
        put('scenes2', '1390 год. Залп на реке Хайчьеу', '1390. Nổ súng trên sông Hải Triều', '1390. Volley on the Hải Triều')
        put('beat0', 'Король погиб. В следующие годы Чампа вновь наступала.', 'Vua Trần tử trận. Những năm sau, quân Champa lại tiến đánh.', 'The king fell. In the years that followed, Champa attacked again.')
        ru['intro'] = ru['intro'].replace('В 1377 году новый король', 'В 1377 году Чан Зюэ Тонг')
        vi['intro'] = vi['intro'].replace('Năm 1377, vua mới', 'Năm 1377, Trần Duệ Tông')
        en['intro'] = en['intro'].replace('In 1377 the new king', 'In 1377 Trần Duệ Tông')
    elif n == 103:
        # https://baotanglichsu.vn/vi/Articles/3096/6811/tran-thuan-tong-vi-vua-hu-danh-4-lan-bi-ep.html
        put('intro',
            'К 1395 году на троне сын Чан Нге Тонга, юный Чан Тхуан Тонг. Его тесть, министр Хо Куи Ли, хочет показать ему, как тяжело трудятся крестьяне. У писца есть древнее поучение об этом, но текст на китайском. Как министру самому подготовить урок по-вьетнамски?',
            'Đến năm 1395, con trai Trần Nghệ Tông là Trần Thuận Tông đang trị vì. Cha vợ vua là Hồ Quý Ly muốn vua hiểu nỗi vất vả của người làm ruộng. Người chép sách giữ một bài học xưa về điều này, nhưng bài viết bằng chữ Hán. Hồ Quý Ly sẽ tự soạn bài bằng tiếng Việt ra sao?',
            'By 1395 Trần Nghệ Tông’s son Trần Thuận Tông is king. His father-in-law, the minister Hồ Quý Ly, wants him to understand how hard farmers work. A scribe has an ancient lesson on the subject, written in Chinese. How can the minister prepare his own version in Vietnamese?')
        put('prompts1', 'Писец принёс рукопись. Кто сам переведёт урок для короля?', 'Người chép sách đã mang sách tới. Ai tự dịch bài để dạy vua?', 'The scribe has delivered the text. Who translates it himself?')
    elif n == 104:
        # https://baotanglichsu.vn/vi/Articles/3098/15268/tro-thu-bi-mat-cho-nghia-quan-lam-son.html
        put('names2', 'Юный принц Чан Тхьеу Де', 'Hoàng tử nhỏ Trần Thiếu Đế', 'Young prince Trần Thiếu Đế')
        put('beat0', 'В 1397 году король и его сын переезжают в Тэйдо.', 'Năm 1397, vua và con trai cùng triều đình dời về Tây Đô.', 'In 1397 the king and his son move with the court to Tây Đô.')
        put('beat1', 'В 1398 году трон перешёл к внуку министра.', 'Năm 1398, cháu ngoại Hồ Quý Ly lên ngôi.', 'In 1398 the minister’s grandson took the throne.')
        ru['fact'] = ru['fact'].replace('Вскоре короля', 'В 1398 году короля').replace('основал собственную династию.', 'основал династию Хо. Страну он назвал Дайнгу.')
        vi['fact'] = vi['fact'].replace('Chẳng bao lâu, vua', 'Năm 1398, vua').replace('lập ra nhà Hồ.', 'lập ra nhà Hồ, đặt quốc hiệu là Đại Ngu.')
        en['fact'] = en['fact'].replace('Soon the king', 'In 1398 the king').replace('founded the Hồ dynasty.', 'founded the Hồ dynasty. He called the country Đại Ngu.')
    elif n == 105:
        put('scenes0', 'Список слуг до реформы', 'Danh sách nô tì trước cải cách', 'Servants before the reform')
        put('beat1', 'Часть слуг заберёт казна. За неё отвечает Хо Куи Ли.', 'Triều đình nhà Hồ sẽ nhận số nô tì vượt hạn.', 'The Hồ court will take the servants over the limit.')
        put('prompts2', 'Кто теперь распоряжается судьбой работника от имени двора Хо?', 'Ai đại diện triều đình nhà Hồ? Người làm nào phải chuyển sang phục dịch triều đình?', 'Who represents the Hồ court and who must now serve it?')
        put('intro',
            'Помнишь, как крестьяне теряли свободу в поместьях знати? В 1401 году Хо Куи Ли передаёт трон сыну Хо Хан Тхыонгу, а сам остаётся старшим правителем. Двор решает ограничить число слуг у каждого князя. Станут ли остальные слуги свободными?',
            'Còn nhớ những người mất tự do khi vào làm trong điền trang không? Năm 1401, Hồ Quý Ly nhường ngôi cho con là Hồ Hán Thương và làm Thái thượng hoàng. Triều đình hạn chế số nô tì mà mỗi vương hầu được giữ. Những người vượt hạn có được tự do không?',
            'Remember the farmers who lost their freedom on noble estates? In 1401 Hồ Quý Ly gives the throne to his son Hồ Hán Thương and stays on as senior ruler. The court limits how many bonded servants a prince may keep. Will the others go free?')
    elif n == 106:
        ru['fact'] = ru['fact'].replace('В 1406 году Мин отправила', 'В 1406 году китайский двор отправил').replace('Чан Тхьем Бинь погиб', 'Чан Тхьем Биня убили')
        put('beat2', 'Отряд перехватили. Претендент погиб.', 'Quân Hồ chặn đoàn hộ tống. Trần Thiêm Bình bị giết.', 'The escort was intercepted. The claimant was killed.')
    elif n == 107:
        # https://baotanglichsu.vn/vi/Articles/1508/50727/hanh-trinh-tim-mo-ho-quy-ly-djen-vung-mo-tang-lao-ho-son.html
        put('title', 'Обещание двора Мин', 'Lời hứa của nhà Minh', 'The Ming court’s promise')
        put('intro',
            'После гибели претендента в 1406 году двор Мин обещает вернуть трон династии Чан. К границе идут две армии. Одну ведёт Му Шэн, другую — Чжан Фу. На пути Чжан Фу стоит крепость Дабанг. Её защищает Хо Нгуен Чынг, ещё один сын Хо Куи Ли.',
            'Sau khi Trần Thiêm Bình bị giết năm 1406, nhà Minh hứa khôi phục nhà Trần. Mộc Thạnh và Trương Phụ dẫn hai đạo quân tới biên giới. Trên đường tiến của Trương Phụ có thành Đa Bang. Người lo phòng thủ là Hồ Nguyên Trừng, một người con khác của Hồ Quý Ly.',
            'After the claimant’s death in 1406, the Ming court promises to restore the Trần dynasty. Mộc Thạnh and Trương Phụ lead two armies to the border. Đa Bang fortress stands in Trương Phụ’s path. Another son of Hồ Quý Ly, Hồ Nguyên Trừng, leads the defence.')
        put('beat0', 'Чжан Фу ведёт свою армию к крепости Дабанг.', 'Trương Phụ đưa quân tới thành Đa Bang.', 'Trương Phụ leads his army to Đa Bang fortress.')
        put('prompts1', 'Кто обороняет Дабанг от войск Чжан Фу?', 'Ai giữ thành Đa Bang trước quân Trương Phụ?', 'Who defends Đa Bang against Trương Phụ’s army?')
        put('prompts2', 'За кем из правителей гонятся войска Чжан Фу на юге?', 'Quân Trương Phụ đuổi theo vị vua sáng lập nhà Hồ nào ở phía nam?', 'Which ruler do Trương Phụ’s troops pursue in the south?')
    elif n == 108:
        put('title', 'Зачем солдатам тетрадь?', 'Quân lính tìm vở học trò làm gì?', 'Why take a school notebook?')
        put('beat1', 'Офицер обыскал дом. Тетрадь осталась у ученика.', 'Quan quân tìm sách ở nhà thầy. Học trò vẫn giữ vở.', 'The officer searches the house. The pupil still has the notebook.')
        put('prompts2', 'У кого осталась тетрадь и кто заберёт её для сожжения?', 'Ai đang giữ vở? Ai tịch thu vở để đốt?', 'Who still has the notebook and who takes it away to burn?')
        ru['fact'] = ru['fact'].replace('сгорал последний список', 'сгорала последняя копия')
    elif n == 109:
        put('title', 'Два короля после одной победы', 'Một trận thắng, hai vua', 'One victory, two kings')
        put('scenes1', 'Донос. Сын теряет отца', 'Lời gièm pha khiến con mất cha', 'A rumour costs a son his father')
        put('names1', 'Князь Чунг Куанг', 'Tôn thất Trùng Quang', 'Prince Trùng Quang')
        put('prompts1', 'Кто поверил доносу? Нужны также полководец и его сын.', 'Ai nghe lời gièm pha? Cần cả vị tướng và con trai ông.', 'Who believed the rumour? Include the general and his son too.')
        ru['intro'] = ru['intro'].replace('Мин так и не вернула', 'Китайский двор так и не вернул').replace('Но при дворе полководца считают соперником короля.', 'При дворе боятся, что Данг Тат отнимет трон.')
    elif n == 110:
        # Keep the story about loyalty. No calendar puzzle or unverified date of sacrifice.
        put('title', 'Кто надел халат вождя?', 'Ai khoác áo chủ tướng?', 'Who wore the leader’s robes?')
        put('names0', 'Вождь Ле Лой', 'Chủ tướng Lê Lợi', 'Leader Lê Lợi')
        put('names1', 'Его друг Ле Лай', 'Người bạn Lê Lai', 'His friend Lê Lai')
    elif n == 111:
        put('prompts2', 'Кто вернётся в родную деревню вместе с Ле Лоем?', 'Ai cùng Lê Lợi về làng sau khi tạm hòa?', 'Who goes home with Lê Lợi after the truce?')
    elif n == 112:
        put('names2', 'Полководец Динь Ле', 'Tướng Đinh Lễ', 'General Đinh Lễ')
        put('names3', 'Командующий Мин Ван Тун', 'Tướng Minh Vương Thông', 'Ming general Vương Thông')
        put('beat0', 'В Нгеане набирать бойцов поможет Динь Ле.', 'Ở Nghệ An, Đinh Lễ sẽ giúp tuyển quân.', 'Đinh Lễ will help recruit fighters in Nghệ An.')
        put('beat1', '1426 год. На севере Динь Ле ждёт армия Ван Туна.', 'Năm 1426, Đinh Lễ ra bắc đối đầu với quân Vương Thông.', 'In 1426 Đinh Lễ heads north to face Vương Thông’s army.')
        put('prompts1', 'Какой полководец поможет Ле Лою набрать бойцов по плану Нгуен Титя?', 'Vị tướng nào giúp Lê Lợi tuyển quân theo kế của Nguyễn Chích?', 'Which general helps Lê Lợi recruit men for Nguyễn Chích’s plan?')
        put('scenes2', '1426 год. Засада у Тотдонга', '1426. Mai phục ở Tốt Động', '1426. Ambush at Tốt Động')
    elif n == 113:
        ru['fact'] = ru['fact'].replace('Им пришлось бы разбить лагерь под открытым небом.', 'Им пришлось разбить лагерь под открытым небом.')
        en['fact'] = en['fact'].replace('They would have to camp in the open.', 'They had to camp in the open.')
    elif n == 114:
        # https://baotanglichsu.vn/VI/Articles/3091/12515/phe-thanh-xuong-giang.html
        put('scenes2', 'Печать как доказательство', 'Chiếc ấn làm bằng chứng', 'The seal as proof')
        put('prompts2', 'Кто представляет победителей на перевале? Какой полководец ещё ждёт вестей?', 'Ai đại diện cho nghĩa quân thắng trận ở ải? Tướng nào còn chờ tin?', 'Who represents the victors at the pass? Which general still awaits news?')
        put('fact',
            'Лю Шэн бросился в погоню за Чан Лыу и погиб в засаде. Остатки его армии дошли до Сыонгзянга. Помнишь подкоп? Крепость уже заняли повстанцы. Они разбили подкрепление в открытом поле. По летописи, когда Му Шэну показали печать погибшего, он отступил. Донгкуан остался без помощи.',
            'Trần Lựu giả thua. Liễu Thăng đuổi theo, trúng mai phục và tử trận. Quân còn lại kéo đến Xương Giang. Bạn nhớ đường hầm chứ? Nghĩa quân đã chiếm thành và đánh tan viện binh ngoài đồng. Sử chép Mộc Thạnh thấy ấn của Liễu Thăng thì rút lui. Đông Quan hết đường trông chờ viện binh.',
            'Trần Lựu feigned retreat. Liễu Thăng gave chase and died in the ambush. His remaining troops reached Xương Giang. Remember the tunnel? The rebels already held the fort and defeated the relief force in the open. The annals say Mộc Thạnh withdrew when shown the dead general’s seal. No help was coming to Đông Quan.')
    elif n == 115:
        # Retain the familiar Vietnamese title of the proclamation.
        put('scenes1', 'Клятва у стен Донгкуана', 'Hội thề Đông Quan', 'Oath at the walls of Đông Quan')
        put('scenes2', 'Воззвание о победе', 'Bình Ngô đại cáo', 'Proclamation of victory')
        put('beat1', 'Ле Лой дал войску Мин лодки для возвращения домой.', 'Lê Lợi cấp thuyền cho quân Minh về nước.', 'Lê Lợi gave the Ming troops boats to go home.')
    elif n == 116:
        vi['title'] = 'Sự tích Hồ Gươm'
        put('beat1', 'Рукоять Ле Лоя подошла к клинку рыбака.', 'Chuôi gươm Lê Lợi tìm thấy vừa khít với lưỡi gươm.', 'The hilt Lê Lợi found fit the fisherman’s blade.')
    if n in (84,87,99,102):
        for j,lang in enumerate(('ru','vi','en')):
            text=s['copy'][lang]
            if n==84:text['scenes'][2]=('Совет старейшин','Hội nghị Diên Hồng','Council of elders')[j]
            if n==87:text['prompts'][2]=('Кто теснит принца к северной границе?','Ai đuổi hoàng tử về phía biên giới phía bắc?','Who pursues the prince towards the northern border?')[j]
            if n==99:text['prompts'][2]=('Кто в знак отставки повесит шапку?','Ai treo mũ từ quan?','Who hangs up his hat to resign?')[j]
            if n==102 and captions is not None:
                captions[s['key']][lang][0]=('Король погиб. Позже флот Чампы встретит министр.', 'Vua tử trận. Sau đó, một đại thần sẽ chặn thủy quân Chiêm Thành.', 'The king fell. A minister would face the Cham fleet next.')[j]
