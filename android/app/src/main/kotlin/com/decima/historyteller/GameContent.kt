package com.decima.historyteller

import android.content.res.AssetManager
import kotlinx.serialization.json.*
import teller.engine.*
import java.util.Locale

/** Локализация: каталог i18n/<lang>.json в assets. Порт iOS L10n. */
object L10n {
    val available = listOf("ru", "en", "es", "de", "fr", "it", "pt", "pl", "nl", "vi")
    private var base: Map<String, String> = emptyMap()
    /** Английский слой между выбранным языком и русской базой: непереведённый ключ читается
     *  по-английски, а не кириллицей (каталог перевода может отставать от контента). */
    private var fallback: Map<String, String> = emptyMap()
    private var table: Map<String, String> = emptyMap()
    var lang: String = "ru"; private set
    private var assets: AssetManager? = null

    fun load(assets: AssetManager, override: String?) {
        this.assets = assets
        base = read("ru")
        lang = resolve(override)
        table = if (lang == "ru") base else read(lang)
        fallback = if (lang == "en" || lang == "ru") emptyMap() else read("en")
    }

    internal fun resolve(override: String?): String {
        if (!override.isNullOrEmpty() && override in available) return override
        val dev = Locale.getDefault().language.lowercase()
        return if (dev in available) dev else "en"
    }

