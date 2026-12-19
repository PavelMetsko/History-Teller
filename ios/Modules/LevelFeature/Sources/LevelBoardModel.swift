import Foundation
import Observation
import Simulation

/// Состояние экрана уровня: расстановка панелей + живой прогон движка после каждого изменения.
@Observable
public final class LevelBoardModel {
    public let level: LevelDef
    public let db: ContentDb

    public private(set) var panels: [Panel]
    public private(set) var result: SimulationResult
    public var showFact: Bool = false

    /// Правила, сработавшие в результате последнего действия (для анимаций/звука).
    public private(set) var lastFiredEvents: [RuleEvent] = []
    /// Семантические «биты» последнего действия — что именно произошло и с кем
    /// (кого убили + кто убийца, кого короновали, кто кого полюбил). Выводятся из
    /// эффектов правила, поэтому работают для любой эпохи без хардкода под ruleId.
    public private(set) var lastBeats: [Beat] = []
    /// Бампается на каждый пересчёт — вью подписывается, чтобы проигрывать «сок».
    public private(set) var changeToken: Int = 0
    private var seenEventKeys: Set<String> = []
    @ObservationIgnored private lazy var ruleById: [String: RuleDef] =
        Dictionary(db.rulesByPriorityDesc.map { ($0.id, $0) }, uniquingKeysWith: { a, _ in a })

    /// Диагноз панели: почему заполненная панель «мертва» (ни одно правило не сработало).
    /// `wrongOrder` — сама панель верна, но доска не решается из-за порядка панелей.
    public enum PanelDiagnosis: Equatable { case ok, wrongScene, wrongCharacters, inert, wrongOrder, wrongSlots, sceneUnused }
    public private(set) var panelDiagnoses: [PanelDiagnosis] = []
    /// Бампается, когда у какой-то панели ПОЯВИЛСЯ диагноз-ошибка (вью играет звук/тряску).
    public private(set) var wrongToken: Int = 0
    /// Постоянный символ «что происходит в кадре» — по самому сильному сработавшему правилу панели
    /// (не только новому): игрок всегда видит сердечко/мечи/корону, пока расстановка держится.
    public private(set) var panelSymbols: [String?] = []

    public init(level: LevelDef, db: ContentDb) {
        self.level = level
        self.db = db
        let empty = Array(repeating: Panel(sceneId: nil), count: max(1, level.panels))
        self.panels = empty
        self.result = Engine.simulate(empty, db, initial: level.createInitialWorld(), collectTrace: true)
        seenEventKeys = Set(result.events.map(Self.key))
        panelDiagnoses = Array(repeating: .ok, count: empty.count)
        panelSymbols = Array(repeating: nil, count: empty.count)
    }

    public var world: World { result.world }
    public var isSolved: Bool { level.goal.isMet(result.world) }
    public var roster: [String] { level.characters }

    /// Доска полностью заполнена (в каждой панели сцена и все слоты заняты) —
    /// момент «завершённой попытки»: если при этом не решено, значит ход неверный.
    public var isBoardComplete: Bool {
        panels.allSatisfy { p in
            guard let sid = p.sceneId, let sc = db.scenes[sid] else { return false }
            return p.characters.count == sc.slots
        }
    }

    /// Выбранный сбоку элемент — применяется тапом по панели.
    public enum Selection: Equatable { case scene(String); case character(String) }
    public var selected: Selection?

    public func selectItem(_ s: Selection) {
        selected = (selected == s) ? nil : s
    }

    /// Применить выбранное к панели (тап-плейсмент). Возвращает, что применили.
    @discardableResult
    public func applySelection(at index: Int) -> Selection? {
        guard let sel = selected else { return nil }
        switch sel {
        case .scene(let sid):
            setScene(sid, at: index)
        case .character(let cid):
            guard panels[index].sceneId != nil,
                  panels[index].characters.count < slots(at: index),
                  !panels[index].characters.contains(cid) else { selected = nil; return nil }
            place(cid, at: index)
        }
        selected = nil
        return sel
    }

    public func characterName(_ id: String) -> String { db.characters[id]?.name ?? id }
    public func sceneName(_ id: String) -> String { db.scenes[id]?.name ?? id }
    public func sceneAction(_ id: String) -> String? { db.scenes[id]?.action }

