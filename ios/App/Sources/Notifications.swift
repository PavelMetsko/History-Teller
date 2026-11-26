import Foundation
import UserNotifications
import GameContent
import GameProgress

/// Локальные напоминания (правила — `docs/f2p-patch-4.0.md` §3). Перепланируются целиком при уходе
/// в фон и после каждого решения, поэтому всегда отражают свежее состояние.
///
/// Лестница возврата: первую неделю — по одному напоминанию в день, дальше реже (10, 14, 21, 30-й
/// день). Раньше после четырёх пушей за неделю игра замолкала навсегда, и даже купивший главу
/// игрок о ней забывал. Каждое напоминание зовёт к конкретному: серия, эпизод дня, подарок,
/// прогресс главы (купленной — в первую очередь), следующий эпизод с его завязкой.
enum Notifications {
    /// Что известно об игроке на момент планирования (собирает `RootView`).
    struct Plan {
        /// Глава, к которой зовём: купленная недопройденная, иначе та, где игрок остановился.
        struct Chapter {
            var title: String
            var done: Int
            var total: Int
            var next: String
            var owned: Bool
        }
        /// Название эпизода дня по смещению в днях от сегодня.
        var daily: [Int: String] = [:]
        /// Эпизод, к которому звать вернуться: название и завязка (цель уровня).
        var targetTitle: String?
        var targetGoal: String?
        var chapter: Chapter?
    }

    /// Системный запрос — один раз, после первого экрана награды: игрок уже понял, зачем возвращаться.
    static func askOnce() {
        guard !Meta.shared.pushAsked else { return }
        Meta.shared.pushAsked = true
        UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge]) { _, _ in }
    }

    static func reschedule(_ plan: Plan) {
        let center = UNUserNotificationCenter.current()
        center.getNotificationSettings { settings in
            guard settings.authorizationStatus == .authorized || settings.authorizationStatus == .provisional
            else { return }
            // Других локальных уведомлений у приложения нет — снимаем все, включая слоты старых версий.
            center.removeAllPendingNotificationRequests()
            let meta = Meta.shared
            let cal = Calendar.current
            let now = Date()
            let today = cal.startOfDay(for: now)

            func add(_ day: Int, _ hour: Int, _ body: String?, title: String? = nil) {
                guard let body, !body.isEmpty,
                      let d = cal.date(byAdding: .day, value: day, to: today),
                      let at = cal.date(bySettingHour: hour, minute: 0, second: 0, of: d), at > now else { return }
                let content = UNMutableNotificationContent()
                content.title = title ?? "History Teller"
                content.body = body
                content.sound = .default
                let comps = cal.dateComponents([.year, .month, .day, .hour, .minute], from: at)
                let trigger = UNCalendarNotificationTrigger(dateMatching: comps, repeats: false)
                center.add(UNNotificationRequest(identifier: "ht.d\(day)", content: content, trigger: trigger))
            }

            let week = plan.targetTitle.map { L10n.s("ui.push.week", $0) }
            let chapter = plan.chapter.map {
                L10n.s($0.owned ? "ui.push.owned" : "ui.push.chapter", $0.title, $0.done, $0.total, $0.next)
            }
            func daily(_ day: Int) -> String? { plan.daily[day].map { L10n.s("ui.push.daily", $0) } }
            /// Завязка следующего эпизода: заголовок — его название, текст — цель уровня.
            func teaser(_ day: Int, _ hour: Int) {
                if let t = plan.targetTitle, let g = plan.targetGoal, !g.isEmpty { add(day, hour, g, title: t) }
                else { add(day, hour, chapter ?? week) }
            }

            if meta.currentStreak >= 1 && !meta.solvedToday {
                add(0, 20, L10n.s("ui.push.streak", meta.currentStreak))
            }
            add(1, 19, daily(1) ?? week)
            add(2, 19, chapter ?? week)
            add(3, 18, L10n.s("ui.push.gift"))
            add(4, 19, daily(4) ?? week)
            teaser(5, 19)
            add(6, 19, plan.chapter?.owned == true ? chapter : (daily(6) ?? chapter))
            add(7, 18, week ?? L10n.s("ui.push.gift"))
            add(10, 19, plan.targetTitle.map { L10n.s("ui.push.back", $0) } ?? chapter)
            add(14, 18, L10n.s("ui.push.gift"))
            teaser(21, 19)
            add(30, 18, plan.targetTitle.map { L10n.s("ui.push.month", $0) } ?? L10n.s("ui.push.gift"))
        }
    }
}
