package com.decima.historyteller

import android.Manifest
import android.app.Activity
import android.app.AlarmManager
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import java.util.Calendar

/**
 * Локальные напоминания (`docs/f2p-patch-4.0.md` §3). Перепланируются при уходе в фон и после
 * каждого решения: снимаем все наши и ставим заново.
 *
 * Лестница возврата (как на iOS, с 4.0.3): первые три дня — два в день, до 14-го дня — каждый
 * день, дальше раз в три дня до 59-го. Каждое зовёт к конкретному: серия, эпизод дня, подарок, прогресс главы (купленной —
 * в первую очередь), следующий эпизод с его завязкой.
 *
 * AlarmManager с неточным `setAndAllowWhileIdle`: точное время не нужно, а точные будильники
 * требуют отдельного разрешения. Текст считаем при планировании — в момент срабатывания
 * процесс может быть холодным, и каталога переводов в памяти нет. По той же причине план
 * сохраняется в настройках: система стирает будильники при перезагрузке телефона и обновлении
 * приложения, и `BootReceiver` взводит их заново из сохранённого, не загружая контент.
 */
object Notifications {
    const val CHANNEL = "ht.reminders"
    private const val REQUEST_PERMISSION = 4001
    private const val PREFS = "ht.push"
    private const val PLAN = "plan"
    /** Слоты лестницы: день от момента планирования * 100 + час. Код будильника = 10 + индекс. */
    private val SLOTS = listOf(20, 113, 119, 213, 219, 313, 319) +
        listOf(419, 519, 619, 718, 819, 919, 1019, 1118, 1219, 1319, 1418) +
        listOf(1719, 2019, 2319, 2618, 2919, 3219, 3519, 3819, 4118, 4419, 4719, 5019, 5318, 5619, 5919)
    /** Слоты версий до 4.0.2 — снимаем, чтобы не дублировались после обновления. */
    private val OLD_KINDS = listOf("streak", "daily", "comeback", "week")

    /** Канал — на старте приложения (без него Android 8+ уведомление не покажет). */
    fun createChannel(ctx: Context) {
        val nm = ctx.getSystemService(NotificationManager::class.java) ?: return
        if (nm.getNotificationChannel(CHANNEL) != null) return
        nm.createNotificationChannel(NotificationChannel(CHANNEL, "History Teller", NotificationManager.IMPORTANCE_DEFAULT))
    }

    /** Системное разрешение — один раз, после закрытия первого экрана награды. */
    fun askOnce(activity: Activity?) {
        if (Meta.pushAsked) return
        Meta.pushAsked = true
        if (activity != null && Build.VERSION.SDK_INT >= 33 &&
            activity.checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            activity.requestPermissions(arrayOf(Manifest.permission.POST_NOTIFICATIONS), REQUEST_PERMISSION)
        }
        reschedule(activity ?: return)
    }

    private class Item(val slot: Int, val time: Long, val title: String, val body: String)