    public func slots(at index: Int) -> Int {
        guard let sid = panels[index].sceneId, let scene = db.scenes[sid] else { return 0 }
        return scene.slots
    }

    /// Персонажи, которых ещё можно поставить в панель (не дубли внутри одной панели).
    public func availableCharacters(at index: Int) -> [String] {
        roster.filter { !panels[index].characters.contains($0) }
    }

    public func setScene(_ sceneId: String?, at index: Int) {
        panels[index].sceneId = sceneId
        if let sid = sceneId, let max = db.scenes[sid]?.slots {
            if panels[index].characters.count > max {
                panels[index].characters.removeLast(panels[index].characters.count - max)
            }
        } else {
            panels[index].characters.removeAll()
        }
        recompute()
    }

    public func place(_ charId: String, at index: Int) {
        guard panels[index].sceneId != nil,
              panels[index].characters.count < slots(at: index),
              !panels[index].characters.contains(charId) else { return }
        panels[index].characters.append(charId)
        recompute()
    }

    public func removeCharacter(_ charId: String, at index: Int) {
        panels[index].characters.removeAll { $0 == charId }
        recompute()
    }

    /// Переставить панель (drag-reorder сцен): вынуть из `from` и вставить на `to`.
    /// Порядок панелей = слева направо, и он значим для причинности — поэтому пересчёт.
    public func movePanel(from: Int, to: Int) {
        guard from != to, panels.indices.contains(from), panels.indices.contains(to) else { return }
        let p = panels.remove(at: from)
        panels.insert(p, at: to)
        selected = nil
        recompute()
    }

    public func reset() {
        panels = Array(repeating: Panel(sceneId: nil), count: max(1, level.panels))
        selected = nil
        seenEventKeys = []
        recompute()
    }

    /// Дебаг/снапшот-тест: выставить произвольную расстановку доски.
    public func applyArrangement(_ arr: [(scene: String?, chars: [String])]) {
        var next = Array(repeating: Panel(sceneId: nil), count: max(1, level.panels))
        for (i, step) in arr.enumerated() where i < next.count {
            next[i] = Panel(sceneId: step.scene, characters: step.chars)
        }
        panels = next
        recompute()
    }

    /// Есть ли что подсказывать: у уровня есть эталон и доска с ним ещё не совпадает.
    public var canHint: Bool { nextHintTarget != nil }

    /// Совпадение кадра с эталонным — по сцене и составу, без порядка: роли внутри кадра
    /// и соседство кадров доска расставляет сама (autoAssignSlots / autoArrangePanels).
    private func matches(_ p: Panel, _ ref: Panel) -> Bool {
        p.sceneId == ref.sceneId && Set(p.characters) == Set(ref.characters)
    }

    /// Первый по порядку эталонный кадр, которого на доске ещё нет.
    private var nextHintTarget: Int? {
        guard let solution = level.solution, !isSolved else { return nil }
        if level.id.hasPrefix("rr_") || level.id.hasPrefix("vr_") || level.id.hasPrefix("us_") || level.id.hasPrefix("gb_") || level.id.hasPrefix("pl_") || level.id.hasPrefix("fr_") || level.id.hasPrefix("ru_") || level.id.hasPrefix("it_") || level.id.hasPrefix("bz_") {
            guard panels.count == solution.count else { return nil }
            return panels.indices.first { !matches(panels[$0], solution[$0]) }
        }
        var used = Set<Int>()
        var missing: Int?
        for (j, ref) in solution.enumerated() {
            if let i = panels.indices.first(where: { !used.contains($0) && matches(panels[$0], ref) }) {
                used.insert(i)
            } else if missing == nil {
                missing = j
            }
        }
        return missing
    }

