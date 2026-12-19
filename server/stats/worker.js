// Статистика игроков History Teller.
//
// POST /e            — события из игры (iOS и Android). Открыт для всех: принимаем только
//                      ожидаемые типы и поля, всё остальное отбрасываем.
// GET  /admin/stats  — сводка для скрытого экрана в iOS. Пароль приходит в заголовке
//                      Authorization: Bearer …, сверяется с секретом ADMIN_PASSWORD на сервере.
// cron (раз в час)   — rollup: новые события досчитываются в готовые итоги (таблица agg).
//
// Почему итоги накопительные. Бесплатный D1 даёт 5 млн прочитанных строк в сутки. Раньше каждая
// сводка была 14 полными проходами по events, и несколько открытий админки в день съедали лимит
// (после этого до полуночи UTC падает и приём событий). Теперь каждое событие читается один раз —
// когда rollup переносит его в итоги, — а сводка читает только players и маленькие таблицы итогов.

const TYPES = new Set(["session", "level_start", "level_complete", "ad_unlock",
  // 4.0: реклама и мета
  "hint_use", "hint_ad", "inter_show", "daily_open", "daily_done", "story_begin", "story_resume", "gift_claim",
  "streak_restore", "rank_up", "premium_open", "purchase"]);
const DAY = 86_400_000;
const ID = /^[A-Za-z0-9_\-.]{1,64}$/;

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    try {
      if (request.method === "POST" && url.pathname === "/e") return await ingest(request, env);
      if (request.method === "GET" && url.pathname === "/admin/stats") return await stats(request, env, ctx);
      return new Response("not found", { status: 404 });
    } catch (e) {
      return json({ error: String(e && e.message || e) }, 500);
    }
  },
  async scheduled(controller, env, ctx) {
    await rollup(env);
  },
};

function json(body, status = 200) {
  return new Response(JSON.stringify(body), {
    status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });
}

const clean = (v, max = 32) => (typeof v === "string" && v.length && v.length <= max && ID.test(v)) ? v : null;

async function ingest(request, env) {
  if (Number(request.headers.get("content-length") || 0) > 16_384) return json({ error: "too large" }, 413);
  const body = await request.json().catch(() => null);
  const iid = clean(body && body.iid, 64);
  const platform = body && (body.platform === "ios" || body.platform === "android") ? body.platform : null;
  if (!iid || !platform || !Array.isArray(body.events)) return json({ error: "bad request" }, 400);

  const now = Date.now();
  const country = (request.cf && request.cf.country) || null;
  const stmts = [
    env.DB.prepare(
      `INSERT INTO players (iid, platform, app_version, lang, country, first_seen, last_seen)
       VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?6)
       ON CONFLICT(iid) DO UPDATE SET platform = ?2, app_version = ?3, lang = ?4,
         country = COALESCE(?5, country), last_seen = ?6`
    ).bind(iid, platform, clean(body.ver, 16), clean(body.lang, 8), country, now),
  ];
  for (const ev of body.events.slice(0, 50)) {
    if (!ev || !TYPES.has(ev.type)) continue;
    stmts.push(env.DB.prepare("INSERT INTO events (iid, ts, type, level, chapter) VALUES (?1, ?2, ?3, ?4, ?5)")
      .bind(iid, now, ev.type, clean(ev.level, 64), clean(ev.chapter, 32)));
  }
  await env.DB.batch(stmts);
  return json({ ok: true });
}

/** Сравнение без утечки по времени — пароль не угадать посимвольно. */
async function authorized(request, env) {
  const got = (request.headers.get("authorization") || "").replace(/^Bearer\s+/i, "");
  if (!env.ADMIN_PASSWORD || !got) return false;
  const enc = new TextEncoder();
  const [a, b] = await Promise.all([got, env.ADMIN_PASSWORD].map(s => crypto.subtle.digest("SHA-256", enc.encode(s))));
  const x = new Uint8Array(a), y = new Uint8Array(b);
  let diff = 0;
  for (let i = 0; i < x.length; i++) diff |= x[i] ^ y[i];
  return diff === 0;
}

// ---------------------------------------------------------------------------------------------
// Rollup: события → накопительные итоги
// ---------------------------------------------------------------------------------------------

// За один запуск переносим не больше CHUNK событий: первый перенос всей истории идёт порциями
// (раз в час), чтобы не упереться в суточные лимиты D1 — ни по чтению, ни по записи (100 тыс.).
const CHUNK = 2500;

