// Sand Guardian API. Rules: the client never sets balances; scores are sanity-checked;
// purchases grant nothing until real store verification is added.
const J = (body, status = 200) => new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*', 'access-control-allow-headers': 'authorization, content-type', 'access-control-allow-methods': 'GET, POST, OPTIONS' } });
const now = () => Math.floor(Date.now() / 1000);
const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
const sha = async (s) => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
const rand = (n) => hex(crypto.getRandomValues(new Uint8Array(n)));
const cleanName = (s) => String(s || '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, 20);
const int = (v) => (Number.isInteger(v) ? v : null);

const LINK_TRIES = 5, LINK_WINDOW = 900; // wrong account codes allowed per network address in 15 minutes
const CODE_LETTERS = 'ABCDEFGHJKLMNPQRSTUVWXYZ'; // no I or O: they read like 1 and 0
const newCode = () => { const b = crypto.getRandomValues(new Uint32Array(6)); let c = ''; for (let i = 0; i < 3; i++) c += CODE_LETTERS[b[i] % CODE_LETTERS.length]; for (let i = 3; i < 6; i++) c += String(b[i] % 10); return c; };
async function ensureCode(env, me) {
  if (me.code) return me.code;
  for (let i = 0; i < 8; i++) {
    const c = newCode();
    try { const r = await env.DB.prepare("UPDATE players SET code = ? WHERE id = ? AND code = ''").bind(c, me.id).run(); if (r.meta.changes) return c; return (await env.DB.prepare('SELECT code FROM players WHERE id = ?').bind(me.id).first()).code; } catch { /* code already taken: try another */ }
  }
  return '';
}
// Boss challenge: one event every 5 days, id "boss-<cycle>", same cycle maths as the game.
const BOSS_PERIOD = 5 * 86400, BOSS_SECONDS = 90, BOSS_MAX_DPS = 200000;
// One fight can move rank points by at most this much. There is no daily cap: the player may fight as often as they like.
const BOSS_RP_GAIN = 45, BOSS_RP_LOSS = 20;
const bossNow = () => { const c = Math.floor(Date.now() / 1000 / BOSS_PERIOD); return { id: 'boss-' + c, starts: c * BOSS_PERIOD, ends: (c + 1) * BOSS_PERIOD }; };
// A long-lived cookie remembers the device's account, so if the browser empties the game's saved data the account still comes back by itself.
const cookieFor = (token) => 'sg=' + token + '; Max-Age=31536000; Path=/; Secure; HttpOnly; SameSite=Lax';
const withCookie = (res, token) => { res.headers.append('set-cookie', cookieFor(token)); return res; };
const REPORTS_TO_HIDE = 3;
const RANK_DAY_CAP = 3000; // most season points one player can gain in a day
const seasonNow = () => new Date().toISOString().slice(0, 7);
const country = (req) => { const c = (req.cf && req.cf.country) || 'XX'; return /^[A-Z]{2}$/.test(c) ? c : 'XX'; };

async function auth(req, env) {
  const m = /^Bearer ([0-9a-f]{64})$/.exec(req.headers.get('authorization') || '');
  if (!m) return null;
  const h = await sha(m[1]);
  // The first device's token lives on the player row; devices linked later with the account code get a session row.
  const p = (await env.DB.prepare('SELECT id, name, is_admin, code FROM players WHERE token_hash = ?').bind(h).first())
    || (await env.DB.prepare('SELECT p.id, p.name, p.is_admin, p.code FROM sessions s JOIN players p ON p.id = s.player_id WHERE s.token_hash = ?').bind(h).first());
  if (p) await env.DB.prepare('UPDATE players SET last_seen = ? WHERE id = ?').bind(now(), p.id).run();
  return p;
}
async function body(req) { try { const b = await req.json(); return b && typeof b === 'object' ? b : {}; } catch { return {}; } }

async function video(req, env) {
  const r = await env.ASSETS.fetch(new Request(new URL(req.url).toString(), { method: 'GET' }));
  if (!r.ok) return r;
  const buf = await r.arrayBuffer(), size = buf.byteLength, h = { 'content-type': 'video/mp4', 'accept-ranges': 'bytes', 'cache-control': 'public, max-age=86400' };
  const m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.get('range') || '');
  if (!m || (m[1] === '' && m[2] === '')) return new Response(req.method === 'HEAD' ? null : buf, { status: 200, headers: { ...h, 'content-length': String(size) } });
  let a = m[1] === '' ? size - Number(m[2]) : Number(m[1]), b = m[1] === '' || m[2] === '' ? size - 1 : Math.min(size - 1, Number(m[2]));
  if (a < 0) a = 0;
  if (a > b || a >= size) return new Response(null, { status: 416, headers: { ...h, 'content-range': 'bytes */' + size } });
  return new Response(req.method === 'HEAD' ? null : buf.slice(a, b + 1), { status: 206, headers: { ...h, 'content-range': 'bytes ' + a + '-' + b + '/' + size, 'content-length': String(b - a + 1) } });
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url), path = url.pathname, method = req.method;
    // Static files do not answer partial (Range) requests, and Safari will not play a video without them, so videos come through here.
    if (path.startsWith('/img/') && path.endsWith('.mp4') && env.ASSETS) return video(req, env);
    if (method === 'OPTIONS') return J({});
    try {
      if (method === 'GET' && path === '/health') { await env.DB.prepare('SELECT 1').first(); return J({ ok: true }); }

      if (method === 'POST' && path === '/v1/register') {
        const b = await body(req), id = rand(8), token = rand(32), t = now();
        await env.DB.batch([
          env.DB.prepare('INSERT INTO players (id, token_hash, name, created_at, last_seen) VALUES (?,?,?,?,?)').bind(id, await sha(token), cleanName(b.name), t, t),
          env.DB.prepare('INSERT INTO wallets (player_id, coins, gems, updated_at) VALUES (?,0,0,?)').bind(id, t),
        ]);
        return withCookie(J({ id, token }, 201), token); // the token is shown once; the game keeps it on the device
      }

      if (method === 'GET' && path === '/v1/leaderboard') {
        const ev = url.searchParams.get('event') || '';
        const r = await env.DB.prepare('SELECT p.name, s.damage FROM scores s JOIN players p ON p.id = s.player_id WHERE s.event_id = ? ORDER BY s.damage DESC, s.updated_at ASC LIMIT 50').bind(ev).all();
        return J({ event: ev, top: r.results.map((x, i) => ({ rank: i + 1, name: x.name || 'لاعب', damage: x.damage })) });
      }

      if (method === 'GET' && path.startsWith('/v1/avatar/')) {
        const id = path.slice(11);
        const r = /^[0-9a-f]{16}$/.test(id) ? await env.DB.prepare('SELECT avatar FROM players WHERE id = ? AND photo_hidden = 0').bind(id).first() : null;
        if (!r || !r.avatar) return J({ error: 'not_found' }, 404);
        const bin = atob(r.avatar.slice(r.avatar.indexOf(',') + 1)), buf = new Uint8Array(bin.length);
        for (let i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i);
        return new Response(buf, { headers: { 'content-type': 'image/jpeg', 'cache-control': 'public, max-age=300', 'x-content-type-options': 'nosniff' } });
      }

      if (method === 'POST' && path === '/v1/link') {
        // Enter an account code on a new device or browser: returns a fresh token for that account.
        const b = await body(req), code = String(b.code || '').toUpperCase().replace(/[^A-Z0-9]/g, ''), ip = req.headers.get('cf-connecting-ip') || 'local', t = now();
        await env.DB.prepare('DELETE FROM link_tries WHERE at < ?').bind(t - LINK_WINDOW).run();
        const tries = (await env.DB.prepare('SELECT COUNT(*) AS c FROM link_tries WHERE ip = ?').bind(ip).first()).c;
        if (tries >= LINK_TRIES) return J({ error: 'too_many_tries' }, 429);
        const p = /^[A-Z]{3}[0-9]{3}$/.test(code) ? await env.DB.prepare('SELECT id FROM players WHERE code = ?').bind(code).first() : null;
        if (!p) { await env.DB.prepare('INSERT INTO link_tries (ip, at) VALUES (?,?)').bind(ip, t).run(); return J({ error: 'wrong_code', left: LINK_TRIES - tries - 1 }, 404); }
        const token = rand(32);
        await env.DB.prepare('INSERT INTO sessions (token_hash, player_id, created_at) VALUES (?,?,?)').bind(await sha(token), p.id, t).run();
        // The throwaway account this device made on first open is removed if it never did anything.
        const old = await auth(req, env);
        if (old && old.id !== p.id) {
          const used = await env.DB.prepare("SELECT (SELECT COUNT(*) FROM season_ranks WHERE player_id = ?1) + (SELECT COUNT(*) FROM reports WHERE reporter_id = ?1 OR target_id = ?1) + (SELECT COUNT(*) FROM purchases WHERE player_id = ?1) + (SELECT COUNT(*) FROM scores WHERE player_id = ?1) + (SELECT COUNT(*) FROM sessions WHERE player_id = ?1) + (SELECT length(avatar) + is_admin FROM players WHERE id = ?1) AS n").bind(old.id).first();
          if (used && used.n === 0) await env.DB.batch([env.DB.prepare('DELETE FROM wallets WHERE player_id = ?').bind(old.id), env.DB.prepare('DELETE FROM players WHERE id = ?').bind(old.id)]);
        }
        return withCookie(J({ id: p.id, token }), token);
      }

      if (method === 'GET' && path === '/v1/session') {
        // Used only when the game finds no saved account on this device: the cookie, if it survived, gives the account back.
        const m = /(?:^|;\s*)sg=([0-9a-f]{64})/.exec(req.headers.get('cookie') || '');
        if (!m) return J({ error: 'no_session' }, 404);
        const h = await sha(m[1]);
        const p = (await env.DB.prepare('SELECT id FROM players WHERE token_hash = ?').bind(h).first()) || (await env.DB.prepare('SELECT player_id AS id FROM sessions WHERE token_hash = ?').bind(h).first());
        if (!p) return J({ error: 'no_session' }, 404);
        return J({ id: p.id, token: m[1] });
      }

      const me = await auth(req, env);
      if (!me) return J({ error: 'unauthorized' }, 401);

      if (method === 'GET' && path === '/v1/me') {
        const w = await env.DB.prepare('SELECT coins, gems FROM wallets WHERE player_id = ?').bind(me.id).first();
        const av = await env.DB.prepare('SELECT avatar FROM players WHERE id = ?').bind(me.id).first();
        return withCookie(J({ id: me.id, name: me.name, coins: w?.coins ?? 0, gems: w?.gems ?? 0, admin: !!me.is_admin, code: await ensureCode(env, me), image: url.searchParams.get('image') === '1' ? (av?.avatar || '') : undefined, hasImage: !!(av && av.avatar) }), (/^Bearer ([0-9a-f]{64})$/.exec(req.headers.get('authorization') || '') || [])[1] || '');
      }

      if (method === 'POST' && path === '/v1/name') {
        const n = cleanName((await body(req)).name);
        if (!n) return J({ error: 'bad_name' }, 400);
        await env.DB.prepare('UPDATE players SET name = ? WHERE id = ?').bind(n, me.id).run();
        return J({ name: n });
      }

      if (method === 'POST' && path === '/v1/score') {
        const b = await body(req), damage = int(b.damage), seconds = int(b.seconds), t = now();
        const ev = await env.DB.prepare('SELECT * FROM events WHERE id = ?').bind(String(b.event || '')).first();
        if (!ev) return J({ error: 'no_event' }, 404);
        if (t < ev.starts_at || t > ev.ends_at) return J({ error: 'event_closed' }, 409);
        if (damage === null || seconds === null || damage < 0 || seconds < 1 || seconds > ev.max_seconds || damage > seconds * ev.max_dps) return J({ error: 'score_rejected' }, 422);
        await env.DB.prepare('INSERT INTO scores (event_id, player_id, damage, seconds, updated_at) VALUES (?,?,?,?,?) ON CONFLICT(event_id, player_id) DO UPDATE SET damage = excluded.damage, seconds = excluded.seconds, updated_at = excluded.updated_at WHERE excluded.damage > scores.damage').bind(ev.id, me.id, damage, seconds, t).run();
        const best = await env.DB.prepare('SELECT damage FROM scores WHERE event_id = ? AND player_id = ?').bind(ev.id, me.id).first();
        return J({ best: best.damage });
      }

      if (method === 'POST' && path === '/v1/avatar') {
        // A small square JPEG made by the game (128x128). Empty string removes the photo.
        const img = String((await body(req)).image || '');
        if (img && (img.length > 40000 || !/^data:image\/jpeg;base64,[A-Za-z0-9+/]+=*$/.test(img))) return J({ error: 'bad_image' }, 422);
        // A photo hidden by reports stays hidden after a new upload, marked 2 = waiting for the owner's review.
        await env.DB.prepare('UPDATE players SET avatar = ?, avatar_at = ?, photo_hidden = CASE WHEN photo_hidden > 0 AND ? THEN 2 ELSE photo_hidden END WHERE id = ?').bind(img, now(), img ? 1 : 0, me.id).run();
        const h = await env.DB.prepare('SELECT photo_hidden FROM players WHERE id = ?').bind(me.id).first();
        return J({ ok: true, hidden: !!(h && h.photo_hidden) });
      }

      if (method === 'GET' && path.startsWith('/v1/player/')) {
        const id = path.slice(11), season = seasonNow();
        const p = /^[0-9a-f]{16}$/.test(id) ? await env.DB.prepare('SELECT id, name, stats, avatar_at, photo_hidden, name_hidden, (length(avatar) > 0) AS has_av FROM players WHERE id = ?').bind(id).first() : null;
        if (!p) return J({ error: 'not_found' }, 404);
        const r = await env.DB.prepare('SELECT points, look, region FROM season_ranks WHERE season = ? AND player_id = ?').bind(season, id).first();
        let rank = null;
        if (r && r.points > 0) rank = (await env.DB.prepare('SELECT COUNT(*) AS c FROM season_ranks WHERE season = ? AND points > ?').bind(season, r.points).first()).c + 1;
        let stats = {}; try { stats = JSON.parse(p.stats || '{}'); } catch { stats = {}; }
        return J({ id: p.id, name: p.name_hidden ? 'لاعب' : (p.name || 'لاعب'), look: r ? r.look : '', av: p.has_av && !p.photo_hidden ? p.avatar_at : 0, stats, points: r ? r.points : 0, rank, region: r ? r.region : '', me: p.id === me.id });
      }

      if (path === '/v1/save') {
        // Cloud copy of the player's progress, so entering the account code on any device brings everything back.
        if (method === 'GET') {
          const r = await env.DB.prepare('SELECT data, updated_at FROM saves WHERE player_id = ?').bind(me.id).first();
          return J({ data: r ? r.data : '', updated_at: r ? r.updated_at : 0 });
        }
        if (method === 'POST') {
          const d = (await body(req)).data;
          if (typeof d !== 'string' || d.length < 2 || d.length > 400000) return J({ error: 'bad_save' }, 422);
          try { const o = JSON.parse(d); if (!o || typeof o !== 'object' || typeof o['sg-prog'] !== 'string') throw 0; } catch { return J({ error: 'bad_save' }, 422); }
          await env.DB.prepare('INSERT INTO saves (player_id, data, updated_at) VALUES (?,?,?) ON CONFLICT(player_id) DO UPDATE SET data = excluded.data, updated_at = excluded.updated_at').bind(me.id, d, now()).run();
          return J({ ok: true });
        }
      }

      if (method === 'POST' && path === '/v1/boss/score') {
        const b = await body(req), ev = bossNow(), damage = int(b.damage), seconds = int(b.seconds), t = now(), region = country(req);
        // A fight that started just before the boss changed still counts for the boss it was fought against.
        const evId = String(b.event || ''), prevId = 'boss-' + (Number(ev.id.slice(5)) - 1), late = evId === prevId && Date.now() / 1000 - ev.starts < 180;
        if (evId !== ev.id && !late) return J({ error: 'event_closed', event: ev.id }, 409);
        if (late) { ev.id = prevId; ev.ends = ev.starts; ev.starts = ev.starts - BOSS_PERIOD; }
        if (damage === null || seconds === null || damage < 0 || seconds < 1 || seconds > BOSS_SECONDS + 5 || damage > seconds * BOSS_MAX_DPS) return J({ error: 'score_rejected' }, 422);
        await env.DB.prepare('INSERT OR IGNORE INTO events (id, name, starts_at, ends_at, max_dps, max_seconds) VALUES (?,?,?,?,?,?)').bind(ev.id, 'boss challenge', ev.starts, ev.ends, BOSS_MAX_DPS, BOSS_SECONDS + 5).run();
        await env.DB.prepare('INSERT INTO scores (event_id, player_id, damage, seconds, updated_at, region) VALUES (?,?,?,?,?,?) ON CONFLICT(event_id, player_id) DO UPDATE SET damage = excluded.damage, seconds = excluded.seconds, updated_at = excluded.updated_at, region = excluded.region WHERE excluded.damage > scores.damage').bind(ev.id, me.id, damage, seconds, t, region).run();
        const best = await env.DB.prepare('SELECT damage FROM scores WHERE event_id = ? AND player_id = ?').bind(ev.id, me.id).first();
        // Rank points: the game works out the change for one fight; the server keeps the running total and refuses impossible changes.
        let rp = null;
        const gain = int(b.gain);
        if (gain !== null) {
          const day = Math.floor(Date.now() / 86400000), row = await env.DB.prepare('SELECT rp, day, day_gain FROM boss_rank WHERE player_id = ?').bind(me.id).first();
          const used = row && row.day === day ? row.day_gain : 0;
          let g = Math.max(-BOSS_RP_LOSS, Math.min(BOSS_RP_GAIN, gain));
          rp = Math.max(0, (row ? row.rp : 0) + g);
          await env.DB.prepare('INSERT INTO boss_rank (player_id, rp, region, day, day_gain, matches, updated_at) VALUES (?,?,?,?,?,1,?) ON CONFLICT(player_id) DO UPDATE SET rp = excluded.rp, region = excluded.region, day = excluded.day, day_gain = excluded.day_gain, matches = boss_rank.matches + 1, updated_at = excluded.updated_at').bind(me.id, rp, region, day, used + Math.max(0, g), t).run();
        }
        return J({ event: ev.id, best: best.damage, rp });
      }

      if (method === 'GET' && path === '/v1/boss/rank') {
        // type=event: best damage on the current boss. type=tier: rank points. scope=region keeps only players from the caller's country.
        const ev = bossNow(), tier = url.searchParams.get('type') === 'tier', reg = url.searchParams.get('scope') === 'region';
        const cols = 'p.id, p.name, p.avatar_at, p.photo_hidden, p.name_hidden, (length(p.avatar) > 0) AS has_av';
        const mine = tier
          ? await env.DB.prepare('SELECT rp AS v, region FROM boss_rank WHERE player_id = ?').bind(me.id).first()
          : await env.DB.prepare('SELECT damage AS v, region FROM scores WHERE event_id = ? AND player_id = ?').bind(ev.id, me.id).first();
        const region = (mine && mine.region) || country(req);
        const top = tier
          ? await env.DB.prepare('SELECT ' + cols + ', r.rp AS v FROM boss_rank r JOIN players p ON p.id = r.player_id WHERE r.rp > 0' + (reg ? ' AND r.region = ?' : '') + ' ORDER BY r.rp DESC, r.updated_at ASC LIMIT 100').bind(...(reg ? [region] : [])).all()
          : await env.DB.prepare('SELECT ' + cols + ', s.damage AS v FROM scores s JOIN players p ON p.id = s.player_id WHERE s.event_id = ? AND s.damage > 0' + (reg ? ' AND s.region = ?' : '') + ' ORDER BY s.damage DESC, s.updated_at ASC LIMIT 100').bind(...(reg ? [ev.id, region] : [ev.id])).all();
        let meOut = null;
        if (mine && mine.v > 0) {
          const above = tier
            ? await env.DB.prepare('SELECT COUNT(*) AS c FROM boss_rank WHERE rp > ?' + (reg ? ' AND region = ?' : '')).bind(...(reg ? [mine.v, region] : [mine.v])).first()
            : await env.DB.prepare('SELECT COUNT(*) AS c FROM scores WHERE event_id = ? AND damage > ?' + (reg ? ' AND region = ?' : '')).bind(...(reg ? [ev.id, mine.v, region] : [ev.id, mine.v])).first();
          meOut = { rank: above.c + 1, value: mine.v };
        }
        return J({ event: ev.id, ends: ev.ends, type: tier ? 'tier' : 'event', scope: reg ? 'region' : 'world', region, top: top.results.map((x, i) => ({ rank: i + 1, id: x.id, name: x.name_hidden ? 'لاعب' : (x.name || 'لاعب'), value: x.v, look: '', av: x.has_av && !x.photo_hidden ? x.avatar_at : 0, me: x.id === me.id })), me: meOut });
      }

      if (path.startsWith('/v1/admin/')) {
        if (!me.is_admin) return J({ error: 'forbidden' }, 403);
        if (method === 'GET' && path === '/v1/admin/reports') {
          const r = await env.DB.prepare("SELECT p.id, p.name, p.avatar, p.photo_hidden, p.name_hidden, (SELECT COUNT(*) FROM reports x WHERE x.target_id = p.id AND x.reason = 'photo') AS photo, (SELECT COUNT(*) FROM reports x WHERE x.target_id = p.id AND x.reason = 'name') AS nm, (SELECT COUNT(*) FROM reports x WHERE x.target_id = p.id AND x.reason = 'cheat') AS cheat, (SELECT COUNT(*) FROM reports x WHERE x.target_id = p.id AND x.reason = 'other') AS other FROM players p WHERE p.photo_hidden > 0 OR p.name_hidden > 0 OR p.id IN (SELECT target_id FROM reports) ORDER BY (SELECT MAX(created_at) FROM reports x WHERE x.target_id = p.id) DESC LIMIT 50").all();
          return J({ players: r.results.map((x) => ({ id: x.id, name: x.name || 'لاعب', image: x.avatar || '', photoHidden: x.photo_hidden, nameHidden: x.name_hidden, reports: { photo: x.photo, name: x.nm, cheat: x.cheat, other: x.other } })) });
        }
        if (method === 'POST' && path === '/v1/admin/action') {
          const b = await body(req), target = String(b.target || ''), act = String(b.action || '');
          if (!/^[0-9a-f]{16}$/.test(target)) return J({ error: 'bad_request' }, 400);
          const run = (sql, ...a) => env.DB.prepare(sql).bind(...a).run();
          if (act === 'show_photo') { await run('UPDATE players SET photo_hidden = 0 WHERE id = ?', target); await run("DELETE FROM reports WHERE target_id = ? AND reason = 'photo'", target); }
          else if (act === 'delete_photo') { await run("UPDATE players SET avatar = '', photo_hidden = 0 WHERE id = ?", target); await run("DELETE FROM reports WHERE target_id = ? AND reason = 'photo'", target); }
          else if (act === 'show_name') { await run('UPDATE players SET name_hidden = 0 WHERE id = ?', target); await run("DELETE FROM reports WHERE target_id = ? AND reason = 'name'", target); }
          else if (act === 'hide_name') await run('UPDATE players SET name_hidden = 1 WHERE id = ?', target);
          else if (act === 'reset_points') await run('UPDATE season_ranks SET points = 0, day_gain = 0 WHERE season = ? AND player_id = ?', seasonNow(), target);
          else if (act === 'clear') await run('DELETE FROM reports WHERE target_id = ?', target);
          else return J({ error: 'bad_action' }, 400);
          return J({ ok: true });
        }
        return J({ error: 'not_found' }, 404);
      }

      if (method === 'POST' && path === '/v1/report') {
        const b = await body(req), target = String(b.target || ''), reason = String(b.reason || '');
        if (!['photo', 'name', 'cheat', 'other'].includes(reason) || !/^[0-9a-f]{16}$/.test(target) || target === me.id) return J({ error: 'bad_request' }, 400);
        if (!(await env.DB.prepare('SELECT id FROM players WHERE id = ?').bind(target).first())) return J({ error: 'not_found' }, 404);
        await env.DB.prepare('INSERT OR IGNORE INTO reports (reporter_id, target_id, reason, created_at) VALUES (?,?,?,?)').bind(me.id, target, reason, now()).run();
        // Three different players reporting the same thing hides it until the owner reviews it.
        if (reason === 'photo' || reason === 'name') {
          const c = (await env.DB.prepare('SELECT COUNT(*) AS c FROM reports WHERE target_id = ? AND reason = ?').bind(target, reason).first()).c;
          if (c >= REPORTS_TO_HIDE) await env.DB.prepare('UPDATE players SET ' + (reason === 'photo' ? 'photo_hidden = MAX(photo_hidden, 1)' : 'name_hidden = 1') + ' WHERE id = ?').bind(target).run();
        }
        return J({ ok: true });
      }

      if (method === 'POST' && path === '/v1/rank') {
        // Season points come from the device, so the server only lets them grow, and only up to a daily cap.
        const b = await body(req), pts = int(b.points), t = now(), day = Math.floor(t / 86400), season = seasonNow();
        if (String(b.season || '') !== season) return J({ error: 'season_closed', season }, 409);
        if (pts === null || pts < 0) return J({ error: 'bad_points' }, 422);
        const region = country(req), look = /^[a-z]{1,12}$/.test(String(b.look || '')) ? String(b.look) : '';
        if (b.stats && typeof b.stats === 'object') {
          const n = (v) => Math.max(0, Math.min(1e9, Math.floor(Number(v) || 0)));
          await env.DB.prepare('UPDATE players SET stats = ? WHERE id = ?').bind(JSON.stringify({ r: n(b.stats.r), w: n(b.stats.w), k: n(b.stats.k), lv: n(b.stats.lv) }), me.id).run();
        }
        const row = await env.DB.prepare('SELECT points, day, day_gain, look FROM season_ranks WHERE season = ? AND player_id = ?').bind(season, me.id).first();
        const used = row && row.day === day ? row.day_gain : 0, have = row ? row.points : 0;
        const add = Math.max(0, Math.min(pts - have, RANK_DAY_CAP - used));
        if (!row) await env.DB.prepare('INSERT INTO season_ranks (season, player_id, points, region, day, day_gain, updated_at, look) VALUES (?,?,?,?,?,?,?,?)').bind(season, me.id, add, region, day, add, t, look).run();
        else if (add > 0) await env.DB.prepare('UPDATE season_ranks SET points = ?, region = ?, day = ?, day_gain = ?, updated_at = ?, look = ? WHERE season = ? AND player_id = ?').bind(have + add, region, day, used + add, t, look || row.look || '', season, me.id).run();
        else if (look) await env.DB.prepare('UPDATE season_ranks SET look = ? WHERE season = ? AND player_id = ?').bind(look, season, me.id).run();
        return J({ season, points: have + add });
      }

      if (method === 'GET' && path === '/v1/rank') {
        const season = seasonNow(), scope = url.searchParams.get('scope') === 'region' ? 'region' : 'world';
        const mine = await env.DB.prepare('SELECT points, region FROM season_ranks WHERE season = ? AND player_id = ?').bind(season, me.id).first();
        const region = mine ? mine.region : country(req), reg = scope === 'region';
        const top = await env.DB.prepare('SELECT r.player_id, p.name, r.points, r.look, p.avatar_at, p.photo_hidden, p.name_hidden, (length(p.avatar) > 0) AS has_av FROM season_ranks r JOIN players p ON p.id = r.player_id WHERE r.season = ?' + (reg ? ' AND r.region = ?' : '') + ' AND r.points > 0 ORDER BY r.points DESC, r.updated_at ASC LIMIT 100').bind(...(reg ? [season, region] : [season])).all();
        let meOut = null;
        if (mine && mine.points > 0) {
          const above = await env.DB.prepare('SELECT COUNT(*) AS c FROM season_ranks WHERE season = ?' + (reg ? ' AND region = ?' : '') + ' AND points > ?').bind(...(reg ? [season, region, mine.points] : [season, mine.points])).first();
          meOut = { rank: above.c + 1, points: mine.points };
        }
        return J({ season, scope, region, top: top.results.map((x, i) => ({ rank: i + 1, id: x.player_id, name: x.name_hidden ? 'لاعب' : (x.name || 'لاعب'), points: x.points, look: x.look || '', av: x.has_av && !x.photo_hidden ? x.avatar_at : 0, me: x.player_id === me.id })), me: meOut });
      }

      if (method === 'POST' && path === '/v1/purchase') {
        // Recorded as pending only. Nothing is granted until Apple/Google receipt verification is built.
        const b = await body(req), platform = String(b.platform || ''), product = String(b.product || '').slice(0, 64), receipt = String(b.receipt || '');
        if (!['apple', 'google'].includes(platform) || !product || receipt.length < 8 || receipt.length > 8192) return J({ error: 'bad_request' }, 400);
        const r = await env.DB.prepare("INSERT OR IGNORE INTO purchases (player_id, platform, product_id, receipt_ref, status, created_at) VALUES (?,?,?,?, 'pending', ?)").bind(me.id, platform, product, await sha(receipt), now()).run();
        return J({ status: 'pending', duplicate: r.meta.changes === 0 }, 202);
      }

      return J({ error: 'not_found' }, 404);
    } catch (e) {
      console.error(e);
      return J({ error: 'server_error' }, 500);
    }
  },
};
