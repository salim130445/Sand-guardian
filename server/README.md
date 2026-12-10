# Sand Guardian backend

Cloudflare Worker (`src/index.js`) + D1 database `sand-guardian-db` (`schema.sql`, already applied).

Cloudflare build settings: root directory `server`, deploy command `npx wrangler deploy`.

Endpoints: `GET /health`, `POST /v1/register`, `GET /v1/me`, `POST /v1/name`, `POST /v1/score`,
`GET /v1/leaderboard?event=ID`, `POST /v1/purchase` (recorded as pending; grants nothing until
Apple/Google receipt verification is built).

Rules: the client never sets balances; every balance change goes through `ledger`; scores are
rejected if damage is above `seconds * max_dps` of the event. The game does not call this API yet.

First deployed 2026-12-10.
Builds: connected to GitHub (main, path server).