// Таблицы итогов создаёт сам воркер, отдельная миграция не нужна. Старые индексы events и
// players_last_seen обслуживали только прежнюю сводку; без них каждое событие — одна записанная
// строка вместо четырёх.
const SCHEMA = [
  // «Факты»: что игрок уже сделал хотя бы раз — чтобы считать разных игроков без прохода по events.
  `CREATE TABLE IF NOT EXISTS f_level (iid TEXT NOT NULL, level TEXT NOT NULL, chapter TEXT NOT NULL,
     started INTEGER NOT NULL, completed INTEGER NOT NULL, PRIMARY KEY (iid, level, chapter)) WITHOUT ROWID`,
  `CREATE TABLE IF NOT EXISTS f_day (iid TEXT NOT NULL, day INTEGER NOT NULL, PRIMARY KEY (iid, day)) WITHOUT ROWID`,
  `CREATE TABLE IF NOT EXISTS f_type (iid TEXT NOT NULL, type TEXT NOT NULL, PRIMARY KEY (iid, type)) WITHOUT ROWID`,
  // Счётчики. kind: ls/lc — разные игроки, начавшие/прошедшие уровень (a = уровень, b = глава);
  // ks/kc — то же по странам (a = уровень, b = страна);
  // cc — разные игроки главы (a = глава, b = страна); ch_start/ch_done/ch_ad — события главы;
  // day — активные игроки дня (a = день UTC); co_n/co_k/co_b — когорты (a = день прихода, b = k);
  // ty — события по типам и дням (a = тип, b = день); ty_p — разные игроки типа.
  `CREATE TABLE IF NOT EXISTS agg (kind TEXT NOT NULL, a TEXT NOT NULL, b TEXT NOT NULL DEFAULT '',
     c TEXT NOT NULL DEFAULT '', n INTEGER NOT NULL, PRIMARY KEY (kind, a, b, c)) WITHOUT ROWID`,
  // watermark — id последнего события, уже учтённого в итогах.
  `CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT NOT NULL) WITHOUT ROWID`,
  `DROP INDEX IF EXISTS events_ts`,
  `DROP INDEX IF EXISTS events_type_level`,
  `DROP INDEX IF EXISTS events_type_chapter`,
  `DROP INDEX IF EXISTS players_last_seen`,
];

const NEW = `id > ?1 AND id <= ?2`;                     // события этой порции
const UPSERT = `ON CONFLICT (kind, a, b, c) DO UPDATE SET n = n + excluded.n`;
const CORE = `('session', 'level_start', 'level_complete')`;
// Новые пары «игрок — день»: игрок в этот день ещё не был отмечен.
const NEW_DAYS = `(SELECT DISTINCT iid, ts / ${DAY} day FROM events WHERE ${NEW}) x
  JOIN players p ON p.iid = x.iid
  WHERE NOT EXISTS (SELECT 1 FROM f_day d WHERE d.iid = x.iid AND d.day = x.day)`;

// Игрок впервые начал (flag = started) или прошёл (completed) уровень: +1 уровню в главе…
const firstLevel = (kind, type, flag) => `
  INSERT INTO agg (kind, a, b, c, n)
  SELECT '${kind}', x.level, x.chapter, '', COUNT(*)
  FROM (SELECT DISTINCT iid, level, COALESCE(chapter, '') chapter FROM events
        WHERE ${NEW} AND type = '${type}' AND level IS NOT NULL) x
  LEFT JOIN f_level f ON f.iid = x.iid AND f.level = x.level AND f.chapter = x.chapter AND f.${flag} = 1
  WHERE f.iid IS NULL
  GROUP BY x.level, x.chapter
  ${UPSERT}`;
// …и +1 уровню в стране игрока. Считается отдельно и без оглядки на главу: один и тот же уровень
// может прийти под разными главами, а игрок в разрезе стран — всё равно один.
const firstLevelCountry = (kind, type, flag) => `
  INSERT INTO agg (kind, a, b, c, n)
  SELECT '${kind}', x.level, COALESCE(p.country, '?'), '', COUNT(*)
  FROM (SELECT DISTINCT iid, level FROM events
        WHERE ${NEW} AND type = '${type}' AND level IS NOT NULL) x
  LEFT JOIN players p ON p.iid = x.iid
  WHERE NOT EXISTS (SELECT 1 FROM f_level f WHERE f.iid = x.iid AND f.level = x.level AND f.${flag} = 1)
  GROUP BY x.level, COALESCE(p.country, '?')
  ${UPSERT}`;