    /**
     * Строки, которые нужны ДО того, как каталог скачан (первый запуск), И новые UI-ключи,
     * добавленные вместе с кодом: облачный каталог публикуется отдельно, и до публикации такой
     * ключ показывался игроку голым. Правило: добавил ключ в код — продублируй его здесь.
     */
    private val builtin: Map<String, Map<String, String>> = mapOf(
        "ui.resume" to mapOf("ru" to "Продолжить", "en" to "Continue", "vi" to "Tiếp tục", "de" to "Weiter", "es" to "Continuar", "fr" to "Continuer", "it" to "Continua", "nl" to "Verder", "pl" to "Kontynuuj", "pt" to "Continuar"),
        "ui.chapters" to mapOf("ru" to "Главы", "en" to "Chapters", "vi" to "Các chương", "de" to "Kapitel", "es" to "Capítulos", "fr" to "Chapitres", "it" to "Capitoli", "nl" to "Hoofdstukken", "pl" to "Rozdziały", "pt" to "Capítulos"),
        "ui.terms" to mapOf(
            "ru" to "Условия использования",
            "en" to "Terms of Use",
            "es" to "Términos de uso",
            "de" to "Nutzungsbedingungen",
            "fr" to "Conditions d'utilisation",
            "it" to "Termini d'uso",
            "pt" to "Termos de uso",
            "pl" to "Warunki korzystania",
            "nl" to "Gebruiksvoorwaarden",
        ),
        "ui.privacy" to mapOf(
            "ru" to "Политика конфиденциальности",
            "en" to "Privacy Policy",
            "es" to "Política de privacidad",
            "de" to "Datenschutzerklärung",
            "fr" to "Politique de confidentialité",
            "it" to "Informativa sulla privacy",
            "pt" to "Política de Privacidade",
            "pl" to "Polityka prywatności",
            "nl" to "Privacybeleid",
        ),
        "ui.swap_hint" to mapOf(
            "ru" to "Зажми кадр и перетащи на другой — кадры можно менять местами",
            "en" to "Press and hold a panel, then drag it onto another — panels swap places",
            "es" to "Mantén pulsado un panel y arrástralo sobre otro: los paneles se intercambian",
            "de" to "Halte ein Panel gedrückt und zieh es auf ein anderes – Panels tauschen die Plätze",
            "fr" to "Maintiens un cadre appuyé et fais-le glisser sur un autre — les cadres s'échangent",
            "it" to "Tieni premuto un riquadro e trascinalo su un altro: i riquadri si scambiano",
            "pt" to "Segure um quadro e arraste-o sobre outro — os quadros trocam de lugar",
            "pl" to "Przytrzymaj kadr i przeciągnij go na inny — kadry zamienią się miejscami",
            "nl" to "Houd een kader ingedrukt en sleep het op een ander — kaders wisselen van plaats",
        ),
        "ui.wrong_unused" to mapOf(
            "ru" to "Такой сцены в этой истории нет",
            "en" to "This scene isn't part of the story",
            "es" to "Esta escena no forma parte de la historia",
            "de" to "Diese Szene gehört nicht zur Geschichte",
            "fr" to "Cette scène ne fait pas partie de l'histoire",
            "it" to "Questa scena non fa parte della storia",
            "pt" to "Esta cena não faz parte da história",
            "pl" to "Tej sceny nie ma w tej historii",
            "nl" to "Deze scène hoort niet bij het verhaal",
        ),
        "ui.downloading_content" to mapOf(
            "ru" to "Загрузка контента…", "en" to "Downloading content…", "es" to "Descargando contenido…",
            "de" to "Inhalte werden geladen…", "fr" to "Téléchargement du contenu…",
            "it" to "Download dei contenuti…", "pt" to "Baixando conteúdo…",
            "pl" to "Pobieranie zawartości…", "nl" to "Inhoud downloaden…",
        ),
        "ui.downloading_level" to mapOf(
            "ru" to "Загрузка эпизода…", "en" to "Loading episode…", "es" to "Cargando episodio…",
            "de" to "Episode wird geladen…", "fr" to "Chargement de l'épisode…",
            "it" to "Caricamento dell'episodio…", "pt" to "Carregando episódio…",
            "pl" to "Wczytywanie epizodu…", "nl" to "Aflevering laden…",
        ),
        "ui.privacy_choices" to mapOf(
            "ru" to "Конфиденциальность", "en" to "Privacy choices", "es" to "Opciones de privacidad",
            "de" to "Datenschutzoptionen", "fr" to "Choix de confidentialité",
            "it" to "Scelte sulla privacy", "pt" to "Opções de privacidade",
            "pl" to "Ustawienia prywatności", "nl" to "Privacykeuzes",
        ),
        "ui.ad_cooldown" to mapOf(
            "ru" to "Следующий ролик через %d с",
            "en" to "Next video in %ds",
            "es" to "Próximo vídeo en %d s",
            "de" to "Nächstes Video in %d s",
            "fr" to "Prochaine vidéo dans %d s",
            "it" to "Prossimo video tra %d s",
            "pt" to "Próximo vídeo em %d s",
            "pl" to "Następny film za %d s",
            "nl" to "Volgende video over %d s",
        ),
        "ui.load_fail" to mapOf(
            "ru" to "Не удалось загрузить контент", "en" to "Failed to load content",
            "es" to "No se pudo cargar el contenido", "de" to "Inhalte konnten nicht geladen werden",
            "fr" to "Échec du chargement du contenu", "it" to "Impossibile caricare i contenuti",
            "pt" to "Falha ao carregar o conteúdo", "pl" to "Nie udało się pobrać zawartości",
            "nl" to "Laden van inhoud mislukt",
        ),
        // Рядом с «Повторить» на экране первого запуска: там каталог ещё не скачан, и без
        // дубля игрок видел голый ключ `ui.cancel`.
        "ui.cancel" to mapOf(
            "ru" to "Отмена", "en" to "Cancel", "es" to "Cancelar", "de" to "Abbrechen",
            "fr" to "Annuler", "it" to "Annulla", "pt" to "Cancelar",
            "pl" to "Anuluj", "nl" to "Annuleren",
        ),
        "ui.retry" to mapOf(
            "ru" to "Повторить", "en" to "Retry", "es" to "Reintentar", "de" to "Erneut versuchen",
            "fr" to "Réessayer", "it" to "Riprova", "pt" to "Tentar novamente",
            "pl" to "Ponów", "nl" to "Opnieuw",
        ),
        "ui.push.chapter" to mapOf(
            "ru" to "«%s»: пройдено %d из %d. Дальше — «%s»",
            "en" to "“%s”: %d of %d done. Next up: “%s”",
            "es" to "«%s»: %d de %d completados. Sigue: «%s»",
            "de" to "„%s“: %d von %d geschafft. Weiter mit: „%s“",
            "fr" to "« %s » : %d sur %d terminés. À suivre : « %s »",
            "it" to "«%s»: %d su %d completati. Prossimo: «%s»",
            "pt" to "“%s”: %d de %d concluídos. A seguir: “%s”",
            "pl" to "„%s”: ukończono %d z %d. Dalej: „%s”",
            "nl" to "‘%s’: %d van %d voltooid. Hierna: ‘%s’",
            "vi" to "“%s”: đã xong %d trên %d tập. Tiếp theo: “%s”",
        ),
        "ui.push.owned" to mapOf(
            "ru" to "Твоя глава «%s» ждёт: пройдено %d из %d. Дальше — «%s»",
            "en" to "Your chapter “%s” is waiting: %d of %d done. Next up: “%s”",
            "es" to "Tu capítulo «%s» te espera: %d de %d completados. Sigue: «%s»",
            "de" to "Dein Kapitel „%s“ wartet: %d von %d geschafft. Weiter mit: „%s“",
            "fr" to "Ton chapitre « %s » t'attend : %d sur %d terminés. À suivre : « %s »",
            "it" to "Il tuo capitolo «%s» ti aspetta: %d su %d completati. Prossimo: «%s»",
            "pt" to "Seu capítulo “%s” está esperando: %d de %d concluídos. A seguir: “%s”",
            "pl" to "Twój rozdział „%s” czeka: ukończono %d z %d. Dalej: „%s”",
            "nl" to "Je hoofdstuk ‘%s’ wacht: %d van %d voltooid. Hierna: ‘%s’",
            "vi" to "Chương “%s” của bạn đang chờ: đã xong %d trên %d tập. Tiếp theo: “%s”",
        ),
        "ui.push.back" to mapOf(
            "ru" to "Один эпизод — пара минут. Продолжим? «%s»",
            "en" to "One episode takes a couple of minutes. Shall we continue? “%s”",
            "es" to "Un episodio son un par de minutos. ¿Seguimos? «%s»",
            "de" to "Eine Episode dauert nur ein paar Minuten. Weiter geht's? „%s“",
            "fr" to "Un épisode, c'est deux minutes. On continue ? « %s »",
            "it" to "Un episodio dura un paio di minuti. Continuiamo? «%s»",
            "pt" to "Um episódio leva só uns minutos. Vamos continuar? “%s”",
            "pl" to "Jeden epizod to parę minut. Gramy dalej? „%s”",
            "nl" to "Eén aflevering duurt een paar minuten. Verder spelen? ‘%s’",
            "vi" to "Mỗi tập chỉ mất vài phút. Chơi tiếp nhé? “%s”",
        ),
        "ui.push.month" to mapOf(
            "ru" to "Давно не виделись! «%s» всё ещё ждёт — и подарок тоже 🎁",
            "en" to "Long time no see! “%s” is still waiting — and so is your gift 🎁",
            "es" to "¡Cuánto tiempo! «%s» sigue esperando, y tu regalo también 🎁",
            "de" to "Lange nicht gesehen! „%s“ wartet noch — und dein Geschenk auch 🎁",
            "fr" to "Ça faisait longtemps ! « %s » t'attend toujours — ton cadeau aussi 🎁",
            "it" to "Quanto tempo! «%s» ti aspetta ancora, e anche il tuo regalo 🎁",
            "pt" to "Quanto tempo! “%s” ainda está esperando — e seu presente também 🎁",
            "pl" to "Dawno cię nie było! „%s” wciąż czeka — i prezent też 🎁",
            "nl" to "Lang niet gezien! ‘%s’ wacht nog steeds — en je cadeau ook 🎁",
            "vi" to "Lâu rồi không gặp! “%s” vẫn đang chờ — và cả quà của bạn nữa 🎁",
        ),
        "ui.push.miss" to mapOf(
            "ru" to "Мы скучаем! «%s» ждёт продолжения",
            "en" to "We miss you! “%s” is waiting to be continued",
            "es" to "¡Te echamos de menos! «%s» espera su continuación",
            "de" to "Wir vermissen dich! „%s“ wartet auf die Fortsetzung",
            "fr" to "Tu nous manques ! « %s » attend la suite",
            "it" to "Ci manchi! «%s» aspetta il seguito",
            "pt" to "Sentimos sua falta! “%s” espera a continuação",
            "pl" to "Tęsknimy! „%s” czeka na ciąg dalszy",
            "nl" to "We missen je! ‘%s’ wacht op het vervolg",
            "vi" to "Chúng tôi nhớ bạn! “%s” đang chờ bạn chơi tiếp",
        ),
        "ui.push.cliff" to mapOf(
            "ru" to "Чем всё закончилось? «%s» — узнай за пару минут",
            "en" to "How did it end? “%s” — find out in a couple of minutes",
            "es" to "¿Cómo terminó todo? «%s»: descúbrelo en un par de minutos",
            "de" to "Wie ging es aus? „%s“ — finde es in ein paar Minuten heraus",
            "fr" to "Comment tout s'est terminé ? « %s » — découvre-le en deux minutes",
            "it" to "Com'è andata a finire? «%s»: scoprilo in un paio di minuti",
            "pt" to "Como tudo terminou? “%s” — descubra em poucos minutos",
            "pl" to "Jak to się skończyło? „%s” — sprawdź w parę minut",
            "nl" to "Hoe liep het af? ‘%s’ — ontdek het in een paar minuten",
            "vi" to "Mọi chuyện kết thúc ra sao? “%s” — khám phá chỉ trong vài phút",
        ),
        "ui.push.noon" to mapOf(
            "ru" to "Пара минут на историю? «%s» ждёт",
            "en" to "Got a couple of minutes for history? “%s” is waiting",
            "es" to "¿Un par de minutos para la historia? «%s» te espera",
            "de" to "Ein paar Minuten für Geschichte? „%s“ wartet",
            "fr" to "Deux minutes pour l'histoire ? « %s » t'attend",
            "it" to "Un paio di minuti per la storia? «%s» ti aspetta",
            "pt" to "Uns minutinhos para a história? “%s” está esperando",
            "pl" to "Parę minut na historię? „%s” czeka",
            "nl" to "Een paar minuten voor geschiedenis? ‘%s’ wacht",
            "vi" to "Dành vài phút cho lịch sử nhé? “%s” đang chờ",
        ),
    )

