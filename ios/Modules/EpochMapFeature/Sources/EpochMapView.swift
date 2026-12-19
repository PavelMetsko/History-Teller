import SwiftUI
import Simulation
import DesignSystem
import GameContent
import GameProgress

/// Карта эпохи — книжный разворот: главы-уровни на пергаментной странице.
public struct EpochMapView: View {
    private let title: String
    private let levels: [LevelDef]
    private let db: ContentDb
    private let progress: ProgressStore
    private let onSelect: (String) -> Void
    private let onBack: () -> Void
    private let noAdsTitle: String?
    private let onNoAds: () -> Void

    /// `noAdsTitle` — глава не куплена и у неё есть цена: в шапке кнопка «Убрать рекламу — цена».
    public init(title: String = "Древний Рим",
                levels: [LevelDef],
                db: ContentDb,
                progress: ProgressStore,
                noAdsTitle: String? = nil,
                onNoAds: @escaping () -> Void = {},
                onSelect: @escaping (String) -> Void,
                onBack: @escaping () -> Void) {
        self.title = title
        self.levels = levels
        self.db = db
        self.progress = progress
        self.noAdsTitle = noAdsTitle
        self.onNoAds = onNoAds
        self.onSelect = onSelect
        self.onBack = onBack
    }

    private var orderedIds: [String] { levels.map(\.id) }

    public var body: some View {
        ZStack {
            DS.Palette.backdrop.ignoresSafeArea()

            BookPage {
                VStack(spacing: 10) {
                    header
                    levelsArea
                }
                .padding(EdgeInsets(top: 14, leading: 26, bottom: 16, trailing: 26))
            }
            .padding(EdgeInsets(top: 14, leading: 18, bottom: 14, trailing: 18))
            .overlay(alignment: .topLeading) {
                RibbonButton(systemImage: "chevron.left") { onBack() }.offset(x: 42, y: -12)
            }
        }
    }

    private var header: some View {
        VStack(spacing: 2) {
            Text(title)
                .font(.dsSerif(26))
                .foregroundStyle(DS.Palette.ink)
            Text(L10n.s("ui.progress", levels.filter { progress.isCompleted($0.id) }.count, levels.count))
                .font(.dsCaption(12))
                .foregroundStyle(DS.Palette.inkSoft)
            if let nextLevelId, let block = ContentSync.shared.manifest?.checkpoint(nextLevelId, completed: progress.isCompleted) {
                HStack(spacing: 6) {
                    ForEach(block.marks.indices, id: \.self) { i in
                        Circle().fill(block.marks[i] ? DS.Palette.success : DS.Palette.panel)
                            .overlay(Circle().stroke(DS.Palette.ink)).frame(width: 12, height: 12)
                    }
                    Text("+\(block.bonus) XP").font(.dsCaption(13)).foregroundStyle(DS.Palette.ribbon)
                }
            }
            if let noAdsTitle {
                Button(action: onNoAds) {
                    HStack(spacing: 5) {
                        Image(systemName: "crown.fill").font(.system(size: 10, weight: .bold))
                            .foregroundStyle(DS.Palette.gold)
                        Text(noAdsTitle).font(.dsCaption(12))
                    }
                    .foregroundStyle(DS.Palette.paper)
                    .padding(.horizontal, 14).padding(.vertical, 6)
                    .background(Capsule().fill(DS.Palette.maroon))
                    .overlay(Capsule().strokeBorder(DS.Palette.gold, lineWidth: 1.5))
                }
                .buttonStyle(.plain)
                .padding(.top, 4)
            }
        }
        .frame(maxWidth: .infinity)
        .padding(.top, 2)
    }

    /// Уровни, сгруппированные в подглавы-акты (непрерывными сериями по полю `act`),
    /// с сохранением сквозного номера уровня (1…N) для цепочки открытия.
    private var sections: [(act: String?, items: [(index: Int, level: LevelDef)])] {
        var result: [(String?, [(index: Int, level: LevelDef)])] = []
        for (idx, level) in levels.enumerated() {
            if let last = result.last, last.0 == level.act {
                result[result.count - 1].1.append((idx, level))
            } else {
                result.append((level.act, [(idx, level)]))
            }
        }
        return result
    }

