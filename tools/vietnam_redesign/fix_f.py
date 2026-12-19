"""Last act and its approach. Numbers here refer to display order."""
def apply(n, s, captions, subs, directions):
    if not 193 <= n <= 230:
        return
    key = s['key']
    ru, vi, en = (s['copy'][lang] for lang in ('ru', 'vi', 'en'))

    def put(field, r, v, e, i=None):
        for lang, d, value in zip(('ru','vi','en'), (ru, vi, en), (r, v, e)):
            if field == 'beat':
                if captions is not None:
                    captions[key][lang][i] = value
            elif i is None:
                d[field] = value
            else:
                d[field][i] = value

    def name(i, *t): put('names', *t, i=i)
    def scene(i, *t): put('scenes', *t, i=i)
    def ask(i, *t): put('prompts', *t, i=i)
    def beat(i, *t): put('beat', *t, i=i)
    def intro(*t): put('intro', *t)
    def fact(*t): put('fact', *t)
    def goal(*t): put('goal', *t)
    def title(*t): put('title', *t)

    if n == 193:
        intro('Пока Ты Дык боролся с мятежами, Франция искала порт в Азии. Вернёмся в 1847 год, когда правил его отец Тхьеу Чи. Два французских капитана открыли огонь в бухте Дананга и ушли. Через одиннадцать лет Риго де Женуйи вернулся с войсками. Как полководцу Нгуен Чи Фыонгу защитить дорогу в Хюэ?',
              'Trong lúc vua Tự Đức lo dẹp loạn, Pháp muốn có một cảng ở châu Á. Hãy trở lại năm 1847, thời vua cha Thiệu Trị. Hai thuyền trưởng Pháp cho tàu nổ súng ở vịnh Đà Nẵng rồi rút đi. Mười một năm sau, Rigault de Genouilly trở lại cùng quân đổ bộ. Tướng Nguyễn Tri Phương sẽ giữ đường ra Huế ra sao?',
              'While Tự Đức faced uprisings, France wanted a port in Asia. Go back to 1847, when his father Thiệu Trị ruled. Two French captains opened fire in Đà Nẵng Bay and sailed away. Eleven years later Rigault de Genouilly returned with troops. How could General Nguyễn Tri Phương defend the road to Huế?')
        name(4,'Капитан Риго де Женуйи','Thuyền trưởng Rigault de Genouilly','Captain Rigault de Genouilly')
        scene(0,'Бухта при Тхьеу Чи, 1847','Vịnh Đà Nẵng thời Thiệu Trị, 1847','The bay under Thiệu Trị, 1847')
        beat(0,'Капитаны ушли. Риго де Женуйи вернётся адмиралом.','Hai tàu rời đi. Rigault de Genouilly sẽ trở lại với quân hàm đô đốc.','The captains sailed away. Rigault de Genouilly would return as an admiral.')
        ru['fact'] = ru['fact'].replace('к столице','к столице Хюэ')
    elif n == 194:
        scene(1,'Крепость Зядинь в Сайгоне','Thành Gia Định ở Sài Gòn','Gia Định citadel in Saigon')
    elif n == 195:
        ru['intro'] += ' На канале груз ждёт купец.'
        vi['intro'] += ' Thương lái đang chờ nhận gạo trên kênh.'
        en['intro'] += ' A merchant is waiting for the rice on the canal.'
        ru['fact'] = ru['fact'].replace('Семья и её покупатели в этой истории вымышлены.', 'Участники этой сделки вымышлены.')
        directions[key][1] = '-pay'
    elif n == 196:
        # Distinguish the two militia bases, not a literal joint voyage.
        # https://baotanglichsu.vn/vi/Articles/3097/15047/thang-9-1861-truong-djinhtruong-cong-djinh-khoi-nghia-chong-phap-o-gia-djinh.html
        name(3,'Нгуен Чунг Чык, речной отряд','Nguyễn Trung Trực, đội quân trên sông','Nguyễn Trung Trực, river militia')
        scene(1,'Два отряда у каналов','Hai đội nghĩa quân vùng sông rạch','Two units in the waterways')
        beat(0,'Валы пали. Чыонг Динь уходит к каналам.','Lũy thất thủ. Trương Định rút về vùng sông rạch.','The lines fell. Trương Định withdrew to the canals.')
        beat(1,'У Няттао действует отряд Нгуен Чунг Чыка.','Nghĩa quân Nguyễn Trung Trực hoạt động ở Nhật Tảo.','Nguyễn Trung Trực’s unit was active at Nhật Tảo.')
        fact('В феврале 1861 года войска адмирала Шарне прорвали оборону Кихоа. Чыонг Динь продолжил борьбу в Гоконге, а Нгуен Чунг Чык действовал у Танана. По узким протокам можно было незаметно подойти к кораблям. В декабре отряд Нгуен Чунг Чыка сжёг «Эсперанс» у Няттао.',
             'Tháng 2 năm 1861, quân của đô đốc Charner phá vỡ phòng tuyến Kỳ Hòa. Trương Định tiếp tục chiến đấu ở Gò Công, còn Nguyễn Trung Trực hoạt động ở Tân An. Các con rạch nhỏ giúp nghĩa quân bí mật áp sát tàu địch. Tháng 12, nghĩa quân Nguyễn Trung Trực đốt cháy tàu Espérance ở Nhật Tảo.',
             'In February 1861 Admiral Charner’s forces broke through at Kỳ Hòa. Trương Định fought on in Gò Công while Nguyễn Trung Trực operated around Tân An. Narrow channels let fighters approach ships unseen. In December Nguyễn Trung Trực’s men burned the Espérance at Nhật Tảo.')
    elif n == 197:
        beat(1,'Земледелец погиб. Его товарищ вернулся к родным погибших.','Người dân cày hy sinh. Đồng đội trở về gặp gia đình người đã mất.','The farmer died. His companion returned to meet the bereaved family.')
        ru['prompts'][2] = 'Кто напишет поминальное слово для матери и уцелевшего бойца?'
    elif n == 198:
        name(1,'Бонар, адмирал на переговорах','Đô đốc Bonard, người đàm phán','Admiral Bonard, negotiator')
        name(3,'Адмирал де Ла Грандьер, преемник','Đô đốc de La Grandière, người kế nhiệm','Admiral de La Grandière, successor')
        scene(1,'Приказ распустить ополчение','Lệnh giải tán nghĩa quân','Orders to disband the militia')
        scene(2,'Флот у Виньлонга, 1867','Hạm đội đến Vĩnh Long, 1867','Fleet at Vĩnh Long, 1867')
        ask(1,'Какой командир получит приказ от посланника двора?','Thủ lĩnh nào nhận lệnh qua vị sứ thần của triều đình?','Which commander receives the court’s order through its envoy?')
    elif n == 199:
        ru['intro'] += ' Второй посол, Фам Фу Тхы, ведёт путевой дневник.'
        vi['intro'] += ' Phó sứ Phạm Phú Thứ ghi nhật ký chuyến đi.'
        en['intro'] += ' His deputy, Phạm Phú Thứ, keeps a travel journal.'
    elif n == 200:
        ru['intro'] = ru['intro'].replace('Южными провинциями теперь','В 1865 году тремя провинциями на юго-востоке')
        vi['intro'] = vi['intro'].replace('Các tỉnh miền Đông Nam Kỳ nay','Năm 1865, ba tỉnh miền Đông Nam Kỳ')
        en['intro'] = en['intro'].replace('French officials now govern the eastern provinces in the south.', 'In 1865 French officials govern three provinces in the southeast.')
    elif n == 201:
        title('Школа для инженеров','Trường đào tạo kỹ sư','A school for engineers')
        ru['intro'] = ru['intro'].replace('когда двор уступил только три провинции.', 'когда двор уже уступил три провинции на юге.')
        scene(0,'Предложение учёного','Bản điều trần của học giả','The scholar’s proposal')
        scene(1,'За учителями и приборами','Tìm thầy, mua dụng cụ','Seeking teachers and equipment')
        scene(2,'Решение в Хюэ','Quyết định ở Huế','Decision in Huế')
        scene(3,'Сразу открыть школу','Mở trường ngay','Open the school at once')
    elif n == 202:
        ru['prompts'][0] = 'Какие два офицера отправятся в путь?'
        beat(1,'У порогов проводник предложил Гарнье разведать тропу.','Đến ghềnh, người dẫn đường rủ Garnier đi dò đường bộ.','At the rapids the guide suggested scouting a trail with Garnier.')
        ru['fact'] += ' Разговор с проводником придуман для игры.'
        vi['fact'] += ' Cuộc trò chuyện với người dẫn đường là chi tiết hư cấu.'
        en['fact'] += ' The conversation with the guide is fictional.'
    elif n == 203:
        ru['fact'] += ' Французский офицер в игре представляет разных военных.'
        vi['fact'] += ' Nhân vật sĩ quan Pháp trong trò chơi đại diện cho nhiều người.'
        en['fact'] += ' The French officer represents several men.'
    elif n == 204:
        # https://baotanglichsu.vn/vi/Articles/3097/15385/tran-chien-ha-thanh-lan-thu-nhat-1873-mot-phan-trong-cuoc-chien-tranh-phap-viet.html
        title('Посланник берёт Ханой','Người đi dàn xếp lại đánh thành','The envoy takes Hanoi')
        intro('После неудачи на Меконге купцы ищут путь в Китай по Красной реке. В 1873 году Дюпюи прошёл по ней без разрешения двора. В Ханое ему преградил путь знакомый нам по обороне Сайгона Нгуен Чи Фыонг. Уладить спор послали Гарнье, участника экспедиции по Меконгу.',
              'Sau chuyến thám hiểm sông Mê Kông, các nhà buôn tìm đường sang Trung Quốc theo sông Hồng. Năm 1873, Dupuis đã đi ngược sông khi chưa được triều đình cho phép. Tại Hà Nội, Nguyễn Tri Phương, người từng giữ Kỳ Hòa, ngăn ông tiếp tục đi lại. Garnier, thành viên đoàn thám hiểm, được cử đến dàn xếp.',
              'After the Mekong expedition, traders looked to the Red River for a route to China. In 1873 Dupuis sailed upriver without the court’s permission. In Hanoi, Nguyễn Tri Phương, the general from Kỳ Hòa, opposed further voyages. Garnier from the Mekong expedition was sent to settle the dispute.')
        beat(0,'Двор не разрешил купцу свободный проход.','Triều đình không cho thương nhân tự do đi lại.','The court denied the merchant free passage.')
    elif n == 205:
        scene(2,'Мир в Сайгоне, 1874','Hòa ước tại Sài Gòn, 1874','Peace in Saigon, 1874')
        beat(1,'Ханой вернули. В Сайгоне встретятся два посланника и адмирал.','Thành đã được trả. Hai sứ thần và một đô đốc sẽ gặp nhau ở Sài Gòn.','Hanoi was returned. Two Vietnamese envoys and an admiral will meet in Saigon.')
        ask(2,'Кто из послов поможет Нгуен Ван Тыонгу и кто подпишет договор от Франции?','Sứ thần nào cùng Nguyễn Văn Tường ký hòa ước với đô đốc Pháp?','Which envoy joins Nguyễn Văn Tường and which admiral signs for France?')
    elif n == 206:
        scene(0,'Таможня встречает судно','Hải quan đón tàu','Customs meets the ship')
        scene(1,'Проверка при перегрузке','Kiểm hàng khi chuyển xuống thuyền','Inspection during transfer')
        beat(0,'Капитан и таможенник ждут речную лодку.','Thuyền trưởng và nhân viên thuế quan chờ thuyền sông.','The captain and customs officer await a river boat.')
    elif n == 208:
        scene(0,'Объявление указа писарю','Báo nghị định cho thư lại','The clerk hears the decree')
        beat(0,'Губернатор объявил новые правила.','Thống đốc công bố quy định mới.','The governor announced the new rules.')
    elif n == 209:
        # The named negotiator was sent out after the ultimatum, so the first
        # scene uses a generic guard instead. Trần Trọng Kim, Việt Nam sử lược V.XI.
        s['cast'][2] = 252
        name(2,'Стражник крепости','Lính giữ thành','Citadel guard')
        intro('С договора о торговле на Красной реке прошло восемь лет. В 1882 году французский офицер Анри Ривьер ведёт в Ханой солдат под предлогом защиты купцов. Наместник Хоанг Зьеу помнит первый штурм. Он проверяет, готова ли стража к осаде.',
              'Tám năm sau hòa ước mở cửa buôn bán trên sông Hồng, năm 1882, sĩ quan Pháp Henri Rivière đưa quân đến Hà Nội với lý do bảo vệ thương nhân. Tổng đốc Hoàng Diệu nhớ lần thành thất thủ trước. Ông đi xem quân giữ thành đã sẵn sàng chưa.',
              'Eight years after the treaty opening the Red River to trade, it is 1882. French officer Henri Rivière brings troops to Hanoi, saying he is there to protect merchants. Governor Hoàng Diệu remembers the first assault. He checks whether the guards are ready for a siege.')
        ask(0,'Кто на стенах встретит наместника?','Ai đón tổng đốc trên mặt thành?','Who meets the governor on the walls?')
        ru['fact'] += ' Встреча со стражником вымышлена.'
        vi['fact'] += ' Cuộc gặp với người lính là hư cấu.'
        en['fact'] += ' The encounter with the guard is fictional.'
    elif n == 210:
        # Both regents participated. Ask for the military regent's viewpoint.
        # https://baotanglichsu.vn/vi/Articles/3098/12212/ban-linh-cua-vua-ham-nghi.html
        title('За четыре месяца — три императора','Bốn tháng ba vua','Three emperors in four months')
        goal('Покажи, как при регенте, командовавшем армией, сменились три правителя.',
             'Theo chân vị phụ chính nắm binh quyền qua ba lần đổi ngôi.',
             'Follow the regent in command of the army through three changes of ruler.')
        name(0,'Тон Тхат Тхюет, глава армии','Tôn Thất Thuyết, người cầm quân','Tôn Thất Thuyết, army chief')
        name(1,'Регент Нгуен Ван Тыонг','Phụ chính Nguyễn Văn Tường','Regent Nguyễn Văn Tường')
        name(3,'Хьеп Хоа, дядя Зук Дыка','Hiệp Hòa, chú của Dục Đức','Hiệp Hòa, Dục Đức’s uncle')
        name(4,'Юный Кьен Фук','Kiến Phúc còn nhỏ','Young Kiến Phúc')
        ask(0,'Кто принял трон и какой регент распоряжался войском?','Ai lên ngôi và vị phụ chính nào nắm quân đội?','Who inherited the throne and which regent controlled the troops?')
        scene(1,'Чаша для второго правителя','Chén rượu độc cho vị vua thứ hai','The second ruler’s cup')
    elif n == 211:
        # Caspar's role is documented in preliminary talks, not as a signer.
        # https://baotanglichsu.vn/vi/Articles/2002/68053/hiep-uoc-harman-25-8-1883-ban-hiep-uoc-chinh-thuc-djanh-dau-thoi-phap-thuoc-o-viet-nam.html
        name(2,'Каспар, переводчик','Giám mục Caspar, phiên dịch','Bishop Caspar, interpreter')
        scene(0,'Появление французской эскадры','Tàu Pháp tiến đến','French ships approach')
        scene(1,'Переговоры у фортов','Thương lượng ở cửa Thuận An','Talks at the forts')
        intro('Вернёмся в август 1883 года, когда правил Хьеп Хоа. Французские корабли идут к устью реки, ведущей в Хюэ. Как только флот появится у фортов Тхуанана, к морскому офицеру отправится министр Нгуен Чонг Хоп. Кто поможет им понять друг друга?',
              'Trở lại tháng 8 năm 1883, dưới thời vua Hiệp Hòa. Tàu Pháp đang tiến về cửa biển dẫn vào Huế. Khi tàu đến các đồn Thuận An, thượng thư Nguyễn Trọng Hợp sẽ đi gặp sĩ quan hải quân Pháp. Ai giúp họ hiểu nhau?',
              'Go back to August 1883, during Hiệp Hòa’s reign. French ships are approaching the river mouth leading to Huế. Once they reach the Thuận An forts, Minister Nguyễn Trọng Hợp will meet a naval officer. Who can help them understand each other?')
        beat(1,'Каспар перевёл слова офицера. Министр едет к посланнику.','Caspar phiên dịch. Thượng thư về Huế gặp sứ thần.','Caspar interpreted. The minister heads back to meet the envoy.')
        s['team'][2] = [3, 1]
        directions[key][2] = 'give'
        ask(2,'С каким посланником министр обсудит условия в столице?','Thượng thư bàn điều kiện với sứ thần nào ở Huế?','Which envoy presents the terms to the minister in Huế?')
        ru['fact'] = ru['fact'].replace('священник Каспар','епископ Каспар').replace('Император остался на троне','В Хюэ по-прежнему был император')
        vi['fact'] = vi['fact'].replace('linh mục Caspar','giám mục Caspar')
        en['fact'] = en['fact'].replace('a priest named Caspar','Bishop Caspar')
    elif n == 213:
        name(3,'Чыонг Куанг Нгок, глава охраны','Trương Quang Ngọc, chỉ huy hộ vệ','Trương Quang Ngọc, guard chief')
        name(4,'Тон Тхат Дам, сын регента','Tôn Thất Đạm, con quan phụ chính','Tôn Thất Đạm, regent’s son')
        title('На помощь императору','Cần Vương','Aid the emperor')
        scene(1,'Призыв к народу','Chiếu Cần Vương','Appeal to the people')
        scene(2,'Горная хижина, 1888','Túp lều trên núi, 1888','Mountain hut, 1888')
        ask(2,'Кто возглавляет охрану императора в горах?','Ai chỉ huy đội hộ vệ của vua trên núi?','Who commands the emperor’s guards in the hills?')
        directions[key][0] = 'fight'
    elif n == 214:
        name(4,'Французские войска','Quân Pháp','French troops')
        beat(0,'Бадинь пал. В другой провинции борьба продолжается.','Ba Đình thất thủ. Ở một tỉnh khác, nghĩa quân vẫn chiến đấu.','Ba Đình fell. In another province the fight continued.')
        ru['prompts'][1] = 'У какой армии Као Тханг добудет образец ружья?'
    elif n == 215:
        goal('Доведи новые правила от двора до писаря, чтобы тот принял прошение крестьянина.',
             'Truyền quy định mới từ triều đình đến thư lại để ông nhận đơn của nông dân.',
             'Get the new rules from the court to the clerk so he can accept the farmer’s petition.')
        ru['fact'] = ru['fact'].replace('Юг стал французской колонией Кохинхиной.', 'Юг, где жил крестьянин, уже был французской колонией Кохинхиной.')
        vi['fact'] = vi['fact'].replace('Miền Nam là thuộc địa Nam Kỳ của Pháp.', 'Người nông dân sống ở Nam Kỳ, lúc đó đã là thuộc địa của Pháp.')
        en['fact'] = en['fact'].replace('The south was a French colony called Cochinchina.', 'The farmer lived in the south, already a French colony called Cochinchina.')
    elif n == 216:
        # https://baotanglichsu.vn/VI/Articles/3098/14027/nhung-chuyen-it-biet-ve-vua-djong-khanh.html
        intro('Пока Хам Нги скрывался в горах, в 1885 году в Хюэ короновали его брата Донг Кханя. В январе 1889 года Донг Кхань умер. Помнишь Зук Дыка, который правил всего три дня? Теперь сановник идёт искать его сына у матери мальчика.',
              'Năm 1885, khi Hàm Nghi còn lánh trên núi, anh ông là Đồng Khánh lên ngôi ở Huế. Tháng 1 năm 1889, Đồng Khánh qua đời. Bạn còn nhớ Dục Đức, vị vua chỉ ở ngôi ba ngày? Một đại thần tìm đến nhà người mẹ để gặp con trai vua Dục Đức.',
              'While Hàm Nghi was in hiding in 1885, his brother Đồng Khánh took the throne in Huế. In January 1889 Đồng Khánh died. Remember Dục Đức, who ruled for just three days? A court official has gone to visit his son and the boy’s mother.')
        ask(2,'Чьё восшествие на трон увидят сановник и представитель Франции?','Đại thần và đại diện Pháp sẽ chứng kiến ai lên ngôi?','Whose accession will the official and the French representative witness?')
    elif n == 218:
        beat(1,'Печатник сам несёт новый словарь в школу.','Thợ in tự tay mang từ điển mới đến trường.','The printer takes the new dictionary to school himself.')
    elif n == 219:
        # The buyer witnesses the opening, not an undocumented labour duty.
        goal('Узнай, как деньги за соль попали в казну и при чём тут мост в Ханое.',
             'Tìm hiểu tiền mua muối vào ngân sách ra sao và có liên quan gì đến cây cầu ở Hà Nội.',
             'Find out how salt money reached the treasury and what it had to do with a bridge in Hanoi.')
        scene(0,'Общая казна','Ngân sách chung','A common treasury')
        scene(1,'Покупка соли','Mua muối','Buying salt')
        scene(2,'Открытие моста, 1902','Khánh thành cầu, 1902','Bridge opening, 1902')
        beat(1,'Часть денег за соль пошла в казну. Крестьянин увидит результат.','Tiền bán muối góp vào ngân sách. Người nông dân sẽ thấy kết quả.','Salt sales brought in revenue. The farmer will see what it helped pay for.')
        ask(2,'Кто придёт на открытие вместе с Думером и инженером?','Ai đến dự lễ khánh thành cùng Doumer và kỹ sư?','Who attends the opening with Doumer and the engineer?')
        fact('Думер создал общую казну Индокитая. Власти контролировали продажу соли, и даже покупка соли для ужина приносила им доход. На налоги и займы строили железные дороги. В 1902 году в Ханое открылся мост Думера. Теперь поезда могли пересекать Красную реку. Крестьянина на открытии мы придумали.',
             'Doumer lập ngân sách chung cho Đông Dương. Chính quyền độc quyền bán muối, nên ngay cả tiền mua muối nấu ăn cũng góp vào ngân sách. Tiền thuế và tiền vay được dùng để xây đường sắt. Năm 1902, cầu Doumer khánh thành ở Hà Nội, giúp tàu hỏa vượt sông Hồng. Người nông dân dự lễ là nhân vật hư cấu.',
             'Doumer set up a common budget for Indochina. A government monopoly meant that even buying salt for supper brought in revenue. Taxes and loans paid for railway construction. When the Doumer Bridge opened in Hanoi in 1902, trains could cross the Red River. The farmer at the opening is fictional.')
        directions[key][1] = '-pay'
    elif n == 221:
        name(1,'Ба Ба Кан, жена предводителя','Bà Ba Cẩn, vợ Đề Thám','Bà Ba Cẩn, the leader’s wife')
        goal('Покажи, как перемирие изменило жизнь семей в Йентхе и чем оно кончилось.',
             'Kể lại cuộc sống của các gia đình ở Yên Thế trong thời gian hòa hoãn và khi chiến sự trở lại.',
             'Show how the truce changed life for families in Yên Thế and how it ended.')
        beat(0,'Предводитель ушёл от погони. В 1897 году заключили перемирие.','Đề Thám thoát khỏi vòng vây. Năm 1897, hai bên hòa hoãn.','The leader escaped. The two sides agreed to a truce in 1897.')
    elif n == 222:
        name(1,'Принц Кыонг Де','Hoàng thân Cường Để','Prince Cường Để')
        name(2,'Нгуен Тхань, хозяин дома','Nguyễn Thành, chủ nhà','Nguyễn Thành, host')
        ru['prompts'][0] = 'Кто отправился на поиски единомышленников?'
    elif n == 223:
        # Hội trưởng Cường Để and northern delegate Nguyễn Thượng Hiền are
        # both participants. The composition represents their roles, not a photograph.
        # https://trithuc.itrithuc.vn/index.php?com=articles&fun=print&id=53537&language=vi
        # https://vannghe.ninhbinh.gov.vn/hoa-lu-ninh-binh-do-thi-di-san-thien-nien-ky-tram-tich-va-tiep-bien/dang-tu-man-mot-chien-si-cach-mang-kien-cuong-cua-viet-nam-quang-phuc-hoi-3253.html
        name(2,'Мыслитель Лян Цичао','Học giả Lương Khải Siêu','Scholar Liang Qichao')
        name(4,'Нгуен Тхыонг Хьен, делегат севера','Nguyễn Thượng Hiền, đại diện Bắc Kỳ','Nguyễn Thượng Hiền, northern delegate')
        s['team'][2] = [0,1,4]
        scene(2,'Новое общество в Гуанчжоу, 1912','Hội mới ở Quảng Châu, 1912','New society in Guangzhou, 1912')
        beat(0,'В Японии писателя ждёт китайский мыслитель.','Tại Nhật, Phan Bội Châu gặp một học giả Trung Quốc.','A Chinese scholar awaits the writer in Japan.')
        beat(1,'Спустя годы в Китае писателя поддержат принц и делегат севера.','Nhiều năm sau ở Trung Quốc, hoàng thân và đại diện Bắc Kỳ cùng góp sức.','Years later in China, the prince and the northern delegate join the writer.')
        ask(2,'Какой принц поддержит писателя и кто представит север?','Hoàng thân nào cùng Phan Bội Châu tham gia hội mới? Ai đại diện Bắc Kỳ?','Which prince joins the writer in the new society? Who represents the north?')
        fact('Лян Цичао посоветовал Фан Бой Тяу начать с образования. Около двухсот вьетнамцев отправились учиться в Японию. После революции в Китае писатель увидел другой путь к независимости. В 1912 году в Гуанчжоу он с товарищами создал общество, которое хотело сделать Вьетнам республикой. Его возглавил сам принц Кыонг Де.',
             'Lương Khải Siêu khuyên Phan Bội Châu chú trọng việc học. Khoảng hai trăm thanh niên Việt Nam sang Nhật du học. Cách mạng Tân Hợi ở Trung Quốc gợi cho ông một hướng đi mới. Năm 1912, ông cùng các đồng chí lập Việt Nam Quang Phục Hội tại Quảng Châu, hướng tới một nước Việt Nam cộng hòa độc lập. Chính hoàng thân Cường Để làm hội trưởng.',
             'Liang Qichao urged Phan Bội Châu to focus on education. Some two hundred Vietnamese students went to Japan. The revolution in China gave the writer a new idea. In 1912 he and his allies formed a society in Guangzhou to make Vietnam an independent republic. Prince Cường Để himself headed the society.')
    elif n == 224:
        vi['goal'] = 'Kể lại việc vua cha phải rời ngôi và ai lên thay.'
        beat(1,'Сановник и представитель Франции выбрали наследника. Оба будут на церемонии.','Đại thần và đại diện Pháp đã chọn người kế vị. Cả hai sẽ dự lễ.','The official and the French representative chose an heir. Both will attend the ceremony.')
        ru['fact'] = ru['fact'].replace('Зюи Тан.', 'Зюи Тан. Вспомни одноимённое общество из Куангнама. Там во главе стоял другой принц, Кыонг Де.')
        vi['fact'] += ' Đừng nhầm nhà vua với hoàng thân Cường Để, người đứng đầu Duy Tân Hội ở Quảng Nam.'
        en['fact'] += ' The Duy Tân Society in Quảng Nam had a similar name. Its leader was a different prince, Cường Để.'
    elif n == 225:
        # March precedes Duy Tân's September accession. All three reformers
        # faced punishment, separately. A common frame is a summary, not one trial.
        # https://baotanglichsu.vn/VI/Articles/3099/71345/chu-quoc-ngu-thuo-giao-thoi-giua-nhung-bien-co-chinh-tri.html
        # https://baodanang.vn/sang-mai-tinh-than-thuc-hoc-3353286.html
        intro('Ещё в марте 1907 года в Ханое учёный Лыонг Ван Кан открыл у себя дома бесплатную школу. Ему помогал Фан Тяу Чинь. А в Куангнаме Фан Тяу Чинь вместе с Хюинь Тхук Кхангом добивался, чтобы дети изучали полезные в жизни предметы. Чем рисковали сторонники новых школ?',
              'Trước khi vua Duy Tân lên ngôi, tháng 3 năm 1907, Lương Văn Can mở trường miễn phí ngay tại nhà mình ở Hà Nội. Phan Châu Trinh cũng góp sức. Ở Quảng Nam, ông cùng Huỳnh Thúc Kháng vận động dạy những môn thiết thực cho học trò. Những người mở trường gặp nguy hiểm gì?',
              'Earlier that year, in March 1907, Lương Văn Can opened a free school at his home in Hanoi. Phan Châu Trinh helped him. In Quảng Nam, Phan Châu Trinh and Huỳnh Thúc Kháng were also campaigning for lessons that children could use in everyday life. What risks did reformers face?')
        name(2,'Чан Куи Кап, реформатор','Nhà cải cách Trần Quý Cáp','Reformer Trần Quý Cáp')
        beat(1,'У двух реформаторов есть соратник — Чан Куи Кап.','Ngoài hai nhà cải cách, còn có người đồng chí Trần Quý Cáp.','The two reformers had another ally, Trần Quý Cáp.')
        scene(2,'Судьбы трёх реформаторов, 1908','Số phận ba nhà cải cách, 1908','Three reformers’ fates, 1908')
        s['team'][2] = [1,3,2]
        ask(2,'Кого вместе с двумя сторонниками школ в Куангнаме обвинили после протестов?','Ngoài Phan Châu Trinh và Huỳnh Thúc Kháng, ai cũng bị kết tội?','Which reformer faced charges along with Phan Châu Trinh and Huỳnh Thúc Kháng?')
        fact('В ханойской школе учили читать на куок-нгы, считать и пользоваться картами. В конце 1907 года власти закрыли школу. В 1908 году крестьяне в центре страны потребовали снизить налоги. Власти обвинили реформаторов в подстрекательстве. Фан Тяу Чиня и Хюинь Тхук Кханга сослали на остров Кондао. Чан Куи Капа казнили.',
             'Đông Kinh Nghĩa Thục dạy chữ Quốc ngữ, toán và địa lý. Cuối năm 1907, chính quyền đóng cửa trường. Năm 1908, nông dân miền Trung đòi giảm thuế. Chính quyền buộc tội các nhà cải cách xúi giục dân chúng. Phan Châu Trinh và Huỳnh Thúc Kháng bị đày ra Côn Đảo. Trần Quý Cáp bị xử tử.',
             'Hanoi’s free school taught reading in quốc ngữ, arithmetic and map skills. The authorities closed it in late 1907. When farmers in central Vietnam demanded lower taxes in 1908, officials accused reformers of stirring up protests. Phan Châu Trinh and Huỳnh Thúc Kháng were exiled to Côn Đảo. Trần Quý Cáp was executed.')
    elif n == 226:
        beat(0,'Купец нанял носильщика на весь путь до Куньмина.','Nhà buôn thuê phu khuân vác đi cùng đến tận Côn Minh.','The merchant hired the porter for the whole trip to Kunming.')
    elif n == 227:
        ru['intro'] = ru['intro'].replace('тоже решил поучиться за границей.', 'решил поучиться за границей.')
        vi['intro'] = vi['intro'].replace('cũng muốn ra nước ngoài', 'muốn ra nước ngoài')
        en['intro'] = en['intro'].replace('also wants', 'wants')
    elif n == 228:
        scene(0,'Чертёж театра, 1901','Bản vẽ nhà hát, 1901','Theatre plans, 1901')
    elif n == 229:
        ru['fact'] = ru['fact'].replace('куокнгы', 'куок-нгы').replace('по бесплатной школе в Ханое', 'по газете «Зядинь бао»')
        vi['fact'] = vi['fact'].replace('ở Đông Kinh Nghĩa Thục','trên tờ Gia Định báo')
        en['fact'] = en['fact'].replace('at Hanoi’s free school','in the newspaper Gia Định báo')
    elif n == 230:
        goal('Узнай, почему девочке придётся подождать первого урока.',
             'Tìm hiểu vì sao cô bé còn phải chờ mới được đến lớp.',
             'Find out why the girl must wait for her first lesson.')
    if n==197:
        name(2,'Поэт Нгуен Динь Тьеу','Nhà thơ Nguyễn Đình Chiểu','Poet Nguyễn Đình Chiểu')
    if n==201:
        put('intro','Вернёмся в 1863 год. Двор уступил Франции три южные провинции. Учёный Нгуен Чыонг То хочет открыть школу для инженеров. Министр может передать проект императору Ты Дыку, а епископ Готье знает, где в Европе найти учителей. С чего начать?', 'Trở lại năm 1863. Triều đình đã nhường ba tỉnh miền Đông Nam Kỳ cho Pháp. Nguyễn Trường Tộ muốn mở trường kỹ thuật. Một vị thượng thư có thể dâng đề nghị lên vua Tự Đức, còn Giám mục Gauthier biết tìm thầy ở đâu bên châu Âu. Nên bắt đầu từ đâu?', 'Back in 1863, the court has ceded three southern provinces to France. Scholar Nguyễn Trường Tộ wants a school for engineers. A minister can take the plan to Emperor Tự Đức. Bishop Gauthier knows where to find teachers in Europe. Where should the scholar start?')
        put('beat','Проект у двора. Нужны учителя из Европы.', 'Triều đình đã nhận đề nghị. Cần tìm thầy ở châu Âu.', 'The court has the plan. Teachers are needed from Europe.',i=0)
    if n in (204,209):
        name(3,'Лю Юнфу, «Чёрные флаги»','Lưu Vĩnh Phúc, quân Cờ Đen','Liu Yongfu, Black Flags')
    if n==204:
        put('beat','Крепость пала. На помощь идут «Чёрные флаги».','Thành thất thủ. Quân Cờ Đen đến tiếp viện.', 'The citadel fell. The Black Flags came to help.',i=1)
        scene(2,'«Чёрные флаги» у моста, 1873','Quân Cờ Đen ở Cầu Giấy, 1873','Black Flags at Cầu Giấy, 1873')
        ask(2,'Кто поведёт «Чёрные флаги» против Гарнье?', 'Ai chỉ huy quân Cờ Đen đánh Garnier?', 'Who leads the Black Flags against Garnier?')
    if n==206:
        directions[key][2]='-pay'
    if n==224:
        ru['fact']='Французские власти добились отречения Тхань Тхая. В сентябре 1907 года императором стал его маленький сын Зюи Тан. Пока мальчик рос, двором управляли регенты. Франция сохранила контроль над страной. А общество «Зюи Тан» из Куангнама возглавлял другой принц, Кыонг Де.'
    if n==201:
        put('beat','Учёный вернулся. Его ждёт император.', 'Nhà vua chờ gặp Nguyễn Trường Tộ khi ông về nước.', 'The scholar is back. The emperor awaits him.',i=1)
        scene(2,'Учёный снова в Хюэ','Nguyễn Trường Tộ trở về Huế','The scholar returns to Huế')
    if n==209:
        put('beat','Ханой пал. На помощь снова идут «Чёрные флаги».','Hà Nội thất thủ. Quân Cờ Đen lại đến cứu viện.', 'Hanoi fell. The Black Flags came to help again.',i=1)