    fun s(key: String): String =
        table[key] ?: fallback[key] ?: base[key] ?: builtin[key]?.get(lang) ?: builtin[key]?.get("en") ?: key
    fun s(key: String, vararg args: Any): String = String.format(s(key), *args)
    /** Тот же английский слой, что и в s(): непереведённый уровень читается по-английски. */
    fun opt(key: String): String? = table[key] ?: fallback[key]
    fun ruBase(key: String): String? = base[key]

    /**
     * Все ключи базы с данным префиксом. Нужно, чтобы не держать списки ключей в коде:
     * новая глава приносит свои `act.<epoch>.N` вместе с каталогом и подхватывается сама.
     */
    fun keys(prefix: String): List<String> = base.keys.filter { it.startsWith(prefix) }.sorted()

    @OptIn(kotlinx.serialization.ExperimentalSerializationApi::class)
    private fun read(code: String): Map<String, String> = try {
        val input = ContentSync.fileFor("content/i18n/$code.json")?.inputStream()
            ?: assets!!.open("i18n/$code.json")
        val entries = input.use { Json.decodeFromStream<Map<String, String>>(it) }
        entries.mapValues { it.value.replace("%@", "%s") }
    } catch (e: Exception) { emptyMap() }
}

/** Загрузка контента из assets + локализация на загрузке (порт RomeContent). */
object GameContent {
    lateinit var db: ContentDb
        private set
    var levels: List<LevelDef> = emptyList()
        private set