// Порядок важен: счётчики «впервые» сверяются с фактами ДО того, как порция попадёт в факты.
// Все шаги и сдвиг watermark идут одним batch — это одна транзакция, порция не учтётся дважды.
const STEPS = [
  firstLevel("ls", "level_start", "started"),
  firstLevel("lc", "level_complete", "completed"),
  firstLevelCountry("ks", "level_start", "started"),
  firstLevelCountry("kc", "level_complete", "completed"),
  // Игрок впервые начал что-то в главе.
  `INSERT INTO agg (kind, a, b, c, n)
   SELECT 'cc', x.chapter, COALESCE(p.country, '?'), '', COUNT(*)
   FROM (SELECT DISTINCT iid, chapter FROM events
         WHERE ${NEW} AND type = 'level_start' AND level IS NOT NULL AND chapter IS NOT NULL) x
   LEFT JOIN players p ON p.iid = x.iid
   WHERE NOT EXISTS (SELECT 1 FROM f_level f WHERE f.iid = x.iid AND f.chapter = x.chapter AND f.started = 1)
   GROUP BY x.chapter, COALESCE(p.country, '?')
   ${UPSERT}`,
  // Сколько всего стартов, прохождений и разблокировок за рекламу в главе.
  `INSERT INTO agg (kind, a, b, c, n)
   SELECT CASE type WHEN 'level_start' THEN 'ch_start' WHEN 'level_complete' THEN 'ch_done' ELSE 'ch_ad' END,
          chapter, '', '', COUNT(*)
   FROM events
   WHERE ${NEW} AND chapter IS NOT NULL AND type IN ('level_start', 'level_complete', 'ad_unlock')
   GROUP BY type, chapter
   ${UPSERT}`,
  `INSERT INTO f_level (iid, level, chapter, started, completed)
   SELECT iid, level, COALESCE(chapter, ''), MAX(type = 'level_start'), MAX(type = 'level_complete')
   FROM events
   WHERE ${NEW} AND level IS NOT NULL AND type IN ('level_start', 'level_complete')
   GROUP BY iid, level, COALESCE(chapter, '')
   ON CONFLICT (iid, level, chapter) DO UPDATE SET
     started = MAX(started, excluded.started), completed = MAX(completed, excluded.completed)`,

  // Активные игроки дня.
  `INSERT INTO agg (kind, a, b, c, n)
   SELECT 'day', x.day, '', '', COUNT(*) FROM ${NEW_DAYS} GROUP BY x.day ${UPSERT}`,
  // Когорты по дню прихода: размер, вернувшиеся ровно через k дней, вернувшиеся хоть раз.
  `INSERT INTO agg (kind, a, b, c, n)
   SELECT 'co_n', p.first_seen / ${DAY}, '', '', COUNT(DISTINCT x.iid) FROM ${NEW_DAYS}
     AND NOT EXISTS (SELECT 1 FROM f_day d WHERE d.iid = x.iid)
   GROUP BY p.first_seen / ${DAY} ${UPSERT}`,
  `INSERT INTO agg (kind, a, b, c, n)
   SELECT 'co_k', p.first_seen / ${DAY}, x.day - p.first_seen / ${DAY}, '', COUNT(*) FROM ${NEW_DAYS}
     AND x.day - p.first_seen / ${DAY} IN (1, 3, 7, 14, 30)
   GROUP BY p.first_seen / ${DAY}, x.day - p.first_seen / ${DAY} ${UPSERT}`,
  `INSERT INTO agg (kind, a, b, c, n)
   SELECT 'co_b', p.first_seen / ${DAY}, '', '', COUNT(DISTINCT x.iid) FROM ${NEW_DAYS}
     AND x.day > p.first_seen / ${DAY}
     AND NOT EXISTS (SELECT 1 FROM f_day d WHERE d.iid = x.iid AND d.day > p.first_seen / ${DAY})
   GROUP BY p.first_seen / ${DAY} ${UPSERT}`,
  `INSERT OR IGNORE INTO f_day (iid, day) SELECT DISTINCT iid, ts / ${DAY} FROM events WHERE ${NEW}`,

  // Реклама и мета: события по типам и дням, разные игроки типа.
  `INSERT INTO agg (kind, a, b, c, n)
   SELECT 'ty', type, ts / ${DAY}, '', COUNT(*) FROM events
   WHERE ${NEW} AND type NOT IN ${CORE}
   GROUP BY type, ts / ${DAY} ${UPSERT}`,
  `INSERT INTO agg (kind, a, b, c, n)
   SELECT 'ty_p', x.type, '', '', COUNT(*)
   FROM (SELECT DISTINCT iid, type FROM events WHERE ${NEW} AND type NOT IN ${CORE}) x
   WHERE NOT EXISTS (SELECT 1 FROM f_type t WHERE t.iid = x.iid AND t.type = x.type)
   GROUP BY x.type ${UPSERT}`,
  `INSERT OR IGNORE INTO f_type (iid, type) SELECT DISTINCT iid, type FROM events
   WHERE ${NEW} AND type NOT IN ${CORE}`,
];