    /// Следующий к прохождению эпизод — первый открытый и ещё не пройденный.
    private var nextLevelId: String? {
        orderedIds.first { progress.isUnlocked(levelId: $0, orderedIds: orderedIds) && !progress.isCompleted($0) }
    }

    private var levelsArea: some View {
        GeometryReader { geo in
            // Число колонок от ширины: iPhone (W≈662)→3, iPad (W≈1122)→4 (макс 4).
            let count = max(2, min(4, Int(geo.size.width / 210)))
            let cols = Array(repeating: GridItem(.flexible(), spacing: 18), count: count)
            ScrollViewReader { proxy in
                ScrollView(showsIndicators: false) {
                    VStack(alignment: .leading, spacing: 14) {
                        ForEach(Array(sections.enumerated()), id: \.offset) { _, section in
                            if let act = section.act {
                                actHeader(act)
                            }
                            LazyVGrid(columns: cols, spacing: 16) {
                                ForEach(section.items, id: \.level.id) { entry in
                                    LevelCard(
                                        number: entry.index + 1,
                                        title: entry.level.title,
                                        sceneId: entry.level.cover ?? entry.level.scenes.first,
                                        completed: progress.isCompleted(entry.level.id),
                                        unlocked: progress.isUnlocked(levelId: entry.level.id, orderedIds: orderedIds),
                                        // Счётчик докачки здесь НЕ читаем: карточка следит за ним сама.
                                        // Иначе каждая приехавшая обложка пересобирала бы всю карту, а
                                        // ленивая сетка при пересборке заново прикидывает высоту рядов
                                        // над экраном — и скролл вверх прыгал, пока едут картинки.
                                        onTap: { onSelect(entry.level.id) }
                                    )
                                    .id(entry.level.id)
                                }
                            }
                        }
                    }
                    .padding(.vertical, 4)
                }
                // при входе на карту (в т.ч. после «Дальше») подматываем к текущему эпизоду
                .onAppear {
                    guard let target = nextLevelId else { return }
                    DispatchQueue.main.asyncAfter(deadline: .now() + 0.05) {
                        withAnimation(.easeInOut(duration: 0.45)) { proxy.scrollTo(target, anchor: .center) }
                    }
                }
            }
        }
    }

    /// Заголовок акта — тиснёная строка с золотыми линиями по бокам (как разделы в книге).
    private func actHeader(_ title: String) -> some View {
        HStack(spacing: 12) {
            rule
            Text(title.uppercased())
                .font(.dsSerif(14))
                .tracking(1.5)
                .foregroundStyle(DS.Palette.maroon)
                .fixedSize()
            rule
        }
        .padding(.top, 6)
    }

    private var rule: some View {
        LinearGradient(colors: [DS.Palette.gold.opacity(0), DS.Palette.gold.opacity(0.7)],
                       startPoint: .leading, endPoint: .trailing)
            .frame(height: 1.5)
    }
}

private struct LevelCard: View {
    let number: Int
    let title: String
    let sceneId: String?
    let completed: Bool
    let unlocked: Bool
    let onTap: () -> Void

    /// Обложка, разобранная фоном. Раньше `Image.scene` декодировал полный кадр 1024² прямо
    /// в `body` на главном потоке — по 3–4 таких на каждый ряд, въезжающий под палец, и
    /// скролл замирал. Здесь тело только читает кеш, а диск и декод — в `.task`.
    /// Стартует из кеша: ячейка, вернувшаяся на экран, рисует обложку сразу и не мигает.
    @State private var cover: UIImage?
    private var sync = ContentSync.shared

    /// Сторона миниатюры: карточка ~190–260 pt шириной, 3x — хватает 640 px с запасом.
    private static let coverPixels = 640

