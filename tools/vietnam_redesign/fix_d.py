"""Review of the early Lê court through the poetry of the 1740s."""

def apply(n, s, captions, subs, directions):
    if not 117 <= n <= 154:
        return
    key = s['key']
    def set3(field, ru, vi, en, i=None):
        for lang, value in zip(('ru','vi','en'), (ru, vi, en)):
            t = s['copy'][lang]
            if field in ('beat', 'sub'):
                table = captions if field == 'beat' else subs
                if table is not None:
                    table[key][lang][i] = value
            elif i is None:
                t[field] = value
            else:
                t[field][i] = value
    def add(field, ru, vi, en):
        for lang, value in zip(('ru','vi','en'), (ru, vi, en)):
            s['copy'][lang][field] += ' ' + value
    def name(i,*a): set3('names', *a, i=i)
    def scene(i,*a): set3('scenes', *a, i=i)
    def prompt(i,*a): set3('prompts', *a, i=i)
    def beat(i,*a): set3('beat', *a, i=i)
    if n == 117:
        scene(2,'Один в поле','Một mình ngoài đồng','Alone in the field')
        prompt(2,'Кто сам засеет поле после возвращения домой?', 'Ai sẽ một mình ra đồng cấy lúa sau khi về quê?', 'Who goes out alone to plant rice after coming home?')
    elif n == 118:
        set3('intro','В 1433 году Ле Лой тяжело болен. Его сын Ле Тхай Тонг ещё ребёнок. Старый соратник Ле Шат готов помочь мальчику управлять страной. А когда юный король подрастёт, захочет ли полководец уступить ему власть?',
             'Năm 1433, Lê Lợi lâm bệnh nặng. Con ông là Lê Thái Tông còn nhỏ. Lê Sát từng cùng vua đánh giặc, giờ sẽ giúp con vua lo việc nước. Khi vua trẻ lớn lên, vị tướng có chịu trao lại quyền quyết định không?',
             'In 1433 Lê Lợi is gravely ill. His son Lê Thái Tông is still a child. The king’s old comrade Lê Sát can help the boy rule. But will the general give up power when the young king grows older?')
    elif n == 120:
        add('intro','У короля есть годовалый сын. Мать наследника зовут Нгуен Тхи Ань.','Vua có con trai mới một tuổi. Mẹ cậu bé là Nguyễn Thị Anh.','The king has a one-year-old son. The boy’s mother is Nguyễn Thị Anh.')
        scene(2,'Приговор супругам и смена власти','Bản án và người phụ chính','The verdict and the regency')
        prompt(2,'Кто эти двое обвиняемых и кто будет править за малыша?','Hai vợ chồng nào bị buộc tội? Ai lo việc nước thay vua nhỏ?','Which couple faces charges and who governs for the baby?')
        # No attack or killer animation. The cause of the king’s death is unknown.
    elif n == 121:
        scene(1,'Расчистка по приказу двора','Nạo vét sông theo lệnh vua','Clearing the channel by royal order')
        scene(2,'Лодочник в одиночку','Một mình chở gạo','A solo rice run')
        beat(1,'Мастер и лодочник расчистили русло.','Người thợ và người lái đò đã khơi thông dòng sông.','The builder and boatman cleared the channel.')
        directions[key][1]='march'
    elif n == 122:
        set3('title','Три брата, один трон','Ba anh em, một ngai vàng','Three brothers, one throne')
        s['copy']['ru']['goal']='Покажи, как за восемь месяцев на троне успели побывать три брата.'
        add('intro','В стороне пока остаётся младший из братьев, Ле Тхань Тонг.','Hai anh em còn một người em nữa là Lê Thánh Tông.','There is a younger brother too, Lê Thánh Tông.')
        s['copy']['ru']['fact']=s['copy']['ru']['fact'].replace('снял обвинения с Нгуен Чая','восстановил доброе имя казнённого советника Нгуен Чая')
    elif n == 123:
        set3('intro','Ле Тхань Тонг хочет передать один приказ сразу в несколько уездов. Кто сможет получить его от короля и отправить гонца в дальний уголок области?','Lê Thánh Tông cần truyền một mệnh lệnh đến nhiều huyện. Ai có thể nhận lệnh vua rồi cử người đưa tin đến tận huyện xa nhất trong vùng?', 'Lê Thánh Tông needs one order to reach several districts. Who can take it from the king and send a messenger to the farthest corner of the region?')
        name(1,'Чиновник области','Quan địa phương','Regional official')
        s['copy']['ru']['fact']=s['copy']['ru']['fact'].replace('сообщали ему о делах на местах','докладывали о делах в своих областях')
    elif n == 125:
        name(2,'Бо Чи Чи, правитель юга','Bô Trì Trì, vua phương nam','Bô Trì Trì, southern ruler')
        scene(2,'Переговоры с Пандурангой','Đàm phán với Panduranga','Talks with Panduranga')
        s['copy']['vi']['title']='Đồ Bàn (Vijaya), 1471'
    elif n == 126:
        s['cast'][1:]=[413,414]
        scene(1,'Чиновник один на пустоши','Viên quan đi xem đất một mình','The official surveys the land alone')
        s['copy']['ru']['epilogue']='Кто распоряжался работой на новых полях?'
        s['copy']['ru']['goal']='Найди пустующую землю и подведи к ней воду для посева риса.'
        beat(2,'На поле подвели воду для риса.','Nước đã được dẫn vào ruộng lúa.','Water now reaches the rice field.')
    elif n == 127:
        name(3,'Племянник покойного','Cháu trai bên chồng','Husband’s nephew')
        add('intro','Судья выслушает вдову, а потом вызовет и племянника.','Quan án sẽ nghe bà góa trình bày rồi mới gọi cả người cháu đến.','The judge will hear the widow first, then call the nephew in too.')
    elif n == 128:
        s['copy']['ru']['scenes'][1]='Летопись Дайвьета'
        add('fact','Помнишь Нгуен Чыка? В списке за 1442 год его имя стоит первым.', 'Bạn còn nhớ Nguyễn Trực không? Tên ông đứng đầu danh sách khoa thi năm 1442.', 'Remember Nguyễn Trực? His name heads the list for 1442.')
    elif n == 129:
        s['cast'][1]=129  # Distinguish the mapmaker from the named scholar in 128.
    elif n == 130:
        set3('fact','После двух богатых урожаев король сочинил девять стихотворений. По его просьбе двадцать восемь придворных ответили ему в стихах. К 1495 году их работы собрали в одну книгу, «Куинь уйен кыу ка».','Sau hai vụ mùa bội thu, vua làm chín bài thơ rồi mời hai mươi tám bề tôi họa lại. Đến năm 1495, tập Quỳnh uyển cửu ca đã hoàn thành.', 'After two good harvests the king wrote nine poems. At his request twenty-eight courtiers answered in verse. By 1495 their poems formed one collection, Quỳnh uyển cửu ca.')
    elif n == 131:
        s['copy']['ru']['goal']='Помоги Чан Као собрать отряд. Он говорит, что его предки правили страной до династии Ле.'
    elif n == 132:
        name(1,'Ле Кунг Хоанг, брат короля','Lê Cung Hoàng, em vua','Lê Cung Hoàng, king’s brother')
        name(3,'Мак Данг Зоань, сын полководца','Mạc Đăng Doanh, con vị tướng','Mạc Đăng Doanh, general’s son')
    elif n == 133:
        scene(2,'Экзаменатор объявляет итог','Quan chấm thi báo kết quả','The examiner announces the result')
    elif n == 134:
        scene(2,'Дыня и новый командир','Quả dưa và người kế nhiệm','The melon and the next commander')
        name(3,'Зыонг Тяп Нят, перебежчик','Dương Chấp Nhất, hàng tướng','Dương Chấp Nhất, defector')
        # motion.animate already stages the fall for key 55, panel 3.
        beat(2,'Нгуен Ким умер. Позже войско возглавил его зять.','Nguyễn Kim mất. Sau đó con rể ông nắm binh quyền.','Nguyễn Kim died. His son-in-law later took command.')
    elif n == 135:
        scene(2,'Гонец с приказом остановиться','Người đưa tin mang lệnh dừng quân','The messenger carries the order to halt')
        for lang, phrase, replacement in [('ru','на пять лет назад','на пять лет назад, в 1540 год'),('vi','năm năm trước','năm năm trước, vào năm 1540'),('en','five years','five years to 1540')]:
            t=s['copy'][lang]
            t['intro']=t['intro'].replace(phrase,replacement)
    elif n == 136:
        set3('title','Убежище за горами','Nơi nương náu bên kia núi','Shelter beyond the mountains')
        name(1,'Отшельник Нгуен Бинь Кхьем','Ẩn sĩ Nguyễn Bỉnh Khiêm','Nguyễn Bỉnh Khiêm, hermit')
        name(3,'Нгуен Фук Нгуен, сын','Nguyễn Phúc Nguyên, con trai','Nguyễn Phúc Nguyên, son')
        s['copy']['ru']['intro']=s['copy']['ru']['intro'].replace('спросил у отшельника совета','послал гонца за советом к отшельнику')
    elif n == 137:
        set3('sub','В 1593 году король Ле вернулся в столицу. Войском командовал Чинь Тунг.', 'Năm 1593, vua Lê về kinh. Trịnh Tùng vẫn nắm binh quyền.', 'In 1593 the Lê king returned to the capital. Trịnh Tùng still led the army.', i=2)
    elif n == 138:
        scene(3,'Отнести донесение королю','Dâng tờ trình lên vua','Take the report to the king')
        s['bg'][3]=45
        prompt(2,'Вспомни, у кого осталось войско после возвращения короля?','Khi vua về kinh, ai vẫn nắm binh quyền?','Who kept command of the troops when the king returned?')
    elif n == 140:
        scene(0,'Старуха появляется ночью','Bà lão hiện ra ban đêm','The woman appears at night')
        scene(1,'Пророчество о храме','Lời tiên đoán về ngôi chùa','A prophecy about a temple')
    elif n == 141:
        # Keep the Japanese port official visually distinct from the next headman.
        s['cast']=[189,413,129]
    elif n == 142:
        s['cast'][3]=166
        scene(1,'Почётная фамилия купца','Thương nhân được ban họ Nguyễn','An honorary family name')
        scene(2,'Свадьба в Хойане','Đám cưới ở Hội An','Wedding in Hội An')
        beat(1,'Правитель дал купцу свою фамилию в знак почёта.','Chúa ban họ Nguyễn cho thương nhân để tỏ lòng trọng đãi.','The lord honoured the merchant with his family name.')
    elif n == 143:
        s['cast'][1:]=[171,189]
        # The translator also carries the cloth, so the weaver stays in the village.
        set3('intro','Вслед за Нгок Хоа в Нагасаки плывут корабли с шёлком. В деревне у Хойана ткачиха одна заканчивает работу. Она не успеет в порт сама. Знакомый переводчик может забрать ткань и договориться с японским купцом. Успеет ли он к отплытию?',
             'Sau khi công nữ Ngọc Hoa sang Nagasaki, thuyền chở lụa vẫn đi theo tuyến ấy. Trong một làng gần Hội An, người thợ dệt một mình dệt nốt tấm lụa. Chị không kịp ra cảng. Người thông ngôn có thể đến lấy lụa và thay chị bán cho thương nhân Nhật. Liệu anh có kịp ra bến?',
             'Silk ships follow Ngọc Hoa’s route to Nagasaki. In a village near Hội An a weaver is finishing a cloth alone. She cannot get to port in time. An interpreter offers to collect the silk and sell it to a Japanese merchant. Can he reach the ship before it sails?')
        prompt(1,'Кто заберёт у ткачихи шёлк для продажи в порту?', 'Ai nhận lụa từ người thợ dệt để đem ra cảng bán?', 'Who collects the silk from the weaver to sell at the port?')
        beat(1,'Переводчик забрал ткань у ткачихи.','Người thông ngôn đã nhận lụa.','The interpreter collected the silk.')
        directions[key][2]='-pay'
    elif n == 144:
        scene(2,'Принцесса помогает вести переговоры','Công nữ giúp hai bên bàn chuyện thuế','The princess helps both sides negotiate')
        prompt(2,'Кто поможет мужу и правителю юга договориться о пошлинах?', 'Ai giúp chồng bàn chuyện thu thuế với chúa Nguyễn?', 'Who helps her husband and the southern lord discuss customs duties?')
        add('fact','Участие принцессы в переговорах мы представили для игры.','Cảnh công nữ giúp hai bên thương lượng là hư cấu.','We imagined the princess helping with the negotiations.')
    elif n == 145:
        s['team'][1]=[0,1]
        directions[key][1]='talk'
        name(3,'Нгуен Хыу Зат, ученик','Nguyễn Hữu Dật, học trò','Nguyễn Hữu Dật, pupil')
        s['copy']['vi']['scenes'][0]='Người chăn trâu gặp chúa Nguyễn'
        scene(1,'Совет о тайнике в подносе','Kế giấu sắc trong mâm','A plan to hide the decree')
        prompt(1,'Кому советник предложит спрятать грамоту в подносе?', 'Đào Duy Từ bày kế giấu sắc trong mâm cho vị chúa nào?', 'Which lord hears the adviser’s plan to hide the decree in a tray?')
        beat(1,'Советник придумал, как вернуть грамоту.','Đào Duy Từ nghĩ ra cách trả lại sắc phong.','The adviser found a way to return the decree.')
        set3('fact','Южный правитель с почтением называл Дао Зюи Ты Учителем. Отсюда и «стена учителя». По преданию, по его совету посланник вернул на север королевскую грамоту о пожаловании титула, спрятав её в подносе с двойным дном. В 1630 и 1631 годах советник помог возвести две линии укреплений между горами и морем. Позже их защищал Нгуен Хыу Зат.',
             'Chúa Nguyễn kính trọng gọi Đào Duy Từ là Thầy, nên lũy ông dựng được gọi là Lũy Thầy. Tương truyền theo kế của ông, sứ giả giấu sắc phong của vua Lê trong mâm hai đáy để trả lại cho chúa Trịnh. Năm 1630 và 1631, Đào Duy Từ giúp dựng hai tuyến lũy giữa núi và biển. Về sau, Nguyễn Hữu Dật góp sức giữ lũy.',
             'The southern lord called Đào Duy Từ “Teacher” out of respect. That gave the Teacher’s Wall its name. In one tale, an envoy hid a royal decree granting a title in a tray with a false bottom and took it back north on his advice. In 1630 and 1631 the adviser helped build two lines of defences between the mountains and the sea. Nguyễn Hữu Dật later helped defend them.')
        ref='https://scov.gov.vn/ban-sac-van-hoa/viet-su-giai-thoai/lan-hien-ke-lon-dau-tien-cua-dao-duy-tu.html'
        add('source',ref,ref,ref)
    elif n == 146:
        prompt(1,'Кто остался на берегу с непроданными тканями?', 'Ai còn đứng ở bến với số vải chưa bán được?', 'Who is left on shore with unsold cloth?')
    elif n == 147:
        name(2,'Местный христианин','Giáo dân người Việt','Local Christian')
        name(1,'Александр де Род, ученик','Alexandre de Rhodes, học trò','Alexandre de Rhodes, pupil')
        set3('intro','Хойан, начало 1620-х. Война Чинь и Нгуен ещё впереди. Миссионеры из Европы учат вьетнамский, чтобы проповедовать. Де Пина слышит, что от тона меняется смысл слова. Как передать разницу на письме латинскими буквами?',
             'Vùng Hội An, đầu những năm 1620, trước chiến tranh Trịnh – Nguyễn. Các giáo sĩ châu Âu cần học tiếng Việt để giảng đạo. Francisco de Pina nhận ra chỉ cần đổi thanh điệu là nghĩa của từ đã khác. Làm sao ghi lại sự khác biệt ấy bằng chữ cái Latinh?',
             'Near Hội An in the early 1620s, before the Trịnh–Nguyễn war, European missionaries are learning Vietnamese so they can preach. Francisco de Pina notices that a change in tone changes a word’s meaning. How can he show that in Latin letters?')
        # Avoid choosing a dialect-specific example of tone.
        s['copy']['ru']['fact']=s['copy']['ru']['fact'].replace('куок-нгы','куокнгы')
    elif n == 148:
        prompt(1,'Кто в одиночку решит, стоит ли продолжать наступление?', 'Ai một mình cân nhắc xem có nên tiến quân tiếp không?', 'Who weighs up the risks of advancing, alone in camp?')
        t=s['copy']['ru']
        t['fact']=t['fact'].replace('обошлись семь уездов','обошёлся захват семи уездов').replace('у реки Лам','на южном берегу реки Лам')
    elif n == 149:
        set3('intro','Семь уездов южане не удержали. В 1672 году, через 45 лет после начала войны, Чинь Так вновь ведёт северян к «стене учителя». На юге Нгуен Фук Тан доверяет войско молодому сыну. Если враг пробьёт стену, подкрепление поведёт опытный Нгуен Хыу Зат.',
             'Quân Nguyễn đã mất bảy huyện vừa chiếm. Năm 1672, sau 45 năm giao tranh, Trịnh Tạc lại đưa quân đến Lũy Thầy. Chúa Nguyễn Phúc Tần giao binh quyền cho người con còn trẻ. Nếu lũy bị phá, lão tướng Nguyễn Hữu Dật sẽ dẫn quân tiếp viện.',
             'The south lost the seven districts it had taken. In 1672, 45 years into the war, Trịnh Tạc leads northern troops back to the Teacher’s Wall. In the south Nguyễn Phúc Tần entrusts the army to his young son. If the wall breaks, veteran commander Nguyễn Hữu Dật will bring reinforcements.')
        scene(0,'Войско для принца','Giao quân cho con','An army for the prince')
        scene(3,'Оставить стену','Bỏ lũy','Abandon the wall')
        prompt(2,'Кто привёл подкрепление и кто отступает на север?', 'Ai dẫn quân tiếp viện, ai rút quân về bắc?', 'Who brought reinforcements and who retreats north?')
        directions[key][2]='split'
    elif n == 150:
        scene(2,'Крепость Мак Кинь Ву','Thành của Mạc Kính Vũ','Mạc Kính Vũ’s fortress')
    elif n == 151:
        s['team'][0]=[2]
        s['cast']=s['cast'][:4]
        for t in s['copy'].values():
            t['names']=t['names'][:4]
        name(0,'Правитель Нгуен Фук Тю','Chúa Nguyễn Phúc Chu','Lord Nguyễn Phúc Chu')
        name(1,'Чиновник Нгуен Хыу Кань','Quan Nguyễn Hữu Cảnh','Official Nguyễn Hữu Cảnh')
        name(3,'Мак Кыу, глава порта','Mạc Cửu, người đứng đầu cảng','Mạc Cửu, port chief')
        set3('intro','После перемирия с Чинь дом Нгуен обращает внимание на юг. У реки Донгнай уже живут кхмеры и выходцы из Дайвьета. В 1679 году туда плывут беженцы из Китая во главе с Чан Тхыонг Сюеном. Кто позже приедет считать дворы и к кому обратится за защитой глава порта Хатьен?',
             'Sau khi ngừng giao tranh với họ Trịnh, họ Nguyễn chú ý đến miền nam. Ven sông Đồng Nai đã có người Khmer và người Việt sinh sống. Năm 1679, Trần Thượng Xuyên dẫn một đoàn người từ Trung Quốc đến lánh nạn. Sau này ai sẽ đến lập sổ hộ dân? Người đứng đầu cảng Hà Tiên sẽ nhờ ai bảo hộ?',
             'After the truce with the Trịnh, the Nguyễn look south. Khmer communities and settlers from Đại Việt live along the Đồng Nai. In 1679 Trần Thượng Xuyên leads refugees from China there. Who will come to register households? And whose protection will the chief of Hà Tiên port seek?')
        prompt(0,'Кто ведёт флотилию беженцев на Донгнай?', 'Ai dẫn đoàn thuyền lánh nạn đến Đồng Nai?', 'Who leads the refugee boats to the Đồng Nai?')
        beat(0,'1679 год. Беженцы прибыли на Донгнай.','Năm 1679, đoàn người đến Đồng Nai.','1679. The refugees reach the Đồng Nai.')
        beat(1,'1698 год. В Зядине считают дворы.','Năm 1698, Gia Định lập sổ hộ dân.','1698. Gia Định registers households.')
        beat(2,'1708 год. Хатьен ищет защиты у Нгуен.','Năm 1708, Hà Tiên xin chúa Nguyễn bảo hộ.','1708. Hà Tiên seeks Nguyễn protection.')
    elif n == 152:
        set3('fact','Колокол из бронзы весил почти две тонны. Его высота вместе с петлёй для подвешивания — два метра сорок сантиметров. Так правитель, отправлявший чиновников на юг, оставил след и в старом центре своих владений. Мастера и монаха мы придумали.',
             'Quả chuông đồng nặng gần hai tấn và cao 2,4 mét tính cả quai. Vị chúa từng cử quan đi xa về phương nam cũng để lại dấu ấn ở vùng đất cũ của gia đình mình. Người thợ và nhà sư trong truyện là hư cấu.',
             'The bronze bell weighed nearly two tonnes. With its hanging loop it stood 2.4 metres tall. The ruler who had sent officials far to the south also left his mark on his family’s old heartland. The bell maker and monk are fictional.')
        src='Cục Di sản văn hóa, Đại hồng chung chùa Thiên Mụ, https://dsvh.gov.vn/dai-hong-chung-chua-thien-mu-3056'
        set3('source',src,src,src)
        prompt(2,'Кто при мастере впервые ударит в колокол?', 'Ai sẽ thỉnh tiếng chuông đầu tiên trước mặt người thợ?', 'Who rings the bell for the first time as the bell maker watches?')
    elif n == 153:
        s['cast'][1]=171
        name(0,'Мак Кыу, глава порта','Mạc Cửu, người đứng đầu cảng','Mạc Cửu, port chief')
        name(1,'Мак Тхьен Ты, сын','Mạc Thiên Tứ, con trai','Mạc Thiên Tứ, son')
    elif n == 154:
        s['team'][2]=[0]
        set3('intro','Перенесёмся из Хатьена на север в начало 1740-х. Из-за восстаний солдат зовут на войну. Поэтесса Доан Тхи Дьем читает стихи Данг Чан Кона о жене, которая ждёт мужа с войны. Они написаны по-китайски. Вскоре и самой поэтессе придётся проститься с мужем. Нгуен Кьеу уезжает с посольством в Китай.',
             'Từ Hà Tiên, ta ra Đàng Ngoài vào đầu những năm 1740. Nhiều nơi nổi dậy, trai tráng phải ra trận. Nữ sĩ Đoàn Thị Điểm đọc khúc ngâm bằng chữ Hán của Đặng Trần Côn về người vợ chờ chồng đi lính. Chính bà cũng sắp phải xa chồng. Nguyễn Kiều sắp đi sứ sang Trung Quốc.',
             'From Hà Tiên we head north in the early 1740s. Uprisings send men to war. Poet Đoàn Thị Điểm reads Đặng Trần Côn’s poem in classical Chinese about a wife waiting for a soldier. Soon she too must say goodbye to her husband. Nguyễn Kiều is leaving on a diplomatic mission to China.')
        scene(2,'Наедине с переводом','Một mình diễn Nôm','Translating alone')
        prompt(2,'Кто в одиночестве подбирает вьетнамские слова для стихов?', 'Ai một mình tìm lời tiếng Việt cho khúc ngâm?', 'Who works alone to find Vietnamese words for the poem?')
    if n==137:
        for lang,text in zip(('ru','vi','en'),('Кто въедет вместе с полководцем в столицу?','Ai cùng vị tướng trở về kinh thành?','Who enters the capital with the general?')):
            s['copy'][lang]['prompts'][2]=text
    if n==142:
        s['copy']['ru']['prompts'][1]='Кто может пожаловать купцу почётную фамилию?'
