// Test build only: links the game to the Sand Guardian server.
// Step 1: automatic account + display name sync. The game keeps working if the server is unreachable.
(function () {
  var admin = false, KEY = 'sg-net', st = null, badge = null, online = false;
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { return null; } }
  function keep() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  function name() { try { return (window.__sgNet && window.__sgNet.name()) || ''; } catch (e) { return ''; } }
  function show(ok) {
    online = ok;
    try {
      if (!badge) {
        badge = document.createElement('div'); badge.setAttribute('role', 'status'); badge.setAttribute('aria-live', 'polite');
        badge.style.cssText = 'position:fixed;top:2px;left:50%;transform:translateX(-50%);z-index:99999;font:700 11px sans-serif;padding:2px 10px;border-radius:10px;color:#fff;pointer-events:none;opacity:.9;direction:rtl;white-space:nowrap';
        document.body.appendChild(badge);
      }
      badge.style.background = ok ? '#1b7f3b' : '#8a2222';
      badge.textContent = ok ? 'نسخة تجربة · متصل بالسيرفر ✓ · لاعب ' + st.id.slice(0, 6) : 'نسخة تجربة · غير متصل بالسيرفر';
    } catch (e) {}
  }
  function call(method, path, body, token) {
    var c = new AbortController(), t = setTimeout(function () { c.abort(); }, 7000), h = { 'content-type': 'application/json' };
    if (token) h.authorization = 'Bearer ' + token;
    return fetch(path, { method: method, headers: h, body: body ? JSON.stringify(body) : undefined, signal: c.signal })
      .then(function (r) { clearTimeout(t); return r.json().then(function (j) { return { status: r.status, json: j }; }); });
  }
  function register() {
    return call('POST', '/v1/register', { name: name() }).then(function (r) {
      if (r.status !== 201) throw new Error('register');
      st = { id: r.json.id, token: r.json.token, n: name() }; keep();
    });
  }
  function connect() {
    st = load();
    var p = st && st.token ? call('GET', '/v1/me', null, st.token).then(function (r) { if (r.status === 401) return register(); if (r.status !== 200) throw new Error('me'); admin = !!r.json.admin; }) : register();
    return p.then(function () { show(true); }).catch(function () { show(false); });
  }
  function syncName() {
    var n = name();
    if (!st || !st.token || !n || n === st.n) return;
    call('POST', '/v1/name', { name: n }, st.token).then(function (r) { if (r.status === 200) { st.n = n; keep(); show(true); } }).catch(function () { show(false); });
  }
  var sent = null;
  function syncRank() {
    var r; try { r = window.__sgNet && window.__sgNet.rank && window.__sgNet.rank(); } catch (e) { r = null; }
    if (!online || !st || !st.token || !r || !r.s || !(r.p > 0)) return Promise.resolve();
    var key = r.s + ':' + r.p + ':' + (r.l || '') + ':' + JSON.stringify(r.st || {}); if (key === sent) return Promise.resolve();
    return call('POST', '/v1/rank', { season: r.s, points: r.p, look: r.l || '', stats: r.st || null }, st.token).then(function (x) { if (x.status === 200 || x.status === 409) sent = key; }).catch(function () {});
  }
  function need() { if (!st || !st.token) throw new Error('offline'); }
  window.sgRank = {
    isAdmin: function () { return admin; },
    adminList: function () { return Promise.resolve().then(need).then(function () { return call('GET', '/v1/admin/reports', null, st.token); }).then(function (r) { if (r.status !== 200) throw new Error('admin'); return r.json.players; }); },
    adminAct: function (id, action) { return Promise.resolve().then(need).then(function () { return call('POST', '/v1/admin/action', { target: id, action: action }, st.token); }).then(function (r) { if (r.status !== 200) throw new Error('admin'); return true; }); },
    avatar: function (img) { return Promise.resolve().then(need).then(function () { return call('POST', '/v1/avatar', { image: img || '' }, st.token); }).then(function (r) { if (r.status !== 200) throw new Error('avatar'); return true; }); },
    player: function (id) { return Promise.resolve().then(need).then(function () { return call('GET', '/v1/player/' + id, null, st.token); }).then(function (r) { if (r.status !== 200) throw new Error('player'); return r.json; }); },
    report: function (id, reason) { return Promise.resolve().then(need).then(function () { return call('POST', '/v1/report', { target: id, reason: reason }, st.token); }).then(function (r) { if (r.status !== 200) throw new Error('report'); return true; }); },
    get: function (scope) {
      if (!st || !st.token) return Promise.reject(new Error('offline'));
      return syncRank().then(function () { return call('GET', '/v1/rank?scope=' + (scope === 'region' ? 'region' : 'world'), null, st.token); })
        .then(function (r) { if (r.status !== 200) throw new Error('rank'); return r.json; });
    }
  };
  function start() { connect().then(function () { setInterval(syncName, 5000); setInterval(syncRank, 20000); setInterval(function () { if (!online) connect(); }, 60000); }); }
  if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
})();
