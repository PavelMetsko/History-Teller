"""Editorial pass from the fall of Đại La to the Trần academy (40–78)."""


def apply(n, s, captions, subs, directions):
    if not 40 <= n <= 78:
        return
    k = s['key']

    def put(field, ru, vi, en, at=None):
        for lang, value in zip(('ru', 'vi', 'en'), (ru, vi, en)):
            t = s['copy'][lang]
            if field in ('beat', 'sub'):
                table = captions if field == 'beat' else subs
                if table is not None:
                    table[k][lang][at] = value
            elif at is None:
                t[field] = value
            else:
                t[field][at] = value

    def name(i, *v): put('names', *v, at=i)
    def scene(i, *v): put('scenes', *v, at=i)
    def ask(i, *v): put('prompts', *v, at=i)
    def beat(i, *v): put('beat', *v, at=i)

    if n == 40:
        # Đại Việt sử ký toàn thư, ngoại kỷ V. Lý Tiến governed after the conquest.
        directions[k][0] = 'meet'
        put('intro',
            '930 год. Далёкий двор признал власть Кхук Тхыа Ми, но помощи оттуда ждать не приходится. Войска Южной Хань берут Дайла и оставляют в городе своего наместника. На юге полководец Зыонг Динь Нге собирает людей, чтобы вернуть город.',
            'Năm 930, triều đình ở xa đã công nhận Khúc Thừa Mỹ nhưng không thể cứu ông. Quân Nam Hán chiếm Đại La rồi cử người cai quản thành. Ở phía nam, tướng Dương Đình Nghệ tập hợp lực lượng để giành lại thành.',
            'In 930 a distant court has recognised Khúc Thừa Mỹ, but it cannot save him. Southern Han forces take Đại La and install a governor. To the south, General Dương Đình Nghệ gathers troops to retake the city.')
        name(2, 'Ли Тьен, наместник Южной Хань', 'Lý Tiến, quan Nam Hán', 'Lý Tiến, Southern Han governor')
        scene(0, 'Смена власти в Дайла', 'Đại La đổi chủ', 'A new ruler in Đại La')
        scene(1, 'Изгнание наместника', 'Đánh đuổi quan Nam Hán', 'Driving out the governor')
        scene(2, 'Удар своего офицера', 'Thuộc tướng phản chủ', 'Betrayed by an officer')
        ask(0, 'Кого Южная Хань назначила вместо пленённого Кхук Тхыа Ми?', 'Nam Hán cử ai thay Khúc Thừa Mỹ khi ông bị bắt?', 'Whom does Southern Han appoint after capturing Khúc Thừa Mỹ?')
        beat(0, 'Ли Тьен сменил пленённого Кхук Тхыа Ми.', 'Lý Tiến thay Khúc Thừa Mỹ bị bắt.', 'Lý Tiến replaced the captured Khúc Thừa Mỹ.')
        put('fact',
            'Полководец Южной Хань Ли Кхак Тинь взял в плен Кхук Тхыа Ми. Управлять городом оставили Ли Тьена. В 931 году Зыонг Динь Нге отбил Дайла. По преданию, он называл три тысячи своих бойцов приёмными сыновьями. Через шесть лет его убил собственный офицер Кьеу Конг Тьен. Против убийцы выступил зять погибшего, Нго Куен.',
            'Tướng Nam Hán Lý Khắc Chính bắt Khúc Thừa Mỹ. Lý Tiến được giao cai quản thành. Năm 931, Dương Đình Nghệ giành lại Đại La. Tương truyền ông nhận ba nghìn nghĩa quân làm con nuôi. Sáu năm sau, ông bị thuộc tướng Kiều Công Tiễn sát hại. Ngô Quyền, con rể ông, kéo quân đi trị tội kẻ phản bội.',
            'Southern Han general Lý Khắc Chính captured Khúc Thừa Mỹ. Lý Tiến took charge of the city. In 931 Dương Đình Nghệ won Đại La back. Tradition says he called three thousand of his soldiers his adopted sons. Six years later his officer Kiều Công Tiễn killed him. The general’s son-in-law Ngô Quyền marched against the killer.')
    elif n == 41:
        name(3, 'Принц Лю Хунцао', 'Hoàng tử Lưu Hoằng Tháo', 'Prince Lưu Hoằng Tháo')
    elif n == 42:
        put('sub', 'Кьеу Конг Тьен позвал на помощь флот Южной Хань.', 'Kiều Công Tiễn cầu cứu quân Nam Hán.', 'Kiều Công Tiễn called for help from the Southern Han fleet.', at=0)
    elif n == 43:
        put('title', 'Кому доверить наследника?', 'Vua sẽ gửi gắm con cho ai?', 'Who can protect the heir?')
        name(3, 'Вождь Фам Лень Конг', 'Hào trưởng Phạm Lệnh Công', 'Local chief Phạm Lệnh Công')
    elif n in (45, 47):
        name(3 if n == 45 else 1, 'Динь Льен, сын', 'Đinh Liễn, con trai', 'Son Đinh Liễn')
        if n == 47:
            put('title', 'Посол из семьи императора', 'Sứ giả trong hoàng tộc', 'An envoy from the emperor’s family')
            scene(2, 'Принц вернулся с послом', 'Hoàng tử về cùng sứ Tống', 'Prince and envoy meet the emperor')
    elif n == 46:
        put('title', 'Зачем в монете дырка?', 'Lỗ giữa đồng tiền để làm gì?', 'Why put a hole in a coin?')
    elif n == 49:
        put('intro',
            'В том же 979 году во дворце убили самого Динь Льена и его отца. Трон достался ещё одному сыну императора, маленькому Динь Тоану. Пока он растёт, за него правит командующий армией Ле Хоан. На севере империя Сун готовит вторжение. Кого войско захочет видеть на троне?',
            'Cũng năm 979, chính Đinh Liễn và vua cha bị sát hại trong cung. Một người con khác của vua là Đinh Toàn lên ngôi khi còn nhỏ. Lê Hoàn nắm binh quyền và thay vua lo việc nước. Nhà Tống đang chuẩn bị tiến quân từ phương bắc. Quân sĩ muốn ai lên ngôi?',
            'Later in 979 Đinh Liễn himself and his father were killed in the palace. Another son of the emperor, little Đinh Toàn, inherited the throne. Army commander Lê Hoàn governs for the child. The Song are preparing to invade from the north. Whom will the troops want on the throne?')
        name(2, 'Командующий Ле Хоан', 'Thập đạo tướng quân Lê Hoàn', 'Army commander Lê Hoàn')
        scene(1, 'Войско выбирает императора', 'Quân sĩ tôn vua', 'The army chooses an emperor')
    elif n == 50:
        # The second visit of Lý Giác is dated 987 in Đại Việt sử ký toàn thư.
        scene(1, 'Мирное посольство', 'Sứ giả đến hòa hiếu', 'A peaceful embassy')
        beat(1, 'Прошло несколько лет. Из Сун прибыл посол.', 'Vài năm sau, nhà Tống cử sứ sang.', 'Years later, a Song envoy arrived.')
        put('fact',
            'По летописи, Ле Хоан притворился, что сдаётся. Хоу Жэньбао погиб в засаде. Войска Сун ушли, и соседи снова обменялись послами. В 987 году Ле Хоан решил удивить посла Ли Цзюэ. Гость начал читать стихи о гусях, а лодочник тут же продолжил их в рифму. Король нарочно послал встречать гостя учёного монаха Фап Тхуана с веслом в руках.',
            'Theo sử cũ, Lê Hoàn giả vờ xin hàng. Hầu Nhân Bảo mắc phục binh và tử trận. Quân Tống rút về, hai bên lại cử sứ qua lại. Năm 987, Lê Hoàn sai thiền sư Pháp Thuận đóng vai người lái đò đi đón sứ giả Lý Giác. Khi sứ giả ngâm thơ về đôi ngỗng, người lái đò liền nối vần khiến khách bất ngờ.',
            'The chronicles say Lê Hoàn feigned surrender. Hầu Nhân Bảo died in an ambush. The Song withdrew and both courts sent envoys again. In 987 Lê Hoàn had a surprise for the envoy Lý Giác. When the guest recited lines about two geese, his boatman instantly replied in rhyme. The king had sent the learned monk Pháp Thuận to greet him in disguise.')
    elif n == 51:
        scene(2, 'Благодарность за пример', 'Nông dân cảm ơn vua đã làm gương', 'A farmer thanks the emperor')
        ask(2, 'Кто поблагодарит императора после первой борозды?', 'Ai cảm ơn vua sau khi vua cày luống đầu tiên?', 'Who thanks the emperor after he ploughs the first furrow?')
    elif n == 53:
        put('intro',
            'В 1005 году умер Ле Хоан. Его сыновья боролись за трон. Одного из них убили, и королём стал его брат Ле Лонг Динь. Во дворце служит стражник Ли Конг Уан. Его вырастили монахи. Почему один из них, Ван Хань, видит в стражнике будущего короля?',
            'Năm 1005, Lê Hoàn mất. Các con ông tranh ngôi. Một người bị giết, em trai là Lê Long Đĩnh lên làm vua. Trong cung có người lính giữ cửa tên Lý Công Uẩn, từ nhỏ đã sống ở chùa. Vì sao thiền sư Vạn Hạnh nghĩ người lính này sẽ làm vua?',
            'Lê Hoàn died in 1005. His sons fought for the throne. One was killed and his brother Lê Long Đĩnh became king. Among the palace guards is Lý Công Uẩn, who grew up in a monastery. Why does the monk Vạn Hạnh see a future king in this guard?')
        scene(2, 'Двор предлагает трон', 'Triều thần mời lên ngôi', 'The court offers the throne')
        beat(1, 'По преданию, монах увидел на дереве знак смены власти.', 'Tương truyền, nhà sư thấy điềm đổi triều trên cây.', 'In the legend the monk saw a sign of a new dynasty on the tree.')
        put('fact',
            'По летописи, только Ли Конг Уан остался оплакивать убитого. Новый король оценил его верность и доверил ему стражу. По легенде, после удара молнии на дереве проступили письмена. Монах Ван Хань прочёл в них, что к власти придёт семья Ли. В 1009 году король умер. Придворные предложили трон начальнику стражи. Так началась династия Ли.',
            'Sử cũ kể rằng chỉ Lý Công Uẩn ở lại khóc thương vị vua bị giết. Vua mới trọng lòng trung ấy, giao cho ông chỉ huy cấm quân. Tương truyền, trên cây gạo bị sét đánh hiện ra mấy dòng chữ. Thiền sư Vạn Hạnh đọc và đoán rằng nhà Lý sẽ lên thay nhà Lê. Năm 1009, khi vua mất, các quan tôn Lý Công Uẩn lên ngôi, mở đầu triều Lý.',
            'The chronicles say only Lý Công Uẩn stayed to mourn the slain king. The new king valued his loyalty and put him in charge of the guards. Legend says words appeared on a tree struck by lightning. The monk Vạn Hạnh read them as a sign that the Lý family would rule. When the king died in 1009, officials offered the throne to the commander of the guards. The Lý dynasty began.')
    elif n == 55:
        name(1, 'Воин Ле Фунг Хьеу', 'Tướng Lê Phụng Hiểu', 'General Lê Phụng Hiểu')
        put('intro',
            'В 1028 году умер основатель Тханглонга. Трое братьев наследника привели во дворец вооружённых людей. Один из них, принц Ву Дык, ждёт у ворот. Сам наследник не хочет начинать правление с боя против родных братьев.',
            'Năm 1028, vị vua đặt tên cho Thăng Long qua đời. Ba người anh em của thái tử đem quân vào cung. Một trong ba người là Vũ Đức Vương đang chờ ở cửa. Thái tử không muốn mở đầu triều đại bằng trận đánh với anh em mình.',
            'In 1028 the founder of Thăng Long dies. Three brothers of the crown prince bring armed men into the palace. One of them, Prince Vũ Đức, waits at the gates. The heir does not want to begin his reign by fighting his own brothers.')
    elif n == 57:
        put('title', 'Где искать нужный закон?', 'Tìm luật ở đâu?', 'Where is the law we need?')
    elif n == 58:
        scene(0, 'Король рассказывает сон при дворе', 'Vua kể giấc mơ trước triều đình', 'The king tells the court his dream')
        scene(3, 'Отказаться от строительства', 'Bỏ ý định xây chùa', 'Abandon the building plans')
    elif n == 60:
        put('intro',
            'В 1069 году спор о южной границе Дайвьета с Чампой перерос в войну. Король Ли Тхань Тонг и его полководец Ли Тхыонг Кьет ведут войско на юг. Им предстоит догнать правителя Чампы Те Ку. А в столице осталась И Лан, мать наследника. Кому доверить страну на время похода?',
            'Năm 1069, tranh chấp ở biên giới phía nam giữa Đại Việt và Chăm Pa dẫn đến chiến tranh. Vua Lý Thánh Tông cùng tướng Lý Thường Kiệt đem quân về phía nam truy đuổi vua Chăm Pa là Chế Củ. Ở kinh thành còn có Ỷ Lan, mẹ thái tử. Ai sẽ lo việc nước khi vua vắng mặt?',
            'In 1069 a dispute over the southern border between Đại Việt and Champa leads to war. King Lý Thánh Tông and his general Lý Thường Kiệt lead troops south to pursue Chế Củ, the king of Champa. The heir’s mother Ỷ Lan is still in the capital. Who can govern while the king is away?')
        scene(1, 'Король и полководец в погоне', 'Vua và tướng cùng truy đuổi', 'King and general in pursuit')
        scene(2, 'Три округа за свободу', 'Đổi ba châu để được thả', 'Three districts for freedom')
        ask(1, 'Кто вместе с королём Дайвьета догонит правителя Чампы?', 'Ai cùng vua Đại Việt đuổi bắt vua Chăm Pa?', 'Who joins the king of Đại Việt in pursuit of the king of Champa?')
        s['copy']['ru']['fact'] = s['copy']['ru']['fact'].replace('а Те Ку вернулся править Чампой', 'а Те Ку отпустили домой')
        s['copy']['en']['fact'] = s['copy']['en']['fact'].replace('Chế Củ returned to rule Champa', 'Chế Củ was allowed to go home')
    elif n == 61:
        name(1, 'Принц, будущий Ли Нян Тонг', 'Thái tử, sau là Lý Nhân Tông', 'Prince, future King Lý Nhân Tông')
        scene(1, 'Экзамен при юном короле', 'Khoa thi dưới thời vua nhỏ', 'The young king’s examination')
        scene(2, 'Победитель учит короля', 'Người đỗ đầu dạy vua', 'The winner teaches the king')
        beat(0, 'Принц начал учиться. В 1072 году он стал королём.', 'Thái tử đi học. Năm 1072, cậu lên ngôi.', 'The prince began his studies. In 1072 he became king.')
        ask(1, 'Какой книжник покажет свои знания юному королю?', 'Nhà nho nào dự thi dưới triều vua nhỏ?', 'Which scholar takes the exam at the young king’s court?')
    elif n == 62:
        name(1, 'Вождь горцев Тонг Дан', 'Tông Đản, thủ lĩnh miền núi', 'Tông Đản, leader of the hill troops')
        scene(0, 'Два пути наступления', 'Hai đường tiến quân', 'Two routes of attack')
        scene(1, 'Осада Юнчжоу', 'Vây thành Ung Châu', 'Siege of Yongzhou')
        scene(2, 'Приказ об отходе', 'Lệnh rút quân', 'Order to withdraw')
        beat(2, 'Войско уничтожило запасы и ушло.', 'Quân Đại Việt phá kho rồi rút về.', 'The army destroyed the supplies and left.')
    elif n == 63:
        scene(0, 'Приказ укрепить берег', 'Lệnh đắp lũy bên sông', 'Order to fortify the bank')
        scene(2, 'Переговоры об отступлении', 'Bàn việc rút quân', 'Talks on withdrawal')
        beat(0, 'Вдоль реки насыпали вал.', 'Quân Đại Việt đắp lũy bên sông.', 'Troops built a rampart along the river.')
    elif n == 64:
        name(1, 'Учитель Ле Ван Тхинь', 'Thầy Lê Văn Thịnh', 'Royal tutor Lê Văn Thịnh')
    elif n == 66:
        ask(1, 'К кому мать обратится во дворце?', 'Vào cung, người mẹ sẽ nhờ ai giúp?', 'Whom does the mother ask for help at the palace?')
    elif n == 67:
        scene(1, 'Брат приводит сына к королю', 'Em trai đưa con đến gặp vua', 'The king’s brother brings his son')
        ask(0, 'С кем король обсудит будущее племянника?', 'Vua bàn với ai về tương lai của cháu mình?', 'With whom does the king discuss his nephew’s future?')
        s['copy']['ru']['fact'] = s['copy']['ru']['fact'].replace('юноша занял', 'мальчик занял')
    elif n == 68:
        name(3, 'Чиновник До Ань Ву', 'Quan Đỗ Anh Vũ', 'Official Đỗ Anh Vũ')
    elif n == 69:
        put('intro',
            '1149 год. Юный Ли Ань Тонг уже одиннадцать лет на троне. Чиновник на берегу встречает заморские корабли. Купцы хотят остаться и торговать. Им нужно разрешение двора. Если оно придёт, рыбак готов показать чиновнику и гостям тихую бухту.',
            'Năm 1149, vị vua trẻ Lý Anh Tông đã ở ngôi mười một năm. Một viên quan ra bờ biển đón thuyền buôn từ nước ngoài. Khách muốn xin triều đình cho ở lại buôn bán. Nếu được phép, một ngư dân sẽ dẫn viên quan và khách đến một vũng biển kín gió.',
            'In 1149 young Lý Anh Tông has ruled for eleven years. An official greets trading ships from abroad. The merchants want permission from the court to stay and trade. If the court agrees, a fisherman will guide the official and the visitors to a sheltered bay.')
        ask(2, 'Каких двух людей рыбак проводит к пристаням после ответа двора?', 'Sau khi có phép, ngư dân dẫn hai người nào đến bến?', 'After approval, which two people does the fisherman guide to the port?')
    elif n == 70:
        put('intro',
            'С открытия порта Вандон прошло больше двадцати лет. В 1172 году Ли Ань Тонг хочет нанести берега на карту и узнать, чем живут люди на островах. В море королю нужен проводник, который знает каждую бухту. А на берегу кто-то должен записать рассказы местных жителей.',
            'Năm 1172, hơn hai mươi năm sau ngày mở cảng Vân Đồn, Lý Anh Tông muốn vẽ bản đồ bờ biển và tìm hiểu đời sống dân trên đảo. Trên biển, vua cần người dẫn đường biết rõ từng vũng vịnh. Lên bờ, ai sẽ ghi lại lời kể của người dân?',
            'In 1172, more than twenty years after Vân Đồn opened, Lý Anh Tông wants a map of the coast and an account of island life. At sea the king needs a guide who knows every bay. Once ashore, someone must write down the stories of local people.')
    elif n == 71:
        put('intro',
            'В 1175 году умирает Ли Ань Тонг. Он выбрал наследником двухлетнего сына, будущего короля Ли Као Тонга. Пока мальчик растёт, за него будет править регент То Хьен Тхань. Императрица Тьеу Линь хочет вернуть право на трон старшему сыну. Получится ли купить согласие регента?',
            'Năm 1175, Lý Anh Tông sắp mất. Vua chọn con trai nhỏ mới hai tuổi nối ngôi, sau là Lý Cao Tông. Tô Hiến Thành sẽ thay vua nhỏ lo việc nước. Hoàng hậu Chiêu Linh muốn giành lại ngôi cho hoàng tử cả. Liệu vàng bạc có khiến vị quan nhiếp chính đổi ý?',
            'In 1175 Lý Anh Tông is dying. He has chosen his two-year-old son, the future Lý Cao Tông, as heir. The regent Tô Hiến Thành will govern for the boy. Empress Chiêu Linh wants the elder prince restored as heir. Can gold buy the regent’s support?')
        name(2, 'Юный король Ли Као Тонг', 'Vua nhỏ Lý Cao Tông', 'Young King Lý Cao Tông')
        name(3, 'Чан Чунг Та, дела двора', 'Trần Trung Tá lo việc nước', 'Trần Trung Tá runs the court')
        name(4, 'Ву Тан Дыонг, уход за больным', 'Vũ Tán Đường chăm người bệnh', 'Vũ Tán Đường nurses the regent')
        beat(1, 'Регент вернул золото. В 1179 году он заболел.', 'Ông trả lại vàng. Năm 1179, ông lâm bệnh.', 'The regent returned the gold. In 1179 he fell ill.')
        ask(2, 'Кто уже ведёт дела страны, пока регент болен?', 'Ai đang lo việc nước khi quan nhiếp chính ốm?', 'Who is already running the country while the regent is ill?')
        scene(2, 'Назначить за умение править', 'Chọn người lo việc nước', 'Choose the administrator')
        scene(3, 'Назначить за заботу', 'Chọn người chăm bệnh', 'Choose the caregiver')
    elif n == 72:
        put('intro',
            '1209 год. Маленький король Ли Као Тонг давно вырос. Его полководец Фам Бинь Зи подавил мятеж, но соперник обвинил его в измене. Король приказал арестовать полководца. На выручку спешит его офицер Куать Бок с солдатами. Во дворце вместе с королём его сын Шам.',
            'Năm 1209, cậu bé Lý Cao Tông năm nào đã trưởng thành. Tướng Phạm Bỉnh Di vừa dẹp loạn thì bị đối thủ vu tội làm phản. Vua sai bắt ông. Quách Bốc, một tướng dưới quyền Phạm Bỉnh Di, đưa quân tới cứu. Trong cung có vua và con trai là thái tử Sảm.',
            'It is 1209. The boy king Lý Cao Tông has grown up. His general Phạm Bỉnh Di put down a revolt, but a rival accused him of treason. The king ordered his arrest. The general’s officer Quách Bốc marches to the rescue. The king and his son Sảm are in the palace.')
        scene(1, 'Отец и сын бегут от мятежников', 'Vua và thái tử chạy trốn quân nổi dậy', 'Father and son flee the rebels')
        scene(2, 'Свадьба в Хайапе', 'Đám cưới ở Hải Ấp', 'Wedding in Hải Ấp')
    elif n == 74:
        scene(1, 'Игра с платком', 'Trò chơi với chiếc khăn', 'A game with a scarf')
        scene(2, 'Свадьба и смена власти', 'Nữ hoàng nhường ngôi', 'Marriage and succession')
        beat(1, 'Девочка бросила платок. Чан Тху До объявил, что жених выбран.', 'Cô bé ném khăn. Trần Thủ Độ liền báo tin nữ hoàng đã chọn chồng.', 'She tossed a scarf. Trần Thủ Độ declared she had chosen a husband.')
    elif n == 75:
        put('title', 'Между братьями', 'Giữa hai anh em', 'Between two brothers')
        put('intro',
            '1226 год. Пока Чан Кань мал, за него правит Чан Тху До. Он боится, что прежнего короля позовут из монастыря обратно на трон. Спустя одиннадцать лет Чан Тху До снова вмешается в судьбу семьи. На этот раз его решение поссорит короля со старшим братом Чан Льеу.',
            'Năm 1226, Trần Cảnh còn nhỏ nên Trần Thủ Độ thay vua nắm quyền. Ông lo dân chúng sẽ đón vị vua cũ đang tu ở chùa về lại ngai vàng. Mười một năm sau, Trần Thủ Độ lại can thiệp vào chuyện hoàng gia. Lần này, quyết định của ông khiến nhà vua và anh trai là Trần Liễu bất hòa.',
            'In 1226 Trần Thủ Độ rules for young Trần Cảnh. He fears people may bring the former king back from his monastery to reclaim the throne. Eleven years later Trần Thủ Độ will intervene in the family again. This time his decision will divide the king and his elder brother Trần Liễu.')
        scene(0, 'Угроза в монастыре', 'Lời đe dọa ở chùa', 'Threat at the monastery')
        scene(1, '1237 год. Королю нужен наследник', 'Năm 1237, vua cần người nối ngôi', 'In 1237 the king needs an heir')
        scene(2, 'Король закрывает брата собой', 'Vua che chở cho anh trai', 'The king shields his elder brother')
        beat(0, 'Бывший король погиб. Через 11 лет у нового всё ещё нет наследника.', 'Vua cũ mất. Mười một năm sau, vua mới vẫn chưa có người nối ngôi.', 'The former king died. Eleven years later the new king still had no heir.')
        beat(1, 'Жену Чан Льеу выдали за короля. Чан Льеу восстал.', 'Vua bị ép lấy vợ của anh mình. Trần Liễu nổi dậy.', 'The king was forced to marry his brother’s wife. Trần Liễu rebelled.')
        put('fact',
            'По летописи, Чан Тху До вынудил бывшего короля покончить с собой. В 1237 году у Чан Каня и Ли Тьеу Хоанг не было наследника. Чан Тху До разлучил супругов. Он отнял у Чан Льеу беременную жену и выдал её за короля. Чан Льеу поднял мятеж. Когда он сдался, король закрыл брата собой от меча Чан Тху До.',
            'Theo sử cũ, Trần Thủ Độ ép vua cũ tự vẫn. Năm 1237, Trần Cảnh và Lý Chiêu Hoàng chưa có con nối ngôi. Trần Thủ Độ chia rẽ hai người, buộc vua lấy người vợ đang mang thai của anh mình. Trần Liễu nổi dậy. Khi ông đến hàng, nhà vua lấy thân mình che cho anh trước lưỡi gươm của Trần Thủ Độ.',
            'The chronicles say Trần Thủ Độ drove the former king to take his own life. In 1237 Trần Cảnh and Lý Chiêu Hoàng had no heir. Trần Thủ Độ separated the couple and forced the king to marry his elder brother’s pregnant wife. Trần Liễu rebelled. When he surrendered, the king shielded his brother from Trần Thủ Độ’s sword.')
    elif n == 76:
        put('goal', 'Проведи двух соперников через экзамен и узнай, кто победит.', 'Đưa hai thí sinh qua kỳ thi và tìm xem ai đỗ đầu.', 'Guide two rivals through the exam and discover who comes first.')
        scene(1, 'Учитель проверяет соперников', 'Thầy kiểm tra hai trò', 'The teacher tests both rivals')
    elif n == 77:
        beat(1, 'Землемер повёл хозяина с расчётами в казну.', 'Người đo đất đưa chủ ruộng và kết quả đo đến kho bạc.', 'The surveyor took the farmer and the figures to the treasury.')
    elif n == 78:
        put('epilogue', 'Что изучали в новой школе?', 'Trường mới dạy những gì?', 'What did the new school teach?')
        put('fact',
            'В 1253 году при дворе Чан открыли школу Куокхоквиен. Там учёные объясняли ученикам древние книги о том, как вести себя с другими людьми и как управлять страной. Будущим чиновникам эти знания пригодились на службе. Учитель и ученик в нашей истории вымышлены.',
            'Năm 1253, triều Trần lập Quốc học viện. Các nhà nho giảng cho học trò về cách đối nhân xử thế và việc trị nước qua Tứ thư, Ngũ kinh. Đó là những kiến thức cần cho người ra làm quan. Thầy và trò trong câu chuyện là nhân vật hư cấu.',
            'In 1253 the Trần court founded the Quốc học viện. Scholars taught pupils how to treat other people and how to govern a country by reading the Confucian classics together. Future officials could draw on these lessons at court. The teacher and pupil in our story are fictional.')
    if n==50:
        put('scenes','Посол при дворе','Sứ giả vào chầu','The envoy at court',1)
        put('scenes','Новый визит и стихи о гусях','Lần sau và bài thơ về ngỗng','Another visit and a poem about geese',2)
        for t in s['copy'].values():
            t['fact']=t['fact'].replace('В 987 году Ле Хоан','В следующий приезд Ле Хоан').replace('Năm 987, Lê Hoàn','Lần sau, Lê Hoàn').replace('In 987 Lê Hoàn','On the next visit Lê Hoàn')
    if n==76:
        put('scenes','Последний урок младшего','Buổi học cuối của cậu bé nhỏ tuổi hơn','The younger boy’s last lesson',0)