    /// Подсказка: поставить один эталонный кадр целиком. Ставим на его место по порядку, если там
    /// не стоит уже верный кадр, иначе — в первую пустую или неверную панель. Та же сцена в другой
    /// неверной панели снимается — иначе на доске окажутся два одинаковых кадра.
    /// Возвращает индекс исправленной панели.
    @discardableResult
    public func applyHint() -> Int? {
        guard let j = nextHintTarget, let solution = level.solution else { return nil }
        let target = solution[j]
        if level.id.hasPrefix("rr_") || level.id.hasPrefix("vr_") || level.id.hasPrefix("us_") || level.id.hasPrefix("gb_") || level.id.hasPrefix("pl_") || level.id.hasPrefix("fr_") || level.id.hasPrefix("ru_") || level.id.hasPrefix("it_") || level.id.hasPrefix("bz_") {
            if panels[j].sceneId != target.sceneId,
               let source = panels.indices.first(where: {
                   panels[$0].sceneId == target.sceneId && solution[$0].sceneId != target.sceneId
               }) {
                panels.swapAt(j, source)
            }
            panels[j] = target
            selected = nil
            recompute()
            return j
        }
        let correct = Set(panels.indices.filter { i in solution.contains { matches(panels[i], $0) } })
        let slot = (j < panels.count && !correct.contains(j)) ? j
            : panels.indices.first { panels[$0].sceneId == nil }
            ?? panels.indices.first { !correct.contains($0) }
        guard let i = slot else { return nil }
        if let sid = target.sceneId {
            for k in panels.indices where k != i && !correct.contains(k) && panels[k].sceneId == sid {
                panels[k] = Panel(sceneId: nil)
            }
        }
        panels[i] = target
        selected = nil
        recompute()
        return panels.indices.first { matches(panels[$0], target) } ?? i
    }

    /// Разложить эталонное решение уровня (dev-хук для превью/скриншотов).
    public func applySolution() {
        guard let solution = level.solution else { return }
        var next = Array(repeating: Panel(sceneId: nil), count: max(1, level.panels))
        for (i, panel) in solution.enumerated() where i < next.count { next[i] = panel }
        panels = next
        recompute()
    }

    /// Dev-хук: заполнить все панели заведомо неверно (первая сцена + первые герои).
    public func fillDebugWrong() {
        for i in panels.indices {
            guard let sid = level.scenes.first, let sc = db.scenes[sid] else { continue }
            setScene(sid, at: i)
            for c in roster.prefix(sc.slots) { place(c, at: i) }
        }
    }

    /// Подобрать порядок персонажей внутри панели за игрока.
    ///
    /// Правила с `slot` жёстко привязывают актора к позиции в кадре (сцена с `roles`:
    /// слот 0 — убийца, слот 1 — жертва), и движок это учитывает. Заставлять игрока
    /// угадывать ещё и порядок внутри панели — не тот пазл: думать он должен над тем,
    /// КОГО и в КАКУЮ сцену поставить. Поэтому если из тех же персонажей есть перестановка,
    /// при которой в панели срабатывает больше правил, молча применяем её.
    ///
    /// Панели проходим слева направо: причинность идёт в ту же сторону, и порядок,
    /// выбранный для ранней панели, меняет то, что вообще может сработать в поздней.
    /// На сценах без `roles` перестановки ничего не меняют — там цикл просто ничего не найдёт.
    /// Совместный перебор порядков во всех кадрах (≤ 6³ вариантов): подкуп срабатывает в обе
    /// стороны, и порядки внутри одного кадра равны по счёту, а от направления зависит всё
    /// дальше. Жадный подбор по одному кадру на ничьей оставлял порядок игрока — и «правильная»
    /// доска не решалась. При равном счёте сохраняем расстановку игрока.
    private func autoAssignSlots() {
        let idxs = panels.indices.filter { panels[$0].characters.count > 1 }
        guard !idxs.isEmpty else { return }
        let original = panels.map(\.characters)
        let options = idxs.map { Self.permutations(of: panels[$0].characters) }
        var best = original
        var bestScore = -1
        func score() -> Int {
            Engine.simulate(panels, db, initial: level.createInitialWorld(), collectTrace: true).events.count
        }
        var pick = Array(repeating: 0, count: idxs.count)
        while true {
            for (k, i) in idxs.enumerated() { panels[i].characters = options[k][pick[k]] }
            let sc = score()
            if sc > bestScore { bestScore = sc; best = panels.map(\.characters) }
            var carry = pick.count - 1
            while carry >= 0 { pick[carry] += 1; if pick[carry] < options[carry].count { break }; pick[carry] = 0; carry -= 1 }
            if carry < 0 { break }
        }
        for i in panels.indices { panels[i].characters = best[i] }
    }

    /// Все перестановки (в панели максимум 3 слота → не больше шести вариантов).
    private static func permutations(of items: [String]) -> [[String]] {
        guard items.count > 1 else { return [items] }
        var out: [[String]] = []
        for (i, item) in items.enumerated() {
            var rest = items
            rest.remove(at: i)
            for tail in permutations(of: rest) { out.append([item] + tail) }
        }
        return out
    }