    /**
     * Снять наши и поставить заново. До вопроса о разрешении не планируем ничего — как на iOS,
     * где без разрешения напоминаний нет. Без загруженного контента (холодный старт) — тоже.
     */
    fun reschedule(ctx: Context) {
        if (!Meta.pushAsked || GameContent.levels.isEmpty() && ContentSync.availableChapters().isEmpty()) return
        val progress = Progress(ctx)
        val now = System.currentTimeMillis()
        val items = mutableListOf<Item>()
        fun at(daysAhead: Int, hour: Int): Long = Calendar.getInstance().apply {
            add(Calendar.DAY_OF_YEAR, daysAhead)
            set(Calendar.HOUR_OF_DAY, hour); set(Calendar.MINUTE, 0)
            set(Calendar.SECOND, 0); set(Calendar.MILLISECOND, 0)
        }.timeInMillis
        fun add(day: Int, hour: Int, body: String?, title: String = "History Teller") {
            val time = at(day, hour)
            if (body.isNullOrEmpty() || time <= now) return
            items += Item(SLOTS.indexOf(day * 100 + hour), time, title, body)
        }
        fun title(id: String) = L10n.opt("level.$id.title") ?: GameContent.level(id)?.title

        val chapters = ContentSync.availableChapters()
        val last = Meta.lastLevel
        val lastEpoch = last?.let { GameContent.level(it)?.epoch }
        // Эпизод, к которому звать: последний открытый, а если он пройден — следующий в главе.
        val target = targetLevel(progress)
        val targetTitle = target?.let { title(it) }
        val targetGoal = target?.let { L10n.opt("level.$it.goal") }

        // Глава для «пройдено N из M»: купленная недопройденная важнее (та, где играл, — первой).
        fun chapterText(epoch: String, owned: Boolean): String? {
            val ids = chapters.firstOrNull { it.id == epoch }?.levels?.takeIf { it.isNotEmpty() } ?: return null
            val next = ids.firstOrNull { !progress.isCompleted(it) && !ContentSync.isLevelDisabled(it) } ?: return null
            return L10n.s(if (owned) "ui.push.owned" else "ui.push.chapter",
                L10n.s("chapter.$epoch.title"), ids.count { progress.isCompleted(it) }, ids.size, title(next) ?: return null)
        }
        val owned = chapters.map { it.id }.filter { it in Billing.unlockedEpochs }.sortedByDescending { it == lastEpoch }
        val ownedText = owned.firstNotNullOfOrNull { chapterText(it, true) }
        val chapter = ownedText ?: lastEpoch?.let { chapterText(it, false) }

        val week = targetTitle?.let { L10n.s("ui.push.week", it) }
        val gift = L10n.s("ui.push.gift")
        fun daily(day: Int): String? = Daily.pick(progress, Meta.today + day)?.let { (_, id) -> title(id) }
            ?.let { L10n.s("ui.push.daily", it) }
        // Завязка следующего эпизода: заголовок — его название, текст — цель уровня.
        fun teaser(day: Int, hour: Int) {
            if (targetTitle != null && !targetGoal.isNullOrEmpty()) add(day, hour, targetGoal, targetTitle)
            else add(day, hour, chapter ?: week)
        }

        // Серия сгорает сегодня в полночь — напоминаем вечером, если сегодня ещё не решал.
        val streak = Meta.currentStreak
        if (streak >= 1 && !Meta.solvedToday) add(0, 20, L10n.s("ui.push.streak", streak))
        /** Текст с названием эпизода, к которому зовём; нет эпизода — прогресс главы или подарок. */
        fun named(key: String): String = targetTitle?.let { L10n.s(key, it) } ?: chapter ?: gift
        // Первые три дня — дважды в день: днём и вечером.
        add(1, 13, named("ui.push.noon"))
        add(1, 19, daily(1) ?: week)
        teaser(2, 13)
        add(2, 19, chapter ?: week)
        add(3, 13, gift)
        add(3, 19, named("ui.push.cliff"))
        // До конца второй недели — каждый день.
        add(4, 19, daily(4) ?: week)
        teaser(5, 19)
        add(6, 19, chapter ?: week)
        add(7, 18, gift)
        add(8, 19, named("ui.push.back"))
        add(9, 19, daily(9) ?: week)
        add(10, 19, named("ui.push.cliff"))
        add(11, 18, chapter ?: week)
        add(12, 19, named("ui.push.noon"))
        teaser(13, 19)
        add(14, 18, gift)
        // Дальше — раз в три дня до конца второго месяца.
        add(17, 19, named("ui.push.miss"))
        teaser(20, 19)
        add(23, 19, chapter ?: week)
        add(26, 18, gift)
        add(29, 19, named("ui.push.month"))
        add(32, 19, named("ui.push.cliff"))
        add(35, 19, named("ui.push.back"))
        teaser(38, 19)
        add(41, 18, gift)
        add(44, 19, named("ui.push.miss"))
        add(47, 19, chapter ?: week)
        add(50, 19, named("ui.push.cliff"))
        add(53, 18, gift)
        teaser(56, 19)
        add(59, 19, named("ui.push.month"))

        save(ctx, items)
        arm(ctx, items)
    }