let schemaReady = false;
async function ensureSchema(env) {
  if (schemaReady) return;
  await env.DB.batch(SCHEMA.map(s => env.DB.prepare(s)));
  schemaReady = true;
}

/** Докуда посчитаны итоги (done) и id последнего события (max). */
async function progress(env) {
  await ensureSchema(env);
  const [w, m] = await env.DB.batch([
    env.DB.prepare("SELECT v FROM meta WHERE k = 'watermark'"),
    env.DB.prepare("SELECT MAX(id) m FROM events"),
  ]);
  return { done: Number((w.results[0] || {}).v || 0), max: Number((m.results[0] || {}).m || 0) };
}

/** Переносит в итоги следующую порцию событий (не больше CHUNK). */
async function rollup(env) {
  const { done, max } = await progress(env);
  if (max <= done) return { done, max };
  const to = Math.min(max, done + CHUNK);
  await env.DB.batch([
    ...STEPS.map(sql => env.DB.prepare(sql).bind(done, to)),
    env.DB.prepare("INSERT OR REPLACE INTO meta (k, v) VALUES ('watermark', ?1)").bind(String(to)),
  ]);
  return { done: to, max };
}

// ---------------------------------------------------------------------------------------------
// Сводка
// ---------------------------------------------------------------------------------------------

// Готовая сводка живёт в Cache API CACHE_SEC секунд: ключ синтетический, отдаём только после
// проверки пароля. Промах кэша теперь дёшев (players + итоги), так что это просто экономия.
const CACHE_SEC = 900;
const CACHE_KEY = "https://stats.historyteller.app/__cache/admin-stats-v2";

async function stats(request, env, ctx) {
  if (!(await authorized(request, env))) return json({ error: "unauthorized" }, 401);
  const cache = caches.default;
  const hit = await cache.match(CACHE_KEY);
  if (hit) return json(await hit.json());
  // Свежие события досчитываем прямо сейчас; большой хвост (первый перенос истории) разбирает
  // только cron — иначе частые открытия админки сорвали бы суточные лимиты.
  let p = await progress(env);
  if (p.max - p.done <= CHUNK) p = await rollup(env);
  if (p.done < p.max) return json({ error: "rebuilding", done: p.done, max: p.max }, 503);
  const body = await computeStats(env);
  ctx.waitUntil(cache.put(CACHE_KEY, new Response(JSON.stringify(body), {
    headers: { "content-type": "application/json", "cache-control": `public, max-age=${CACHE_SEC}` },
  })));
  return json(body);
}

const sum = (kind, as, extra = "") => `SUM(CASE WHEN kind = '${kind}'${extra} THEN n ELSE 0 END) ${as}`;

