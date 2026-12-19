import Foundation
import Simulation

/// Загрузка контент-пака эпохи «Рим» из бандла (JSON лежит рядом с движком-агностиком).
public enum RomeContent {

    public struct Pack {
        public let db: ContentDb
        public let levels: [LevelDef]
        public let demo: LevelDef?

        /// Уровни одной главы-эпохи, отсортированные по хронологии.
        public func levels(epoch: String) -> [LevelDef] {
            levels.filter { $0.epoch == epoch }.sorted { $0.order < $1.order }
        }
    }

    /// Порядок попыток загрузки уровней. Отсутствующие тихо пропускаются.
    private static let levelIds = [
        // === Глава 1 · Древний Рим (от Ромула до Ромула) ===
        // Акт I · Цари и рождение республики (753–494 до н.э.)
        "sabines",
        "lucretia",
        "mucius",
        "secession",
        // Акт II · Республика и Карфаген (390–146 до н.э.)
        "brennus",
        "corvus",
        "fabius",
        "cannae",
        "zama",
        "delenda",
        // Акт III · Трещина (133–63 до н.э.)
        "gracchus",
        "marius",
        "sulla_march",
        "proscriptions",
        "spartacus",
        "pirates",
        "catilina",
        // Акт IV · Падение республики (49–44 до н.э.)
        "rubicon",
        "pharsalus",
        "pompey_death",
        // Акт II · Царица и диктатор (48–44 до н.э.)
        "cleopatra_charm",
        "cleopatra_throne",
        "cleopatra_rome",
        "caesar_crown",
        "caesar_assassination",
        // Акт III · Наследники (43–30 до н.э.)
        "triumvirate",
        "cicero_death",
        "philippi",
        "tarsus",
        "discord",
        "actium",
        "alexandria",
        // Акт VII · Империя (27 до н.э. – 180)
        "augustus",
        "sejanus",
        "claudius_mushrooms",
        "nero_fire",
        "four_emperors",
        "vesuvius",
        "trajan",
        "commodus",
        // Акт VIII · Закат (270–476)
        "aurelian",
        "diocletian",
        "constantine",
        "theodosius",
        "alaric",
        "attila",
        "romulus_augustulus",
        // "rivals" — вне основной линии (легенда/что-если). Файл сохранён.

        // === Глава 2 · Тюдоры (Династия, 1485–1603) ===
        // Акт I · Восхождение
        "bosworth",
        "union",
        // Акт II · Шесть жён
        "aragon_divorce",
        "anne_boleyn",
        "jane_seymour",
        "anne_cleves",
        "howard",
        "parr",
        // Акт III · Наследники
        "jane_grey",
        "bloody_mary",
        "elizabeth",
        "mary_stuart",
        "armada",

        // === Глава 3 · Французская революция (1789–1815) ===
        // Акт I · Революция
        "oath",
        "varennes",
        "king_trial",
        "antoinette",
        // Акт II · Террор
        "marat",
        "jacobins",
        "danton",
        "thermidor",
        // Акт III · Наполеон
        "toulon",
        "brumaire",
        "sacre",
        "empress",
        "waterloo",

        // === Глава 4 · Российская империя (1547–1775) ===
        // Акт I · Иван Грозный
        "coronation",
        "kazan",
        "oprichnina",
        "wrath",
        // Акт II · Пётр Великий
        "streltsy",
        "poltava",
        "alexei",
        "emperor",
        // Акт III · Екатерина Великая
        "coup",
        "potemkin",
        "reform",
        "pugachev",
        "execution",

        // === Глава 5 · Дом Борджиа (1492–1507) ===
        // Акт I · Восхождение
        "conclave",
        "nepotism",
        "giulia",
        "juan",
        // Акт II · Яд и власть
        "fratricide",
        "prince",
        "lucrezia",
        "poison",
        // Акт III · Государь
        "excommunicate",
        "bonfire",
        "poison_death",
        "julius",
        "downfall",

        // === Глава 6 · Византия (518–548) ===
        // Акт I · Восхождение
        "heir",
        "marriage",
        "porphyry",
        "minister",
        // Акт II · Ника
        "nika",
        "flight",
        "massacre",
        "hypatius",
        "john_fall",
        // Акт III · Слава и закат
        "reconquest",
        "hagia",
        "disgrace",
        "theodora_death",
    ]