    // A standalone onboarding puzzle belongs to core, never to the chapter map or progress.
    var demo: LevelDef? = null
        private set

    @OptIn(kotlinx.serialization.ExperimentalSerializationApi::class)
    private fun <T> readArray(assets: AssetManager, name: String, parse: (JsonObject) -> T): List<T> {
        val path = "content/$name.json"
        val input = ContentSync.fileFor(path)?.inputStream() ?: assets.open(path)
        return input.use { Json.decodeToSequence<JsonObject>(it).map(parse).toList() }
    }

    private var loadedManifest: ContentManifest? = null
    private var loadedLanguage: String? = null

    fun load(assets: AssetManager, langOverride: String?) {
        val current = ContentSync.manifest
        // Opening a new map only adds levels. Do not parse the complete rulebook or
        // all language tables again for every map, or keep a JSON tree for every rule.
        if (current == null || current !== loadedManifest || loadedLanguage != L10n.resolve(langOverride)) {
            L10n.load(assets, langOverride)
            db = ContentDb(
                readArray(assets, "characters", Parse::character).associateByTo(mutableMapOf()) { it.id },
                readArray(assets, "scenes", Parse::scene).associateByTo(mutableMapOf()) { it.id },
                readArray(assets, "rules", Parse::rule).sortedByDescending { it.priority }
            )
            loadedManifest = current
            loadedLanguage = L10n.lang
        }

        fun read(logical: String) =
            ContentSync.text(logical) ?: assets.open(logical).bufferedReader().use { it.readText() }

        // Состав уровней задаёт манифест — иначе добавленный в облаке уровень не появился бы,
        // а выключенный продолжал бы показываться. Без манифеста работаем на вшитом наборе.
        val ids = ContentSync.levelIds()
        val loaded = if (ids != null) {
            ids.mapNotNull { id -> ContentSync.text("content/levels/$id.json")?.let { ContentDb.loadLevel(it) } }
        } else {
            val files = assets.list("content/levels")?.filter { it.endsWith(".json") } ?: emptyList()
            files.map { ContentDb.loadLevel(read("content/levels/$it")) }.filter { it.id != "rivals" }
        }
        val demoId = ContentSync.demoLevelId()
        val standalone = demoId?.takeIf { ids != null && it !in ids && !ContentSync.isLevelDisabled(it) }
            ?.let { ContentSync.text("content/levels/$it.json") }?.let { ContentDb.loadLevel(it) }
        val localized = localize(if (standalone == null) loaded else loaded + standalone)
        demo = localized.firstOrNull { it.id == demoId }
        levels = (if (standalone == null) localized else localized.dropLast(1)).sortedBy { it.order }
    }