    init(number: Int, title: String, sceneId: String?, completed: Bool, unlocked: Bool,
         onTap: @escaping () -> Void) {
        self.number = number
        self.title = title
        self.sceneId = sceneId
        self.completed = completed
        self.unlocked = unlocked
        self.onTap = onTap
        let cached = sceneId.map(GameAssets.sceneImageName)
            .flatMap { ArtStore.cachedThumbnail($0, maxPixel: Self.coverPixels) }
        _cover = State(initialValue: cached)
    }

    private var coverName: String? { sceneId.map(GameAssets.sceneImageName) }

    /// Ключ перезапуска загрузки. Пока обложки нет — каждый тик докачки (она могла приехать);
    /// счётчик читается только в этой ветке, так что карточка с обложкой на тики не
    /// подписана и не перерисовывается вовсе.
    private struct CoverKey: Hashable { let name: String?; let gen: Int }
    private var coverKey: CoverKey { CoverKey(name: coverName, gen: cover == nil ? sync.generation : -1) }

    var body: some View {
        Button(action: { if unlocked { onTap() } }) {
            VStack(spacing: 6) {
                thumbnail
                Text("\(number). \(title)")
                    .font(.dsSerif(12))
                    .foregroundStyle(unlocked ? DS.Palette.ink : DS.Palette.inkSoft)
                    .lineLimit(2)
                    .multilineTextAlignment(.center)
                    .frame(height: 30)
                    .padding(.horizontal, 4)
            }
            .padding(8)
            .background(RoundedRectangle(cornerRadius: 14, style: .continuous).fill(DS.Palette.paper))
            .overlay(RoundedRectangle(cornerRadius: 14, style: .continuous)
                .strokeBorder(DS.Palette.ink.opacity(unlocked ? 0.6 : 0.35), lineWidth: 2))
        }
        .buttonStyle(.plain)
        .disabled(!unlocked)
        .task(id: coverKey) { await loadCover() }
    }

    private func loadCover() async {
        guard cover == nil, let coverName else { return }
        let pixels = Self.coverPixels
        let img = await Task.detached(priority: .userInitiated) {
            ArtStore.thumbnail(coverName, maxPixel: pixels)
        }.value
        guard !Task.isCancelled, let img else { return }
        cover = img
    }

    private var thumbnail: some View {
        // Пропорциональный тайл: высота = ширина карточки / 1.78 (16:9) — не «сплющивается».
        Color.clear
            .aspectRatio(16.0 / 9.0, contentMode: .fit)
            .overlay {
                // Обложка может ещё ехать: карта открывается по описаниям уровней, картинки
                // догоняют фоном. До приезда — пустой тайл, а не растянутая пустая картинка.
                if let img = cover {
                    Image(uiImage: img)
                        .resizable().scaledToFill()
                        .saturation(unlocked ? 1 : 0)
                } else {
                    DS.Palette.sky.opacity(0.4)
                }
            }
            .overlay {
                if !unlocked {
                    ZStack {
                        Color.black.opacity(0.4)
                        Image(systemName: "lock.fill")
                            .font(.system(size: 26, weight: .bold))
                            .foregroundStyle(.white.opacity(0.9))
                    }
                } else if completed {
                    VStack {
                        HStack {
                            Spacer()
                            ZStack {
                                Image(systemName: "seal.fill").foregroundStyle(DS.Palette.success)
                                Image(systemName: "checkmark")
                                    .font(.system(size: 11, weight: .heavy)).foregroundStyle(.white)
                            }
                            .font(.system(size: 26))
                            .shadow(color: .black.opacity(0.25), radius: 2, y: 1)
                        }
                        Spacer()
                    }
                    .padding(6)
                }
            }
            .clipShape(RoundedRectangle(cornerRadius: 10, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: 10, style: .continuous)
                .strokeBorder(DS.Palette.ink.opacity(0.5), lineWidth: 2))
    }
}