    /** Взвести сохранённый план заново: после перезагрузки телефона или обновления приложения. */
    fun rearm(ctx: Context) = arm(ctx, load(ctx))

    private fun arm(ctx: Context, items: List<Item>) {
        val am = ctx.getSystemService(AlarmManager::class.java) ?: return
        OLD_KINDS.forEachIndexed { i, k ->
            am.cancel(PendingIntent.getBroadcast(ctx, i, Intent(ctx, ReminderReceiver::class.java).setAction("ht.reminder.$k"),
                PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE))
        }
        SLOTS.indices.forEach { am.cancel(pending(ctx, it, null)) }
        val now = System.currentTimeMillis()
        items.filter { it.time > now && it.slot in SLOTS.indices }.forEach {
            runCatching { am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, it.time, pending(ctx, it.slot, it)) }
        }
    }

    private fun save(ctx: Context, items: List<Item>) {
        val arr = org.json.JSONArray()
        items.forEach {
            arr.put(org.json.JSONObject().put("s", it.slot).put("t", it.time).put("h", it.title).put("b", it.body))
        }
        ctx.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(PLAN, arr.toString()).apply()
    }

    private fun load(ctx: Context): List<Item> = runCatching {
        val arr = org.json.JSONArray(ctx.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(PLAN, "[]"))
        (0 until arr.length()).map { arr.getJSONObject(it) }
            .map { Item(it.getInt("s"), it.getLong("t"), it.getString("h"), it.getString("b")) }
    }.getOrDefault(emptyList())

    private fun targetLevel(progress: Progress): String? {
        val last = Meta.lastLevel ?: return GameContent.levels.firstOrNull { !progress.isCompleted(it.id) }?.id
        if (!progress.isCompleted(last)) return last
        val epoch = GameContent.level(last)?.epoch
        val ids = ContentSync.availableChapters().firstOrNull { it.id == epoch }?.levels
            ?: GameContent.levels(epoch ?: "").map { it.id }
        val i = ids.indexOf(last)
        return ids.getOrNull(i + 1)?.takeUnless { ContentSync.isLevelDisabled(it) } ?: last
    }

    private fun pending(ctx: Context, slot: Int, item: Item?): PendingIntent {
        val code = 10 + slot
        val intent = Intent(ctx, ReminderReceiver::class.java).setAction("ht.reminder.slot")
        if (item != null) intent.putExtra("body", item.body).putExtra("title", item.title).putExtra("id", code)
        return PendingIntent.getBroadcast(ctx, code, intent,
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
    }
}

/** Телефон перезагрузился или приложение обновилось — система стёрла будильники, взводим заново. */
class BootReceiver : BroadcastReceiver() {
    override fun onReceive(ctx: Context, intent: Intent) {
        if (intent.action == Intent.ACTION_BOOT_COMPLETED || intent.action == Intent.ACTION_MY_PACKAGE_REPLACED) {
            runCatching { Notifications.rearm(ctx) }
        }
    }
}

/** Будильник сработал — показываем уведомление; тап открывает игру. */
class ReminderReceiver : BroadcastReceiver() {
    override fun onReceive(ctx: Context, intent: Intent) {
        val body = intent.getStringExtra("body") ?: return
        if (Build.VERSION.SDK_INT >= 33 &&
            ctx.checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) return
        Notifications.createChannel(ctx)
        val open = PendingIntent.getActivity(ctx, 0,
            Intent(ctx, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE)
        val n = Notification.Builder(ctx, Notifications.CHANNEL)
            .setSmallIcon(R.drawable.ic_notification)
            .setContentTitle(intent.getStringExtra("title") ?: "History Teller")
            .setContentText(body)
            .setStyle(Notification.BigTextStyle().bigText(body))
            .setContentIntent(open)
            .setAutoCancel(true)
            .build()
        runCatching { ctx.getSystemService(NotificationManager::class.java)?.notify(intent.getIntExtra("id", 0), n) }
    }
}
