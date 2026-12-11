-- Sand Guardian backend schema (D1 / SQLite)
CREATE TABLE IF NOT EXISTS players (
  id TEXT PRIMARY KEY,
  token_hash TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL DEFAULT '',
  created_at INTEGER NOT NULL,
  last_seen INTEGER NOT NULL,
  avatar TEXT NOT NULL DEFAULT '',
  avatar_at INTEGER NOT NULL DEFAULT 0,
  stats TEXT NOT NULL DEFAULT '',
  photo_hidden INTEGER NOT NULL DEFAULT 0,
  name_hidden INTEGER NOT NULL DEFAULT 0,
  is_admin INTEGER NOT NULL DEFAULT 0,
  code TEXT NOT NULL DEFAULT ''
);
CREATE UNIQUE INDEX IF NOT EXISTS players_code ON players(code) WHERE code != '';
CREATE TABLE IF NOT EXISTS wallets (
  player_id TEXT PRIMARY KEY REFERENCES players(id),
  coins INTEGER NOT NULL DEFAULT 0 CHECK (coins >= 0),
  gems INTEGER NOT NULL DEFAULT 0 CHECK (gems >= 0),
  updated_at INTEGER NOT NULL
);
-- every balance change is written here; balances are never set by the client
CREATE TABLE IF NOT EXISTS ledger (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  player_id TEXT NOT NULL REFERENCES players(id),
  currency TEXT NOT NULL CHECK (currency IN ('coins','gems')),
  delta INTEGER NOT NULL,
  reason TEXT NOT NULL,
  ref TEXT,
  created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS ledger_player ON ledger(player_id, created_at);
CREATE TABLE IF NOT EXISTS purchases (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  player_id TEXT NOT NULL REFERENCES players(id),
  platform TEXT NOT NULL CHECK (platform IN ('apple','google')),
  product_id TEXT NOT NULL,
  receipt_ref TEXT NOT NULL UNIQUE,
  status TEXT NOT NULL CHECK (status IN ('pending','verified','rejected')),
  created_at INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS events (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  starts_at INTEGER NOT NULL,
  ends_at INTEGER NOT NULL,
  max_dps INTEGER NOT NULL DEFAULT 50000,
  max_seconds INTEGER NOT NULL DEFAULT 900
);
-- one row per player per event: best damage only
CREATE TABLE IF NOT EXISTS scores (
  event_id TEXT NOT NULL REFERENCES events(id),
  player_id TEXT NOT NULL REFERENCES players(id),
  damage INTEGER NOT NULL,
  seconds INTEGER NOT NULL,
  updated_at INTEGER NOT NULL,
  region TEXT NOT NULL DEFAULT 'XX',
  PRIMARY KEY (event_id, player_id)
);
CREATE INDEX IF NOT EXISTS scores_rank ON scores(event_id, damage DESC);

-- royal path season ranking: one row per player per season (season = UTC month, e.g. 2026-12)
CREATE TABLE IF NOT EXISTS season_ranks (
  season TEXT NOT NULL,
  player_id TEXT NOT NULL REFERENCES players(id),
  points INTEGER NOT NULL,
  region TEXT NOT NULL DEFAULT 'XX',
  day INTEGER NOT NULL DEFAULT 0,
  day_gain INTEGER NOT NULL DEFAULT 0,
  updated_at INTEGER NOT NULL,
  look TEXT NOT NULL DEFAULT '',
  PRIMARY KEY (season, player_id)
);
CREATE INDEX IF NOT EXISTS season_ranks_world ON season_ranks(season, points DESC);
CREATE INDEX IF NOT EXISTS season_ranks_region ON season_ranks(season, region, points DESC);

-- player photo, public stats and reports (added after the first release; on an existing database run the ALTERs once)
-- ALTER TABLE players ADD COLUMN avatar TEXT NOT NULL DEFAULT '';
-- ALTER TABLE players ADD COLUMN avatar_at INTEGER NOT NULL DEFAULT 0;
-- ALTER TABLE players ADD COLUMN stats TEXT NOT NULL DEFAULT '';
-- ALTER TABLE players ADD COLUMN photo_hidden INTEGER NOT NULL DEFAULT 0;
-- ALTER TABLE players ADD COLUMN name_hidden INTEGER NOT NULL DEFAULT 0;
CREATE TABLE IF NOT EXISTS reports (
  reporter_id TEXT NOT NULL REFERENCES players(id),
  target_id TEXT NOT NULL REFERENCES players(id),
  reason TEXT NOT NULL,
  created_at INTEGER NOT NULL,
  PRIMARY KEY (reporter_id, target_id, reason)
);
CREATE INDEX IF NOT EXISTS reports_target ON reports(target_id, reason);

-- account code (3 letters + 3 digits) links more devices to one account; each linked device gets a session
CREATE TABLE IF NOT EXISTS sessions (token_hash TEXT PRIMARY KEY, player_id TEXT NOT NULL REFERENCES players(id), created_at INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS link_tries (ip TEXT NOT NULL, at INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS link_tries_ip ON link_tries(ip, at);

-- cloud copy of each player's progress (restored when the account code is entered on another device)
CREATE TABLE IF NOT EXISTS saves (player_id TEXT PRIMARY KEY REFERENCES players(id), data TEXT NOT NULL, updated_at INTEGER NOT NULL);

-- Boss challenge rank points (5 divisions per tier, 100 points each) and the country used for local rankings.
CREATE TABLE IF NOT EXISTS boss_rank (player_id TEXT PRIMARY KEY REFERENCES players(id), rp INTEGER NOT NULL DEFAULT 0, region TEXT NOT NULL DEFAULT 'XX', day INTEGER NOT NULL DEFAULT 0, day_gain INTEGER NOT NULL DEFAULT 0, matches INTEGER NOT NULL DEFAULT 0, updated_at INTEGER NOT NULL);