    /// Авто-раскладка внутри панели: «пострадавший» (жертва/проигравший/осуждённый/
    /// коронованный — `primary` бита) ставится правее активного. Порядок персонажей в
    /// панели движок не учитывает при решении, так что это чистая косметика — единая
    /// визуальная грамматика («жертва справа»); SwiftUI анимирует перестановку спрайтов.
    private func autoArrangePanels() {
        var primaryByPanel = Array(repeating: Set<String>(), count: panels.count)
        for e in result.events where e.panelIndex < panels.count {
            if let p = beat(from: e).primary { primaryByPanel[e.panelIndex].insert(p) }
        }
        for i in panels.indices {
            let prim = primaryByPanel[i]
            guard !prim.isEmpty else { continue }
            // На сценах с ролями порядок значим (правила со `slot`), и его уже подобрал
            // autoAssignSlots — косметика тут переставила бы персонажей после симуляции
            // и расстроила бы сошедшуюся панель.
            if let sid = panels[i].sceneId, db.scenes[sid]?.roles?.isEmpty == false { continue }
            let chars = panels[i].characters
            let reordered = chars.filter { !prim.contains($0) } + chars.filter { prim.contains($0) }
            if reordered != chars { panels[i].characters = reordered }
        }
    }

    /// Текущий шаг гида: первый невыполненный. Ничего не выполнено — гида на уровне нет.
    ///
    /// Шаги закрываются состоянием доски, а не нажатиями: игрок не может «пролистать» гид,
    /// не сделав ход, и наоборот — сделав ход сам, не получит подсказку о том, что уже сделал.
    public var coachStep: CoachStep? {
        // Уровень решён — гид молчит. Без этой проверки он оживал на финальном ходу: правило
        // `intercede` снимает `at_arms`, и условие шага «объяви войну» снова становилось
        // невыполненным, хотя история уже сложилась.
        guard !isSolved else { return nil }
        return level.coach.first { step in
            if let scene = step.untilScene {
                return !panels.contains { $0.sceneId == scene }
            }
            if let until = step.until { return !until.isMet(result.world) }
            return !isSolved
        }
    }

    /// Что подсветить в нижнем ряду. Гасим, как только предмет уже на доске: гид показывает,
    /// что взять СЛЕДУЮЩИМ, а шаг закрывается позже — по срабатыванию правила, для которого
    /// нужен ещё и второй участник. Без этого кольцо висело на уже поставленной фигуре.
    public var coachHighlightScenes: Set<String> {
        guard let step = coachStep else { return [] }
        return Set(step.highlightScenes.filter { sid in !panels.contains { $0.sceneId == sid } })
    }

    public var coachHighlightChars: Set<String> {
        guard let step = coachStep else { return [] }
        return Set(step.highlightChars.filter { cid in !panels.contains { $0.characters.contains(cid) } })
    }

    /// Состояние мира после указанной панели (для бейджей внутри панели).
    public func snapshot(after index: Int) -> World {
        guard index >= 0, index < result.snapshots.count else { return result.world }
        return result.snapshots[index]
    }

    private func recompute() {
        autoAssignSlots()     // до симуляции: порядок внутри панели подбираем за игрока
        result = Engine.simulate(panels, db, initial: level.createInitialWorld(), collectTrace: true)
        autoArrangePanels()   // косметика: «пострадавший» бита — правее активного (вью анимирует)
        // Новые (ещё не показанные) сработавшие правила — для анимаций/звука.
        lastFiredEvents = result.events.filter { !seenEventKeys.contains(Self.key($0)) }
        lastBeats = lastFiredEvents.map { beat(from: $0) }
        seenEventKeys = Set(result.events.map(Self.key))
        // Валидация — сразу: заполненная панель сверяется с эталоном немедленно, полный набор
        // сцен — тоже; порядок кадров судим только по полной доске (см. computeDiagnoses).
        let before = panelDiagnoses
        panelDiagnoses = isSolved ? Array(repeating: .ok, count: panels.count) : computeDiagnoses()
        let newlyWrong = panelDiagnoses.indices.contains { i in
            panelDiagnoses[i] != .ok && (i >= before.count || before[i] == .ok)
        }
        if newlyWrong { wrongToken &+= 1 }
        panelSymbols = computePanelSymbols()
        changeToken &+= 1
    }

