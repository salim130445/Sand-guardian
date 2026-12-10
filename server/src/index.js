// Sand Guardian API. Rules: the client never sets balances; scores are sanity-checked;
// purchases grant nothing until real store verification is added.
const J = (body, status = 200) => new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*', 'access-control-allow-headers': 'authorization, content-type', 'access-control-allow-methods': 'GET, POST, OPTIONS' } });
const now = () => Math.floor(Date.now() / 1000);
const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
const sha = async (s) => hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));
const rand = (n) => hex(crypto.getRandomValues(new Uint8Array(n)));
const cleanName = (s) => String(s || '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, 20);
const int = (v) => (Number.isInteger(v) ? v : null);

async function auth(req, env) {
  const m = /^Bearer ([0-9a-f]{64})$/.exec(req.headers.get('authorization') || '');
  if (!m) return null;
  const p = await env.DB.prepare('SELECT id, name FROM players WHERE token_hash = ?').bind(await sha(m[1])).first();
  if (p) await env.DB.prepare('UPDATE players SET last_seen = ? WHERE id = ?').bind(now(), p.id).run();
  return p;
}
async function body(req) { try { const b = await req.json(); return b && typeof b === 'object' ? b : {}; } catch { return {}; } }

export default {
  async fetch(req, env) {
    const url = new URL(req.url), path = url.pathname, method = req.method;
    if (method === 'OPTIONS') return J({});
    try {
      if (method === 'GET' && path === '/health') { await env.DB.prepare('SELECT 1').first(); return J({ ok: true }); }

      if (method === 'POST' && path === '/v1/register') {
        const b = await body(req), id = rand(8), token = rand(32), t = now();
        await env.DB.batch([
          env.DB.prepare('INSERT INTO players (id, token_hash, name, created_at, last_seen) VALUES (?,?,?,?,?)').bind(id, await sha(token), cleanName(b.name), t, t),
          env.DB.prepare('INSERT INTO wallets (player_id, coins, gems, updated_at) VALUES (?,0,0,?)').bind(id, t),
        ]);
        return J({ id, token }, 201); // the token is shown once; the game keeps it on the device
      }

      if (method === 'GET' && path === '/v1/leaderboard') {
        const ev = url.searchParams.get('event') || '';
        const r = await env.DB.prepare('SELECT p.name, s.damage FROM scores s JOIN players p ON p.id = s.player_id WHERE s.event_id = ? ORDER BY s.damage DESC, s.updated_at ASC LIMIT 50').bind(ev).all();
        return J({ event: ev, top: r.results.map((x, i) => ({ rank: i + 1, name: x.name || 'لاعب', damage: x.damage })) });
      }

      const me = await auth(req, env);
      if (!me) return J({ error: 'unauthorized' }, 401);

      if (method === 'GET' && path === '/v1/me') {
        const w = await env.DB.prepare('SELECT coins, gems FROM wallets WHERE player_id = ?').bind(me.id).first();
        return J({ id: me.id, name: me.name, coins: w?.coins ?? 0, gems: w?.gems ?? 0 });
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