    fun levels(epoch: String): List<LevelDef> = levels.filter { it.epoch == epoch }.sortedBy { it.order }
    fun level(id: String): LevelDef? = levels.firstOrNull { it.id == id }

    /**
     * Накладывает тексты из каталога. Тексты уровней вынесены из их JSON целиком, поэтому
     * накладывать надо всегда — включая русский, иначе уровень останется без названия и цели.
     */
    private fun localize(levels: List<LevelDef>): List<LevelDef> {
        val chN = db.characters.keys.mapNotNull { id -> L10n.opt("char.$id")?.let { id to it } }.toMap()
        val scN = db.scenes.keys.mapNotNull { id -> L10n.opt("scene.$id")?.let { id to it } }.toMap()
        val scA = db.scenes.keys.mapNotNull { id -> L10n.opt("scene.$id.action")?.let { id to it } }.toMap()
        db.localizeNames(chN, scN, scA)

        // Ключи актов берём из самого каталога — так глава, приехавшая из облака, приносит свои акты с собой.
        val actKeys = L10n.keys("act.")
        val actMap = actKeys.mapNotNull { k ->
            val ru = L10n.ruBase(k); val loc = L10n.opt(k); if (ru != null && loc != null) ru to loc else null
        }.toMap()

        return levels.map { lv ->
            lv.copy(
                title = L10n.opt("level.${lv.id}.title") ?: lv.title,
                goalText = L10n.opt("level.${lv.id}.goal") ?: lv.goalText,
                goalHint = L10n.opt("level.${lv.id}.hint") ?: lv.goalHint,
                initialText = L10n.opt("level.${lv.id}.intro") ?: lv.initialText,
                act = lv.act?.let { actMap[it] } ?: lv.act,
                factCard = lv.factCard?.let { fc ->
                    fc.copy(
                        text = L10n.opt("level.${lv.id}.fact") ?: fc.text,
                        source = L10n.opt("level.${lv.id}.source") ?: fc.source
                    )
                }
            )
        }
    }
}

/** Имя drawable-ресурса для сцены/персонажа (совпадает с iOS: scene_<id>, char_<id>). */
fun sceneDrawable(id: String) = "scene_$id"
fun charDrawable(id: String) = "char_$id"
