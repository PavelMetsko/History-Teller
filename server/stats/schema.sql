-- Статистика игроков History Teller (D1). Игрок — анонимный ID установки, без личных данных.
CREATE TABLE IF NOT EXISTS players (
  iid         TEXT PRIMARY KEY,   -- случайный UUID установки
  platform    TEXT NOT NULL,      -- ios | android
  app_version TEXT,
  lang        TEXT,
  country     TEXT,               -- из Cloudflare (request.cf.country), не от клиента
  first_seen  INTEGER NOT NULL,   -- unix ms
  last_seen   INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS players_first_seen ON players(first_seen);

CREATE TABLE IF NOT EXISTS events (
  id      INTEGER PRIMARY KEY AUTOINCREMENT,
  iid     TEXT NOT NULL,
  ts      INTEGER NOT NULL,       -- время сервера, unix ms
  type    TEXT NOT NULL,          -- session | level_start | level_complete | ad_unlock
  level   TEXT,
  chapter TEXT
);
-- Индексов у events нет: сводка читает не события, а накопительные итоги (f_level, f_day, f_type,
-- agg, meta). Эти таблицы создаёт сам воркер при первом запуске — см. SCHEMA в worker.js.