    /// Диагноз ВСЕХ панелей разом и БЕЗ привязки к позиции: панель сверяется с эталонным
    /// решением как с мультимножеством (та же сцена и тот же состав → ok, где бы она ни стояла).
    /// Так мы не «краснеем» на панели, которая сама по себе верна, а показываем ошибку ровно там,
    /// где она есть: та сцена, но не те лица → wrongCharacters; те лица, но не та сцена → wrongScene;
    /// мимо и там и там → inert. Если ВСЕ панели совпали по содержимому, но доска всё равно не
    /// решена — единственная беда в порядке панелей → wrongOrder на всех. Уровни без эталона не трогаем.
    /// Решает ли эталон, в котором панель `j` заменена на `p`.
    private func variantSolves(_ solution: [Panel], _ j: Int, _ p: Panel) -> Bool {
        var alt = solution
        alt[j] = p
        return level.goal.isMet(Engine.simulate(alt, db, initial: level.createInitialWorld()).world)
    }

    private func computeDiagnoses() -> [PanelDiagnosis] {
        guard let solution = level.solution else {
            return Array(repeating: .ok, count: panels.count)
        }
        // Остаток эталона (сцена, состав); совпадения его «съедают», чтобы один слот
        // объяснял не больше одной панели.
        var remaining: [(scene: String, chars: Set<String>)] =
            solution.compactMap { p in p.sceneId.map { ($0, Set(p.characters)) } }

        func filled(_ i: Int) -> (scene: String, chars: Set<String>)? {
            let p = panels[i]
            guard let sid = p.sceneId, let sc = db.scenes[sid], p.characters.count == sc.slots
            else { return nil }
            return (sid, Set(p.characters))
        }

        var diag = Array(repeating: PanelDiagnosis.ok, count: panels.count)
        var pending: [Int] = []
        var variants = Set<Int>()
        // Индексы эталона, параллельные `remaining`.
        var remIdx = solution.indices.filter { solution[$0].sceneId != nil }

        // Проход 1: точные совпадения (сцена + состав) → ok, вычёркиваем из остатка.
        for i in panels.indices {
            guard let f = filled(i) else { continue }
            if let m = remaining.firstIndex(where: { $0.scene == f.scene && $0.chars == f.chars }) {
                remaining.remove(at: m)
                remIdx.remove(at: m)
            } else {
                pending.append(i)
            }
        }
        // Проход 1б: равноценный вариант. Эталон — лишь одно из решений: у Годивы Леофрик может
        // стоять и в сцене проезда. Панель, которая на месте своей эталонной (та же сцена) всё равно
        // решает уровень, — не ошибка.
        for i in pending {
            guard let m = remIdx.indices.first(where: { k in
                solution[remIdx[k]].sceneId == panels[i].sceneId && variantSolves(solution, remIdx[k], panels[i])
            }) else { continue }
            remaining.remove(at: m)
            remIdx.remove(at: m)
            variants.insert(i)
        }
        pending.removeAll { variants.contains($0) }
        // Доска ещё не собрана целиком: заполненные панели судим сразу (проход 2 ниже), а если
        // расставлены уже ВСЕ сцены — сразу же краснеет и сцена, которой в решении нет вовсе.
        if isBoardComplete && pending.isEmpty {
        // Все заполненные панели совпали по содержимому, но доска не решена → дело только в порядке.
            // Отдельно ловим случай, когда те же люди стоят в кадре не по ролям (подкуп в
            // обратную сторону и т.п.): «не в том порядке» игрок читает как порядок кадров
            // и без толку двигает кадры — а беда в слотах.
            let refPanels: [(scene: String, chars: [String])] =
                solution.compactMap { p in p.sceneId.map { ($0, p.characters) } }
            for i in panels.indices {
                guard let f = filled(i) else { continue }
                let exactOrder = variants.contains(i) ||
                    refPanels.contains { $0.scene == f.scene && $0.chars == panels[i].characters }
                diag[i] = exactOrder ? .wrongOrder : .wrongSlots
            }
            return diag
        }
        // Проход 2: неточные — по остатку. Та же сцена → не те лица; тот же состав → не то место; иначе мимо.
        for i in pending {
            let f = filled(i)!
            if let m = remaining.firstIndex(where: { $0.scene == f.scene }) {
                diag[i] = .wrongCharacters; remaining.remove(at: m)
            } else if let m = remaining.firstIndex(where: { $0.chars == f.chars }) {
                diag[i] = .wrongScene; remaining.remove(at: m)
            } else {
                diag[i] = .inert
            }
        }
        // Доска не собрана, но все сцены уже стоят: сцена, которой в остатке решения нет, —
        // лишняя (людей в ней ещё нет, так что «не те лица» тут сказать нельзя).
        if !isBoardComplete && panels.allSatisfy({ $0.sceneId != nil }) {
            // Порядок кадров без людей не судим: пока роли пусты, «не тот порядок» недоказуем —
            // ранняя проверка этого давала ложную ошибку на верно выставленных сценах.
            var restScenes = remaining.map(\.scene)
            for i in panels.indices where filled(i) == nil {
                guard let sid = panels[i].sceneId else { continue }
                if let m = restScenes.firstIndex(of: sid) { restScenes.remove(at: m) }
                else { diag[i] = .sceneUnused }
            }
        }
        return diag
    }


