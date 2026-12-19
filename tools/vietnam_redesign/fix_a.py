"""First 39 episodes. Use episode order for review and stable keys for clips."""
def apply(n, s, captions, subs, directions):
    if not 1 <= n <= 39:
        return
    key, copy = s['key'], s['copy']
    def set3(field, ru, vi, en):
        for lang, value in zip(('ru', 'vi', 'en'), (ru, vi, en)):
            if value is None:
                continue
            if field[-1].isdigit():
                name, index = field[:-1], int(field[-1])
                if name == 'beat':
                    if captions is not None:
                        captions[key][lang][index] = value
                else:
                    copy[lang][name][index] = value
            else:
                copy[lang][field] = value

    if n == 1:
        set3('names2', 'Старший сын', 'Con trai cả', 'Eldest son')
        set3('goal', 'Раздели семью между морем и горами. Кто станет первым королём?', 'Chia các con thành hai đoàn lên núi và xuống biển. Ai sẽ làm vua đầu tiên?', 'Help the family split between the mountains and the sea. Who will be the first king?')
        set3('prompts2', 'Кто из сыновей станет королём, когда мать и отец разойдутся?', 'Khi cha và mẹ chia tay, người con nào sẽ lên ngôi?', 'Which son becomes king when his mother and father part?')
    elif n == 2:
        set3('goal','Помоги семье собраться на жатву и успеть к ужину.', 'Giúp cả nhà gặt lúa kịp về ăn cơm tối.', 'Help the family harvest the rice in time for supper.')
        set3('intro','Оставим на минуту королей из легенды. В долине реки созрел рис. Сын уже на поле, но один он не успеет срезать колосья до разлива. Мать ещё дома. Кто знает протоки и сможет отвезти её к сыну?', 'Tạm rời các vua Hùng trong truyền thuyết, ta xuống đồng bằng. Lúa chín rồi. Con trai đã ra đồng nhưng một mình cậu không thể gặt xong trước khi nước lên. Mẹ còn ở nhà. Ai thuộc đường lạch để chở mẹ ra đồng?', 'Leave the kings of legend for a moment. The rice is ripe in the valley. The son is in the field but cannot harvest it alone before the water rises. Mother is still at home. Who knows the channels well enough to take her to him?')
    elif n == 3:
        set3('scenes0','Король зовёт бедного принца', 'Vua gọi hoàng tử nghèo', 'The king summons the poor prince')
        set3('names2',None,'Vị thần trong mơ',None)
        set3('scenes2',None,'Bánh chưng và bánh giầy',None)
    elif n == 4:
        set3('names1','Мать Зёнга',None,'Gióng’s mother')
    elif n == 5:
        set3('prompts1',None,None,'Which two people decide to marry?')
        t=copy['en']
        t['fact']=t['fact'].replace('The confrontation at court','The imagined meeting with her father')
    elif n == 6:
        # The namesake inscription appears in the school version, not all tellings.
        set3('intro','Принцесса сама выбрала жизнь вдали от дворца. А вот Май Ан Тьем, по легенде, обидел приёмного отца, короля Хунг. Тот решил, что сын неблагодарен, и сослал его с семьёй на остров. Лодки у них нет. Однажды жена заметила на песке семена, которые обронила птица.', 'Tiên Dung tự chọn cuộc sống xa cung điện. Còn Mai An Tiêm, theo truyền thuyết, lại làm vua cha phật ý. Cho rằng con nuôi vô ơn, vua Hùng đày cả nhà chàng ra đảo. Họ không có thuyền. Một hôm, vợ chàng thấy mấy hạt lạ do chim đánh rơi trên cát.', 'The princess chose to leave the palace. In another legend the Hùng king thinks his adopted son Mai An Tiêm is ungrateful and banishes the whole family to an island. They have no boat. One morning his wife spots seeds a bird has dropped in the sand.')
        set3('fact','Из семян выросли арбузы. В одной из версий легенды Май Ан Тьем вырезал своё имя на кожуре и пустил плоды по волнам. Мимо острова ходили лодки. Когда арбуз попал во дворец, король прочитал имя сына и велел забрать семью домой.', 'Từ những hạt lạ mọc lên những dây dưa hấu. Một dị bản kể rằng An Tiêm khắc tên mình lên vỏ dưa rồi thả quả theo sóng. Thuyền bè vẫn qua lại ngoài khơi. Khi quả dưa về tới cung, vua đọc được tên con và cho đón cả nhà về.', 'The seeds grew into watermelons. In one version An Tiêm carved his name into the rind and set the fruit adrift. Boats passed by the island. When a melon reached the palace, the king read his son’s name and sent for the family.')
        for t in copy.values():
            ref='Tiếng Việt 2, tập 2, Kết nối tri thức với cuộc sống, tr. 92–93'
            if ref not in t['source']:
                t['source']+=' · '+ref
    elif n == 7:
        copy['ru']['fact']=copy['ru']['fact'].replace('Так жители долины', 'Говорят, с тех пор дух вод каждый год возвращается за невестой и каждый раз отступает. Так жители долины')
        copy['en']['fact']=copy['en']['fact'].replace('People along','In the tale, the water spirit returns for the bride every year and is driven back. People along')
    elif n == 8:
        set3('intro','Что мы знаем о долине Красной реки помимо легенд? Представь, что ты литейщик древней культуры Донгшон. Ты хочешь украсить барабан сценами из жизни соседей. Утром слышишь стук у дома, а к полудню спускаешься к реке. Что из увиденного попадёт на барабан?', 'Ngoài truyền thuyết, ta còn biết gì về cuộc sống bên sông Hồng? Hãy thử làm thợ đúc thời Đông Sơn. Anh muốn đưa cảnh sinh hoạt của dân làng lên trống đồng. Sáng anh nghe tiếng chày bên nhà, gần trưa mới xuống bến sông. Anh sẽ ghi lại những hình ảnh nào?', 'What can we learn about life along the Red River beyond the legends? Imagine you are a bronze worker of the Đông Sơn culture. You want to decorate a drum with scenes from village life. At dawn you hear pounding by a house. At noon you walk down to the river. What will you put on the drum?')
        set3('scenes3','Поднести барабан правителю','Dâng trống cho vua','Offer the drum to a ruler')
    elif n == 9:
        set3('intro','Пока на севере отливали барабаны, на побережье Центрального Вьетнама жили мастера культуры Сахюинь. Моряк ищет серьги с двумя головами зверей. Торговка обещает лично передать заказ мастеру. Моряк хочет получить серьги из её рук в присутствии мастера.', 'Trong khi miền Bắc có nghề đúc trống đồng, cư dân Sa Huỳnh sống dọc bờ biển miền Trung ngày nay. Một người đi biển muốn mua đôi khuyên tai hai đầu thú. Người bán hàng sẽ đích thân tới đặt thợ đá làm. Khách muốn nhận khuyên từ tay người bán trước mặt người thợ.', 'While people in the north cast bronze drums, Sa Huỳnh communities lived on the central coast. A sailor wants earrings carved with two animal heads. A trader promises to take the order to the stone carver in person. The sailor wants her to hand him the earrings with the carver there.')
        copy['ru']['fact']=copy['ru']['fact'].replace('и подвески с тремя выступами','и серьги с тремя выступами')
        s['team'][2]=[1,2,0]
        directions[key][2]='gift'
    elif n == 10:
        set3('scenes0','Смена правителя','Đổi ngôi vua','A new ruler')
        set3('scenes2','Бронзовые наконечники','Mũi tên đồng','Bronze arrowheads')
        set3('prompts2','Кому мастер покажет новые стрелы?', 'Cao Lỗ cho ai xem những mũi tên mới?', 'Who will the craftsman show the new arrows to?')
    elif n == 11:
        # The weapon test is staged in motion.special. Both actors must be there.
        set3('scenes2','Испытание арбалета на стене','Thử nỏ trên thành','Testing the crossbow on the wall')
    elif n == 12:
        set3('scenes1','Возвращение царевича','Chàng rể về nước','The prince returns home')
        set3('beat1','Чонг Тхюи подменил крючок и вернулся к отцу.', 'Trọng Thủy đánh tráo lẫy nỏ rồi về với cha.', 'Trọng Thủy switched the trigger and returned to his father.')
    elif n == 13:
        set3('intro','Вернёмся к началу истории Чьеу Да. Кто этот правитель из легенды об арбалете? Бывший полководец основал к северу от Аулака царство Намвьет. Посол империи Хань везёт ему царскую печать. Но спустя годы императрица Люй запретит продавать соседу железо. Чем ответит Чьеу Да?', 'Trở lại câu chuyện Triệu Đà. Người trong truyền thuyết nỏ thần ấy vốn là một viên tướng, đã lập nước Nam Việt ở phía bắc Âu Lạc. Sứ giả nhà Hán mang ấn phong vương đến. Nhưng nhiều năm sau, Lã Hậu cấm bán sắt cho Nam Việt. Triệu Đà sẽ làm gì?', 'Go back to the start of Triệu Đà’s story. The ruler in the crossbow legend was a general who founded Nam Việt north of Âu Lạc. An envoy from China’s Han empire brings him a royal seal. Years later Empress Lü will ban iron sales to his kingdom. How will he respond?')
    elif n == 14:
        set3('epilogue','Как Чьеу Да мог быть и царём, и императором?', 'Vì sao Triệu Đà vừa xưng vương vừa xưng đế?', 'How could Triệu Đà be both king and emperor?')
    elif n == 15:
        set3('names2','Чьеу Кьен Дык, старший сын','Triệu Kiến Đức, con cả','Triệu Kiến Đức, elder son')
        set3('names3','Лу Бодэ, полководец Хань','Tướng Lộ Bác Đức nhà Hán','Han general Lộ Bác Đức')
        set3('intro','Прошло больше полувека. При дворе теперь другие люди. В Намвьете правит юный потомок Чьеу Да. Его мать, королева Ку, готова передать управление страной империи Хань. Канцлер Люй Цзя ищет замену королю. У покойного царя остался старший сын Чьеу Кьен Дык.', 'Hơn nửa thế kỷ đã trôi qua. Triều đình Nam Việt đã đổi người. Một vị vua nhỏ tuổi thuộc dòng dõi Triệu Đà đang trị vì. Mẹ vua là Cù Thái hậu muốn sáp nhập đất nước vào nhà Hán. Tể tướng Lữ Gia muốn thay vua. Vua cha còn có một người con lớn là Triệu Kiến Đức.', 'More than half a century has passed. New faces fill the court. A young descendant of Triệu Đà rules Nam Việt. His mother, Queen Cù, wants to hand power to the Han court. Chancellor Lữ Gia wants a different king. The late king had an older son, Triệu Kiến Đức.')
    # 16 already explains the local chief and marks the report as a reconstruction.
    elif n == 17:
        set3('goal','Проследи путь сестёр от гибели мужа Чынг Чак до решающего боя.',None,None)
        set3('scenes1','Сёстры изгоняют наместника','Hai Bà Trưng đuổi thái thú','The sisters expel the governor')
        set3('scenes2','Ма Юань против новой королевы','Mã Viện đối đầu Trưng Vương','Mã Viện faces the new queen')
        set3('beat1','Наместник бежал. Чынг Чак стала королевой.', 'Thái thú bỏ chạy. Trưng Trắc lên ngôi.', 'The governor fled. Trưng Trắc became queen.')
    elif n == 18:
        set3('goal','Помоги писцу узнать местный обычай и сравнить его с законом Хань.', 'Giúp thư lại tìm hiểu lệ làng rồi đối chiếu với luật nhà Hán.', 'Help the clerk learn the local custom and compare it with Han law.')
        set3('intro','После поражения сестёр Чынг Ма Юань задержался в крае. В деревне спорят о границе полей. По местному обычаю прав один сосед, по закону Хань другой. Писцу поручили узнать обычай и привести в лагерь старейшину. Пусть тот сам объяснит полководцу, как судят в деревне.', 'Sau khi đánh bại Hai Bà Trưng, Mã Viện còn ở lại. Hai nhà tranh nhau bờ ruộng. Theo lệ làng thì nhà này đúng, theo luật Hán thì nhà kia đúng. Thư lại phải tìm hiểu lệ làng rồi mời già làng về trại để chính ông giải thích cách phân xử với vị tướng.', 'After defeating the Trưng sisters, Mã Viện stays in the region. Two neighbours dispute a field boundary. Local custom favours one, Han law the other. A clerk must learn the custom and bring the elder to camp so the general can hear the elder’s explanation in person.')
        set3('prompts2','Кого писец приведёт к полководцу для сверки?', 'Thư lại mời ai cùng đến gặp vị tướng để đối chiếu?', 'Who goes with the clerk to compare the two laws with the general?')
    elif n == 19:
        s['year']='105'
        s['team'][1]=[0,1]
        set3('scenes1','По мелкому рукаву','Qua nhánh sông cạn','Up the shallow channel')
        set3('prompts1','Кого лодочник повезёт вместе с грузом к покупателю?', 'Người lái đò chở ai cùng hàng hóa đến chỗ người mua?', 'Who travels with the boatman and the cargo to meet the buyer?')
        set3('beat1','Лодочник довёз торговца до деревни.', 'Người lái đò đưa lái buôn tới làng.', 'The boatman brought the merchant to the village.')
    elif n == 20:
        set3('prompts2','Кто осмотрит груз, который лодочник доставит в мастерскую?', 'Ai xem món đồ người chèo thuyền đưa đến xưởng?', 'Who inspects the object the boatman brings to the workshop?')
        set3('beat1','Лодочник доставил груз в мастерскую.', 'Người chèo thuyền đưa món đồ đến xưởng.', 'The boatman took the gold to the workshop.')
    elif n == 21:
        # Bảo tàng Lịch sử quốc gia, article 15754. Dates distinguish
        # appointment from submission. The gifts included ivory (ngà voi).
        set3('title','Наместник и учёные','Thái thú và các học giả','The governor and the scholars')
        set3('intro','Вернёмся на север. В 187 году, почти через полтора века после восстания сестёр Чынг, Ши Ньеп стал наместником в Люилау. Империя Хань слабеет. В город бегут от войны учёные. Проходит больше двадцати лет. Теперь правитель юга Китая Сунь Цюань требует подчинения. Как уберечь город?', 'Trở về miền Bắc. Năm 187, gần một thế kỷ rưỡi sau cuộc khởi nghĩa Hai Bà Trưng, Sĩ Nhiếp làm thái thú ở Luy Lâu. Nhà Hán suy yếu. Nhiều học giả đến đây lánh nạn. Hơn hai mươi năm sau, Tôn Quyền ở miền nam Trung Hoa đòi Sĩ Nhiếp thần phục. Làm sao giữ yên vùng đất này?', 'Back in the north in 187, nearly 150 years after the Trưng revolt, Sĩ Nhiếp became governor in Luy Lâu. Han power is fading. Scholars flee here to escape war. More than twenty years pass. Sun Quan, a ruler in southern China, now demands obedience. How can the governor keep the city safe?')
        set3('scenes1','Жемчуг и слоновая кость','Ngọc trai và ngà voi','Pearls and ivory')
        set3('scenes2','Кто сменит наместника?', 'Ai sẽ thay thái thú?', 'Who will succeed the governor?')
        set3('fact','В Люилау учили грамоте приезжие учёные и проповедовали буддийские монахи. В 210 году Ши Ньеп признал власть Сунь Цюаня, будущего основателя царства У. Он посылал ему жемчуг и слоновую кость. Когда в 226 году Ши Ньеп умер, его сын не подчинился новому наместнику. Семья потеряла власть.', 'Ở Luy Lâu, các học giả đến lánh nạn mở trường dạy chữ, các nhà sư giảng đạo. Năm 210, Sĩ Nhiếp thần phục Tôn Quyền, người sau này lập ra nước Ngô. Ông gửi cống cả ngọc trai lẫn ngà voi. Khi ông mất năm 226, con trai ông chống lệnh quan mới. Họ Sĩ mất quyền.', 'In Luy Lâu refugee scholars taught people to read and Buddhist monks preached. In 210 Sĩ Nhiếp accepted the authority of Sun Quan, the future founder of Wu. He sent him pearls and ivory. When Sĩ Nhiếp died in 226, his son defied the new governor and the family lost power.')
    elif n == 22:
        set3('intro','Вернёмся в начало правления Ши Ньепа, примерно в 192 год. На южной границе владений Хань, на побережье нынешнего Центрального Вьетнама, есть уезд Тыонглам. Местный вождь Кху Льен отказывается подчиняться начальнику уезда. Поддержат ли его соседи?', 'Trở lại khoảng năm 192, những năm đầu Sĩ Nhiếp làm thái thú. Ở rìa phía nam đất nhà Hán cai trị, ven biển miền Trung ngày nay, có huyện Tượng Lâm. Thủ lĩnh Khu Liên không chịu tuân lệnh huyện quan. Dân trong vùng có theo ông không?', 'Go back to around 192, early in Sĩ Nhiếp’s rule. On the southern edge of Han territory, on the coast of present-day central Vietnam, lies the district of Tượng Lâm. A local leader, Khu Liên, defies its governor. Will his neighbours join him?')
    elif n == 23:
        set3('intro','На юге жители Тыонглама добились свободы. Позже империя Хань распалась. К 248 году севером Вьетнама правит царство У, которое основал Сунь Цюань. В Кыутяне Чьеу Куок Дат собирает людей для восстания. По преданию, он хочет выдать сестру Чьеу Тхи Чинь замуж. У неё другие планы.', 'Tượng Lâm ở phía nam đã giành quyền tự chủ. Sau đó nhà Hán sụp đổ. Đến năm 248, miền Bắc nước ta nằm dưới quyền nước Ngô do Tôn Quyền lập ra. Ở Cửu Chân, Triệu Quốc Đạt tập hợp nghĩa quân. Chuyện kể rằng ông muốn em gái Triệu Thị Trinh lấy chồng. Nhưng nàng có dự định riêng.', 'Tượng Lâm in the south won its freedom. Later the Han empire fell apart. By 248 the kingdom of Wu, founded by Sun Quan, rules northern Vietnam. In Cửu Chân, Triệu Quốc Đạt is raising a rebel force. Legend says he wants his sister Triệu Thị Trinh to marry. She has other plans.')
        set3('names0',None,'Triệu Thị Trinh',None)
        set3('beat1','Брат и сестра подняли восстание. После гибели брата отряд возглавила сестра.', 'Hai anh em khởi nghĩa. Khi anh mất, người em lên chỉ huy.', 'The siblings rose in revolt. When her brother died, she took command.')
        set3('epilogue','Как запомнили молодую военачальницу?',None,None)
    elif n == 24:
        set3('intro','Через полтора века после восстания Ба Чьеу перенесёмся на побережье Чампы. Правитель хочет построить храм бога Шивы. Он просит жреца показать ему путь по реке в священную долину. В горах жреца ждёт зодчий. Когда храм будет готов, все трое соберутся на праздник.', 'Khoảng một thế kỷ rưỡi sau cuộc khởi nghĩa Bà Triệu, ta trở lại miền duyên hải Chăm Pa. Nhà vua muốn dựng đền thờ thần Shiva. Vua nhờ vị tư tế dẫn mình theo đường sông tới thung lũng thiêng. Trên núi có người thợ cả đợi vị tư tế. Khi đền xây xong, cả ba sẽ cùng dự lễ.', 'A century and a half after Lady Triệu’s revolt, we return to the coast of Champa. A ruler wants to build a temple to Shiva. He asks a priest to show him the river route to a sacred valley. A builder waits in the hills for the priest. All three will gather to dedicate the finished temple.')
        set3('scenes1','Осмотр места для храма','Xem đất dựng đền','Inspecting the temple site')
    elif n == 25:
        # Institute of Hán-Nôm Studies, article 506272 on Lý Bí and Tiêu Tư.
        set3('intro','А что за это время изменилось на севере? В Китае сменилось несколько династий. К 542 году на севере Вьетнама правит династия Лян. Бывший чиновник Ли Би возмущён поборами наместника Тьеу Ты. Он зовёт на тайный совет учёного Тинь Тхьеу. Вдвоём они ждут того, кто приведёт воинов.', 'Trong lúc ấy, miền Bắc ra sao? Ở Trung Hoa đã thay mấy triều đại. Đến năm 542, nhà Lương cai trị miền Bắc nước ta. Lý Bí từng làm quan, nay bất bình trước sự tham lam của Thứ sử Tiêu Tư. Ông mời Tinh Thiều đến bàn việc kín. Hai người cùng đợi một thủ lĩnh có thể đem quân tới.', 'What has changed in the north? Several dynasties have come and gone in China. By 542 the Liang dynasty rules northern Vietnam. A former official, Lý Bí, resents Governor Tiêu Tư’s demands for money. He invites the scholar Tinh Thiều to a secret meeting. Together they wait for a chief who can bring armed followers.')
        set3('names2',None,'Hào trưởng Triệu Túc',None)
    elif n == 26:
        set3('names1','Полководец Фам Ту','Tướng Phạm Tu','General Phạm Tu')
        set3('intro','543 год. Ли Би сдерживает войска Лян на севере. В его штаб спешит гонец с юга. Помнишь, как жители Тыонглама вышли из-под власти Хань? Теперь войско их царства Ламап перешло в наступление. Если Ли Би уйдёт на юг, кто встретит следующий удар Лян?', 'Năm 543, Lý Bí đang lo đối phó với quân Lương ở phía bắc. Một người đưa tin từ phía nam hối hả về trại. Còn nhớ dân Tượng Lâm từng thoát khỏi ách nhà Hán không? Nay quân nước Lâm Ấp từ vùng ấy đang tiến đánh. Nếu Lý Bí vào nam, ai sẽ chặn quân Lương?', 'It is 543. Lý Bí is holding off Liang troops in the north. A messenger hurries in from the south. Remember how Tượng Lâm broke free of Han rule? An army from the kingdom that arose there, Lâm Ấp, is on the march. If Lý Bí heads south, who will face the next Liang attack?')
    elif n == 27:
        set3('names2','Чьеу Куанг Фук, сын вождя','Triệu Quang Phục, con Triệu Túc','Triệu Quang Phục, chief’s son')
        set3('names3','Чэнь Басянь, полководец Лян','Trần Bá Tiên, tướng Lương','Liang general Trần Bá Tiên')
        set3('intro','В 544 году после побед на обоих рубежах Ли Би и Тинь Тхьеу готовятся объявить о рождении новой страны. Но династия Лян собирает армию. На стороне Ли Би теперь сражается и сын вождя Чьеу Тука. Кто продолжит борьбу, если Ли Би проиграет?', 'Năm 544, sau những trận thắng ở cả hai phía bắc và nam, Lý Bí cùng Tinh Thiều chuẩn bị lập nước. Nhưng nhà Lương lại đang tập hợp quân. Con trai của hào trưởng Triệu Túc cũng đang chiến đấu bên Lý Bí. Nếu Lý Bí thất bại, ai sẽ tiếp tục chiến đấu?', 'In 544, after victories on both fronts, Lý Bí and Tinh Thiều prepare to found a country. The Liang dynasty is raising another army. Chief Triệu Túc’s son now fights alongside Lý Bí. If Lý Bí loses, who will carry on the fight?')
        set3('scenes1','Поражение у озера Дьен Чьет',None,'Defeat at Lake Điển Triệt')
        set3('scenes2','Передача командования','Trao binh quyền','Handing over command')
        set3('beat1','546 год. Лагерь у озера пал.', 'Năm 546, trại bên hồ thất thủ.', 'In 546 the lakeside camp fell.')
    # 28 keeps the guide in both scenes. The second trip depends on his knowledge.
    elif n == 29:
        # The bride’s father anchors both neighbouring panels for the engine.
        set3('intro','Ли Би уже умер. Чьеу Куанг Фуку удалось оттеснить войска Лян, но теперь за власть в Вансуане с ним спорит родич Ли Би по имени Ли Фат Ты. Они готовы поделить земли. Чьеу Куанг Фук сам устроит свадьбу своей дочери с сыном соперника. Надолго ли хватит такого мира?', 'Lý Bí đã mất. Triệu Quang Phục đẩy lùi được quân Lương, nhưng nay Lý Phật Tử, người cùng họ với Lý Bí, cũng muốn cai quản Vạn Xuân. Hai bên định chia đất. Chính Triệu Quang Phục sẽ đứng ra tổ chức lễ cưới cho con gái mình và con trai đối thủ. Hòa khí sẽ giữ được bao lâu?', 'Lý Bí has died. Triệu Quang Phục has driven back the Liang troops, but a relative of Lý Bí named Lý Phật Tử also wants to rule Vạn Xuân. They plan to divide the land. Triệu Quang Phục will host the wedding of his daughter to his rival’s son. How long can that peace last?')
    elif n == 31:
        set3('scenes0','Дорога в Тонгбинь','Đường tới Tống Bình','Road to Tống Bình')
    elif n == 32:
        set3('scenes1','Союз с Чампой','Liên minh với Chăm Pa','Alliance with Champa')
        set3('scenes2','Подходит армия Тан','Quân Đường kéo đến','The Tang army approaches')
        set3('names1','Наместник Куанг Шо Кхать',None,'Governor Quang Sở Khách')
        set3('names2',None,'Sứ giả Chăm Pa',None)
    elif n == 33:
        set3('names2','Наместник Гао Чжэнпин','Đô hộ Cao Chính Bình','Governor Cao Chính Bình')
        set3('scenes3',None,'Nhường quyền cho em trai',None)
        set3('scenes2','Память об отце','Tưởng nhớ cha','Honouring a father')
        set3('intro','К концу VIII века наместник Тан правит из Тонгбиня, на месте нынешнего Ханоя. На этот раз против него выступает Фунг Хынг, вождь из деревни Дыонглам. Вместе с братом Фунг Хаем он собирает людей для похода. А как почтит память вождя его сын Фунг Ан?', 'Cuối thế kỷ VIII, quan đô hộ nhà Đường cai quản vùng này từ thành Tống Bình, nay thuộc Hà Nội. Phùng Hưng, hào trưởng đất Đường Lâm, cùng em là Phùng Hải chiêu mộ nghĩa quân để đánh thành. Sau này con trai Phùng Hưng là Phùng An sẽ làm gì để tưởng nhớ cha?', 'Late in the eighth century a Tang governor rules from Tống Bình, in present-day Hanoi. A village chief from Đường Lâm, Phùng Hưng, and his brother Phùng Hải rally their neighbours to march on the city. How will Phùng Hưng’s son Phùng An honour his father after his death?')
    elif n == 34:
        set3('intro','819 год. Прошло почти тридцать лет с тех пор, как Фунг Ан признал власть Тан. Наместник Ли Тыонг Ко отправляет местного военачальника Зыонг Тханя в поход. Солдаты недовольны наместником. Куда теперь поведёт их командир?',None,'It is 819. Nearly thirty years have passed since Phùng An accepted Tang rule. Governor Lý Tượng Cổ sends a local commander, Dương Thanh, on campaign. The soldiers resent the governor. Where will their commander lead them?')
    elif n == 35:
        set3('intro','Через сорок с лишним лет опасность пришла с гор на северо-западе. Войска царства Наньчжао движутся к Тонгбиню. Полководец Тан Цай Си обороняет город. Гонец должен предупредить его и остаться до конца осады. Только тогда он отвезёт чиновникам весть о судьбе города.', 'Hơn bốn mươi năm sau, hiểm họa đến từ vùng núi phía tây bắc. Quân Nam Chiếu đang tiến về Tống Bình. Tướng nhà Đường là Sái Tập giữ thành. Một người đưa tin phải báo động rồi ở lại cho đến hết cuộc vây thành. Sau đó anh mới đi báo kết quả cho các quan.', 'More than forty years later danger comes from the northwestern mountains. An army from Nanzhao advances on Tống Bình. The Tang commander Cai Xi defends the city. A messenger must warn him and stay until the siege ends. Only then can he take the news to the officials.')
        set3('prompts2','Кому у границы гонец расскажет о падении Тонгбиня?',None,None)
    elif n == 36:
        set3('title',None,'Vòng thành bảo vệ Tống Bình',None)
        set3('epilogue','Как позже называли укреплённый город?', 'Sau này thành được biết đến với tên gì?', 'What name did the fortified city later become known by?')
    elif n == 37:
        # Lịch sử tỉnh Hải Dương, vol. II pp. 26–29, distinguishes the
        # takeover of 905 from additional honours granted in 906.
        set3('title','Власть в руках местной семьи','Quyền về tay họ Khúc','A local family takes charge')
        set3('goal','Помоги местному вождю добиться признания императора.', 'Giúp hào trưởng địa phương được triều đình công nhận.', 'Help a local chief win recognition from the emperor.')
        set3('intro','905 год. С укрепления Дайла прошло почти сорок лет. Империя Тан слабеет. В городе ждут приказа о судьбе наместника. Местный вождь Кхук Тхыа Зу хочет сам управлять краем. Согласится ли император признать его власть? Кто продолжит дело вождя?', 'Năm 905, gần bốn mươi năm sau khi Cao Biền đắp thành Đại La, nhà Đường suy yếu. Trong thành, người ta chờ lệnh triều đình về số phận vị tiết độ sứ. Hào trưởng Khúc Thừa Dụ muốn tự cai quản xứ sở. Triều đình có công nhận ông không? Ai sẽ nối nghiệp ông?', 'In 905, nearly forty years after Gao Pian strengthened Đại La, Tang power is fading. The city awaits word of its governor’s fate. A local chief, Khúc Thừa Dụ, wants to govern the region himself. Will the emperor recognise him? Who will carry on his work?')
        set3('names2','Наместник Дугу Сунь','Tiết độ sứ Độc Cô Tổn','Governor Độc Cô Tổn')
        set3('scenes0','Ссылка наместника','Tiết độ sứ bị đày','The governor’s exile')
        set3('scenes1','Признание при дворе Тан','Triều Đường công nhận','Recognition from the Tang court')
        set3('scenes2','От отца к сыну','Cha truyền con nối','From father to son')
        set3('beat1','Двор признал власть вождя.', 'Triều đình công nhận họ Khúc.', 'The court recognised the chief’s authority.')
        set3('prompts2','Кто сменит Кхук Тхыа Зу во главе края?', 'Ai sẽ nối nghiệp Khúc Thừa Dụ?', 'Who will succeed Khúc Thừa Dụ?')
        set3('fact','Двор отправил наместника в ссылку. В 905 году Кхук Тхыа Зу занял Дайла и сам стал управлять краем. В 906 году двор Тан признал его власть. Теперь местный вождь мог править от имени императора. В 907 году Кхук Тхыа Зу умер. Власть перешла к его сыну Кхук Хао. В том же году пала династия Тан.', 'Triều đình đày vị tiết độ sứ đi xa. Năm 905, Khúc Thừa Dụ chiếm thành Đại La, tự xưng tiết độ sứ. Năm 906, triều Đường công nhận quyền cai quản của ông. Ông có thể tự chủ dưới danh nghĩa nhà Đường. Năm 907, ông mất, con trai là Khúc Hạo nối nghiệp. Cũng năm ấy, nhà Đường sụp đổ.', 'The court exiled its governor. In 905 Khúc Thừa Dụ took Đại La and began to govern. In 906 the Tang court recognised his authority. The chief could now run the region in the emperor’s name. When he died in 907 his son Khúc Hạo succeeded him. That same year the Tang dynasty fell.')
        directions[key][2]='-give'
    elif n == 38:
        set3('fact','При Кхук Хао размер земельного налога зависел от того, сколько земли семья получила в пользование. Для этого чиновникам нужно было знать, кто где живёт и что обрабатывает. В деревнях вели списки жителей. Встречу земледельца с писцом мы придумали.', 'Dưới thời Khúc Hạo, thuế ruộng tính theo phần ruộng mỗi nhà được chia để canh tác. Quan lại phải biết từng nhà ở đâu và cày bao nhiêu ruộng. Ở làng, người ta lập sổ ghi tên dân. Cuộc gặp giữa thư lại và người làm ruộng là hư cấu.', 'Under Khúc Hạo land tax depended on how much land a family was allotted to farm. Officials needed to know where families lived and how much they cultivated. Villages kept lists of residents. We imagined the clerk’s visit to the farmer.')
    elif n == 39:
        set3('intro','После смерти Кхук Хао власть перешла к его сыну Кхук Тхыа Ми. На землях бывшей империи Тан теперь несколько правителей. Издалека едет посланец Поздней Лян с грамотой. Сам Кхук Тхыа Ми останется в Дайла. А посланцу ещё предстоит объясниться с ближайшим соседом, правителем Южной Хань.', 'Khúc Hạo mất, con là Khúc Thừa Mỹ lên thay. Trên đất cũ của nhà Đường nay có nhiều vua. Sứ giả Hậu Lương từ xa mang sắc phong tới. Khúc Thừa Mỹ sẽ ở lại Đại La. Còn sứ giả phải đi báo tin cho vị vua láng giềng của nước Nam Hán.', 'Khúc Hạo has died and his son Khúc Thừa Mỹ succeeds him. Several rulers now hold parts of the old Tang empire. An envoy from distant Later Liang is bringing a letter of appointment. Khúc Thừa Mỹ will stay in Đại La. The envoy must then explain the decision to the neighbouring ruler of Southern Han.')
    if n==20:
        set3('intro','У Окео в дельте Меконга морские пути встречаются с речными. Купец привёз золотой портрет чужеземного правителя. На палубе его ждёт посредник, у канала — лодочник. Как доставить портрет мастеру, если купец остаётся на корабле?', 'Ở Óc Eo thuộc đồng bằng sông Cửu Long, đường biển gặp đường sông. Một thương nhân mang theo món đồ vàng có hình vị vua lạ. Người môi giới đợi trên tàu, người chèo thuyền đợi bên kênh. Làm sao đưa món đồ đến xưởng nếu thương nhân không lên bờ?', 'Sea routes meet river channels at Óc Eo in the Mekong delta. A merchant brings a gold portrait of a foreign ruler. A broker waits on deck and a boatman by the canal. How can the portrait reach the workshop if the merchant stays aboard?')
    if n==23:
        set3('beat1','Брат погиб. Сестра возглавила отряд.', 'Anh mất, em gái lên chỉ huy.', 'Her brother died. She took command.')