    public static func load() throws -> Pack {
        let bundle = Bundle.gameContent
        let sync = ContentSync.shared

        /// Скачанное имеет приоритет над вшитым: в бандле лежит лишь стартовый набор,
        /// а актуальный контент приезжает из облака.
        func json(_ logical: String, bundled: String) throws -> String {
            if let downloaded = sync.text(logical) { return downloaded }
            guard let url = bundle.url(forResource: bundled, withExtension: "json") else {
                throw NSError(domain: "GameContent", code: 1,
                              userInfo: [NSLocalizedDescriptionKey: "Не найден ресурс \(bundled).json"])
            }
            return try String(contentsOf: url, encoding: .utf8)
        }

        let db = try ContentDb.fromJson(
            charactersJson: try json("content/characters.json", bundled: "characters"),
            scenesJson: try json("content/scenes.json", bundled: "scenes"),
            rulesJson: try json("content/rules.json", bundled: "rules"))

        // Состав уровней задаёт манифест — иначе добавленный в облаке уровень не появился бы,
        // а выключенный продолжал бы показываться. Без манифеста работаем на вшитом списке.
        var levels: [LevelDef] = []
        for id in sync.levelIds ?? levelIds {
            guard let raw = try? json("content/levels/\(id).json", bundled: id) else { continue }
            levels.append(try ContentDb.loadLevel(raw))
        }
        // The onboarding puzzle may be in core without being a playable campaign level.
        let playableCount = levels.count
        if let id = sync.demoLevelId, !sync.isLevelDisabled(id),
           !levels.contains(where: { $0.id == id }),
           let raw = sync.text("content/levels/\(id).json") {
            levels.append(try ContentDb.loadLevel(raw))
        }
        localize(db, &levels)
        let demo = levels.first { $0.id == sync.demoLevelId }
        return Pack(db: db, levels: levels.prefix(playableCount).sorted { $0.order < $1.order }, demo: demo)
    }

    /// Накладывает тексты из каталога на имена, сцены и уровни (движок сравнивает по id —
    /// на симуляцию не влияет). Тексты уровней вынесены из их JSON целиком, поэтому накладывать
    /// надо всегда, включая русский: иначе уровень останется без названия и цели.
    private static func localize(_ db: ContentDb, _ levels: inout [LevelDef]) {
        var chNames: [String: String] = [:], scNames: [String: String] = [:], scActions: [String: String] = [:]
        for id in db.characters.keys { if let t = L10n.opt("char.\(id)") { chNames[id] = t } }
        for id in db.scenes.keys {
            if let t = L10n.opt("scene.\(id)") { scNames[id] = t }
            if let t = L10n.opt("scene.\(id).action") { scActions[id] = t }
        }
        db.localizeNames(characterNames: chNames, sceneNames: scNames, sceneActions: scActions)

        // заголовки актов: raw-русская строка `act` → локализованная (по обратному соответствию).
        // Ключи берём из самого каталога — так глава, приехавшая из облака, приносит свои акты с собой.
        let actKeys = L10n.keys(prefix: "act.")
        var actMap: [String: String] = [:]
        for k in actKeys { if let ru = L10n.ruBase(k), let loc = L10n.opt(k) { actMap[ru] = loc } }

        for i in levels.indices {
            let id = levels[i].id
            if let a = levels[i].act, let loc = actMap[a] { levels[i].act = loc }
            if let t = L10n.opt("level.\(id).title") { levels[i].title = t }
            if let t = L10n.opt("level.\(id).goal")  { levels[i].goalText = t }
            if let t = L10n.opt("level.\(id).hint")  { levels[i].goalHint = t }
            if let t = L10n.opt("level.\(id).intro") { levels[i].initialText = t }
            if levels[i].factCard != nil {
                if let t = L10n.opt("level.\(id).fact")   { levels[i].factCard!.text = t }
                if let t = L10n.opt("level.\(id).source") { levels[i].factCard!.source = t }
            }
        }
    }
}