    /// Постоянный символ панели: самый «сильный» бит среди всех сработавших в ней правил.
    private func computePanelSymbols() -> [String?] {
        func rank(_ k: Beat.Kind) -> Int {
            switch k {
            case .kill: return 12; case .battle: return 11; case .conquer: return 10; case .crown: return 9
            case .condemn: return 8; case .love: return 7; case .downfall: return 6; case .conspire: return 5
            case .ally: return 4; case .triumph: return 3; case .birth: return 2; case .march: return 1; case .spark: return 0
            }
        }
        var out: [String?] = Array(repeating: nil, count: panels.count)
        var best = Array(repeating: -1, count: panels.count)
        for e in result.events where e.panelIndex < panels.count {
            let b = beat(from: e)
            guard !b.symbol.isEmpty else { continue }
            let r = rank(b.kind)
            if r > best[e.panelIndex] { best[e.panelIndex] = r; out[e.panelIndex] = b.symbol }
        }
        return out
    }

    /// Что «читаемо» произошло в сработавшем правиле — для анимации-взаимодействия.
    public struct Beat: Identifiable {
        public let id = UUID()
        public let panelIndex: Int
        public enum Kind { case kill, battle, condemn, conquer, march, crown,
                                love, ally, triumph, downfall, conspire, birth, spark }
        public let kind: Kind
        public let primary: String?     // тот, «над кем» действие: жертва / коронованный / проигравший / осуждённый
        public let secondary: String?   // действующий: убийца / победитель / обвинитель / второй влюблённый
        public let symbol: String
    }