async function computeStats(env) {
  const now = Date.now();
  const today = Math.floor(now / DAY);
  const q = (sql, ...args) => env.DB.prepare(sql).bind(...args);
  const [playerRows, chapters, levels, recent, daily, dailyNew,
         chapterCountries, levelCountries, cohorts, activeDays, eventTypes] = await env.DB.batch([
    // Единственный проход по players: итоги, страны, языки и версии сворачиваются ниже.
    q(`SELECT COALESCE(country, '?') country, COALESCE(lang, '?') lang, platform,
         COALESCE(app_version, '?') ver, COUNT(*) n,
         SUM(first_seen >= ?1) new1, SUM(first_seen >= ?2) new7,
         SUM(last_seen >= ?1) active1, SUM(last_seen >= ?2) active7, SUM(last_seen >= ?3) active30
       FROM players GROUP BY 1, 2, 3, 4`, now - DAY, now - 7 * DAY, now - 30 * DAY),
    q(`SELECT a chapter, ${sum("cc", "players")}, ${sum("ch_start", "starts")},
         ${sum("ch_done", "completions")}, ${sum("ch_ad", "ad_unlocks")}
       FROM agg WHERE kind IN ('cc', 'ch_start', 'ch_done', 'ch_ad') GROUP BY a ORDER BY players DESC`),
    q(`SELECT a level, NULLIF(b, '') chapter, ${sum("ls", "started")}, ${sum("lc", "completed")}
       FROM agg WHERE kind IN ('ls', 'lc') GROUP BY a, b ORDER BY started DESC LIMIT 3000`),
    q(`SELECT e.ts, e.type, e.level, e.chapter, p.platform, p.country
       FROM events e LEFT JOIN players p ON p.iid = e.iid
       WHERE e.type != 'session' ORDER BY e.id DESC LIMIT 100`),
    // По дням (UTC) за 30 дней: сколько разных игроков что-то делали и сколько пришло новых.
    q(`SELECT CAST(a AS INTEGER) d, n FROM agg WHERE kind = 'day' AND CAST(a AS INTEGER) >= ?1 ORDER BY d`,
      today - 30),
    q(`SELECT first_seen / ${DAY} d, COUNT(*) n FROM players WHERE first_seen >= ?1 GROUP BY d ORDER BY d`,
      now - 30 * DAY),
    // Откуда игроки глав и эпизодов: разные игроки, начавшие / прошедшие, по странам.
    q(`SELECT a chapter, b k, n FROM agg WHERE kind = 'cc' ORDER BY n DESC LIMIT 2000`),
    q(`SELECT a level, b k, ${sum("ks", "started")}, ${sum("kc", "completed")}
       FROM agg WHERE kind IN ('ks', 'kc') GROUP BY a, b ORDER BY started DESC LIMIT 8000`),
    // Удержание: игроки, пришедшие в день c (UTC), и кто из них заходил ровно через k дней.
    q(`SELECT CAST(a AS INTEGER) c, ${sum("co_n", "n")},
         ${sum("co_k", "d1", " AND b = '1'")}, ${sum("co_k", "d3", " AND b = '3'")},
         ${sum("co_k", "d7", " AND b = '7'")}, ${sum("co_k", "d14", " AND b = '14'")},
         ${sum("co_k", "d30", " AND b = '30'")}, ${sum("co_b", "back")}
       FROM agg WHERE kind IN ('co_n', 'co_k', 'co_b') AND CAST(a AS INTEGER) >= ?1
       GROUP BY a ORDER BY c`, today - 60),
    // Как часто возвращаются: сколько разных дней игрок заходил в игру.
    q(`SELECT days, COUNT(*) n FROM (SELECT COUNT(*) days FROM f_day GROUP BY iid)
       GROUP BY days ORDER BY days`),
    // Реклама и мета (4.0): сколько раз и сколько разных игроков, всего и за 7 дней
    // (7 календарных дней UTC, включая сегодняшний).
    q(`SELECT a type, ${sum("ty", "n")}, ${sum("ty_p", "players")},
         ${sum("ty", "n7", " AND CAST(b AS INTEGER) >= ?1")}
       FROM agg WHERE kind IN ('ty', 'ty_p') GROUP BY a ORDER BY n DESC`, today - 6),
  ]);

  const FIELDS = ["new1", "new7", "active1", "active7", "active30"];
  const players = { total: 0, ios: 0, android: 0, new1: 0, new7: 0, active1: 0, active7: 0, active30: 0 };
  const byCountry = new Map(), byLang = new Map(), byVersion = new Map();
  const add = (map, k, n) => map.set(k, (map.get(k) || 0) + n);
  for (const r of playerRows.results) {
    players.total += r.n;
    if (r.platform === "ios") players.ios += r.n;
    if (r.platform === "android") players.android += r.n;
    for (const f of FIELDS) players[f] += r[f];
    add(byCountry, r.country, r.n);
    add(byLang, r.lang, r.n);
    add(byVersion, `${r.platform} ${r.ver}`, r.n);
  }
  const top = (map, limit) => [...map].map(([k, n]) => ({ k, n }))
    .sort((x, y) => y.n - x.n || (x.k < y.k ? -1 : 1)).slice(0, limit);

  return {
    generatedAt: now,
    players,
    chapters: chapters.results,
    levels: levels.results,
    countries: top(byCountry, 250),
    langs: top(byLang, Infinity),
    versions: top(byVersion, 10),
    recent: recent.results,
    daily: daily.results,
    dailyNew: dailyNew.results,
    chapterCountries: chapterCountries.results,
    levelCountries: levelCountries.results,
    cohorts: cohorts.results,
    activeDays: activeDays.results,
    eventTypes: eventTypes.results,
  };
}