    /// Выводим смысл из эффектов правила (не из его id), поэтому одна логика
    /// покрывает все эпохи: любое правило со `setFlag dead` — это убийство и т.д.
    /// Соглашение: `primary` — тот, кто «страдает/возвышается» (жертва, осуждённый,
    /// проигравший, коронованный), `secondary` — активный (убийца, обвинитель, победитель).
    private func beat(from e: RuleEvent) -> Beat {
        let effs = ruleById[e.ruleId]?.effects ?? []
        let b = e.binding
        func flagTarget(_ flags: Set<String>) -> String? {
            effs.first { $0.type == "setFlag" && ($0.flag.map(flags.contains) ?? false) }?.target
        }
        func relationPair(_ rels: Set<String>) -> (String, String)? {
            for ef in effs where ef.type == "addRelation" && (ef.rel.map(rels.contains) ?? false) {
                if let f = ef.from, let t = ef.to { return (f, t) }
            }
            return nil
        }
        // «другой» связанный актор — активная сторона напротив пострадавшего
        func other(than v: String?) -> String? {
            let target = v.flatMap { b[$0] }
            return b.first { $0.key != v && $0.value != target }?.value
        }
        func mk(_ kind: Beat.Kind, _ p: String?, _ s: String?, _ sym: String) -> Beat {
            Beat(panelIndex: e.panelIndex, kind: kind, primary: p, secondary: s, symbol: sym)
        }

        // Убийство: кто-то получает флаг смерти. Убийца — другой связанный актор.
        if let v = flagTarget(["dead"]) {
            return mk(.kill, b[v], other(than: v), "☠️")
        }
        // Битва с проигравшим: беглец/разбитый + победитель напротив.
        if let loser = flagTarget(["fugitive", "defeated"]) {
            return mk(.battle, b[loser], other(than: loser), "⚔️")
        }
        // Суд/обвинение: осуждён/обвинён + обвинитель напротив.
        if let accused = flagTarget(["condemned", "accused"]) {
            return mk(.condemn, b[accused], other(than: accused), "⚖️")
        }
        // Война без исхода (ничья двух сил, стояние) — всё равно бой: мечи.
        if let m = flagTarget(["at_war"]) {
            return mk(.battle, b[m], other(than: m), "⚔️")
        }
        // Единоличное завоевание.
        if let c = flagTarget(["conqueror"]) {
            return mk(.conquer, b[c], nil, "⚔️")
        }
        // Коронация/воцарение/возвышение.
        if let c = flagTarget(["crowned", "emperor", "empress", "reigns", "supreme_head", "first_consul"]) {
            return mk(.crown, b[c], nil, "👑")
        }
        // Любовь / свадьба.
        if let (f, t) = relationPair(["loves"]) {
            return mk(.love, b[f], b[t], "❤️")
        }
        if let (f, t) = relationPair(["wed"]) {
            return mk(.love, b[f], b[t], "💍")
        }
        // Союз / поддержка.
        if let (f, t) = relationPair(["ally_of"]) {
            return mk(.ally, b[f], b[t], "🤝")
        }
        if let backed = flagTarget(["backed"]) {
            return mk(.ally, b[backed], other(than: backed), "🛡️")
        }
        // Триумф/слава.
        if let t = flagTarget(["honored", "beloved", "flaunting", "triumphant", "rome_restored",
                               "settled", "hero", "absolute", "supreme"]) {
            return mk(.triumph, b[t], nil, "🎉")
        }
        // Низложение/изгнание/утрата.
        if let d = flagTarget(["exiled", "cast_off", "widowed", "grieving"]) {
            return mk(.downfall, b[d], nil, "💔")
        }
        // Заговор.
        if let plot = flagTarget(["plotting"]) {
            return mk(.conspire, b[plot], nil, "🗡️")
        }
        // Рождение наследника.
        if flagTarget(["has_heir"]) != nil {
            return mk(.birth, nil, nil, "👶")
        }
        // Прочие «глаголы» грамматики — у каждого свой значок, чтобы кадр никогда не молчал.
        if let t = flagTarget(["bought"])   { return mk(.ally, b[t], other(than: t), "💰") }
        if let t = flagTarget(["conceded"]) { return mk(.ally, b[t], other(than: t), "🤝") }
        if let t = flagTarget(["starved"])  { return mk(.downfall, b[t], other(than: t), "🍞") }
        if let t = flagTarget(["away"])     { return mk(.spark, b[t], nil, "🏃") }
        if let t = flagTarget(["strong"])   { return mk(.spark, b[t], nil, "💪") }
        if let t = flagTarget(["rallied"])  { return mk(.spark, b[t], nil, "🚩") }
        if let t = flagTarget(["standing"]) { return mk(.spark, b[t], nil, "⭐️") }
        return mk(.spark, nil, nil, "✨")
    }

    private static func key(_ e: RuleEvent) -> String {
        let b = e.binding.sorted { $0.key < $1.key }.map { "\($0.key)=\($0.value)" }.joined(separator: ",")
        return "\(e.panelIndex)|\(e.ruleId)|\(b)"
    }
}

/// Флаги состояния → эмодзи-бейджи (v1, без отдельного арта иконок).
public enum StateBadges {
    public static func emojis(for charId: String, in world: World) -> [String] {
        var out: [String] = []
        if world.hasFlag(charId, "dead")       { out.append("☠️") }
        if world.hasFlag(charId, "plotting")   { out.append("🗡️") }
        if world.hasFlag(charId, "traitor")    { out.append("🎭") }
        if world.hasFlag(charId, "crowned")    { out.append("👑") }
        if world.hasFlag(charId, "backed")     { out.append("🛡️") }
        if world.hasFlag(charId, "conqueror")  { out.append("⚔️") }
        if world.hasFlag(charId, "locked_out") { out.append("🔒") }
        if world.hasFlag(charId, "inside")     { out.append("🚪") }
        if world.hasFlag(charId, "in_rome")    { out.append("🏛️") }
        if world.hasFlag(charId, "has_heir")   { out.append("👶") }
        return out
    }
}
