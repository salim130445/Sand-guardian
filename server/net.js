// Test build only: links the game to the Sand Guardian server.
// Step 1: automatic account + display name sync. The game keeps working if the server is unreachable.
(function () {
  var admin = false, code = '', KEY = 'sg-net', st = null, badge = null, online = false;
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { return null; } }
  function keep() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  function name() { try { return (window.__sgNet && window.__sgNet.name()) || ''; } catch (e) { return ''; } }
  // Nothing is shown while the server link works; a small notice appears only when it is down.
  function show(ok) {
    online = ok;
    try {
      if (ok) { if (badge) { badge.remove(); badge = null; } return; }
      if (!badge) {
        badge = document.createElement('div'); badge.setAttribute('role', 'status'); badge.setAttribute('aria-live', 'polite');
        badge.style.cssText = 'position:fixed;top:2px;left:50%;transform:translateX(-50%);z-index:99999;font:700 11px sans-serif;padding:2px 10px;border-radius:10px;color:#fff;pointer-events:none;opacity:.92;direction:rtl;white-space:nowrap;background:#8a2222';
        badge.textContent = 'ما في اتصال بالسيرفر · الترتيب والحساب متوقفين مؤقتاً';
        document.body.appendChild(badge);
      }
    } catch (e) {}
  }
  function call(method, path, body, token) {
    var c = new AbortController(), t = setTimeout(function () { c.abort(); }, 7000), h = { 'content-type': 'application/json' };
    if (token) h.authorization = 'Bearer ' + token;
    return fetch(path, { method: method, headers: h, body: body ? JSON.stringify(body) : undefined, signal: c.signal })
      .then(function (r) { clearTimeout(t); return r.json().then(function (j) { return { status: r.status, json: j }; }); });
  }
  // Cloud save: the game's saved keys are copied to the server, and brought back after an account code is entered.
  function localSave() { var o = {}; try { for (var i = 0; i < localStorage.length; i++) { var k = localStorage.key(i); if (/^sg-[a-z0-9-]+$/.test(k) && k !== KEY && k !== 'sg-code-ok' && !SKIP.test(k)) o[k] = localStorage.getItem(k); } } catch (e) {} return o; }
  // Caches and this phone's own speed settings stay out of the cloud save: the translation cache alone can be larger than the whole save limit.
  var SKIP = /^sg-(i18n|diag|lite|fxl)$/;
  var lastUp = '', lastUpAt = 0;
  function upload(force) {
    if (!online || !st || !st.token || st.pull) return;
    var o = localSave(); if (typeof o['sg-prog'] !== 'string') return;
    var d = JSON.stringify(o); if (d === lastUp || d.length > 390000) return;
    if (!force && Date.now() - lastUpAt < 60000) return;
    lastUp = d; lastUpAt = Date.now();
    try { fetch('/v1/save', { method: 'POST', keepalive: d.length < 60000, headers: { 'content-type': 'application/json', authorization: 'Bearer ' + st.token }, body: JSON.stringify({ data: d }) }).catch(function () { lastUp = ''; }); } catch (e) { lastUp = ''; }
  }
  // Right after entering an account code on this device: take the account's progress, name and photo from the server.
  function pull() {
    return call('GET', '/v1/save', null, st.token).then(function (sv) {
      if (sv.status === 200 && sv.json.data) {
        var o = JSON.parse(sv.json.data), n = 0;
        for (var k in o) if (/^sg-[a-z0-9-]+$/.test(k) && k !== KEY && k !== 'sg-code-ok' && typeof o[k] === 'string') { localStorage.setItem(k, o[k]); n++; }
        if (n) { delete st.pull; st.n = ''; try { st.n = JSON.parse(o['sg-prog']).pf.n || ''; } catch (e) {} keep(); location.reload(); return new Promise(function () {}); }
      }
      return call('GET', '/v1/me?image=1', null, st.token).then(function (m) {
        if (m.status !== 200) return;
        var ok = false; try { ok = window.__sgNet && window.__sgNet.restore && window.__sgNet.restore(m.json.name || '', m.json.image || ''); } catch (e) {}
        if (ok) { st.n = m.json.name || name(); delete st.pull; keep(); }
      });
    }).catch(function () {});
  }
  function register() {
    return call('POST', '/v1/register', { name: name() }).then(function (r) {
      if (r.status !== 201) throw new Error('register');
      st = { id: r.json.id, token: r.json.token, n: name() }; keep();
      return call('GET', '/v1/me', null, st.token).then(function (m) { if (m.status === 200) { admin = !!m.json.admin; code = m.json.code || ''; } });
    });
  }
  function connect() {
    st = load();
    try { if (navigator.storage && navigator.storage.persist) navigator.storage.persist(); } catch (e) {}
    if (!st || !st.token) {
      // Nothing saved on this device: before making a new account, ask whether the cookie still knows this player.
      return call('GET', '/v1/session', null, null).then(function (r) {
        if (r.status === 200 && r.json.token) { st = { id: r.json.id, token: r.json.token, n: '', pull: 1 }; keep(); try { localStorage.setItem('sg-code-ok', '1'); } catch (e) {} }
      }).catch(function () {}).then(connect2);
    }
    return connect2();
  }
  function connect2() {
    var p = st && st.token ? call('GET', '/v1/me', null, st.token).then(function (r) { if (r.status === 401) return register(); if (r.status !== 200) throw new Error('me'); admin = !!r.json.admin; code = r.json.code || ''; if (st.pull) return pull(); }) : register();
    return p.then(function () { show(true); }).catch(function () { show(false); });
  }
  function syncName() {
    var n = name();
    if (!st || !st.token || st.pull || !n || n === st.n) return;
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
    boss: {
      score: function (ev, damage, seconds, gain) { return Promise.resolve().then(need).then(function () { return call('POST', '/v1/boss/score', { event: ev, damage: damage, seconds: seconds, gain: gain }, st.token); }).then(function (r) { if (r.status !== 200) throw new Error('boss'); return r.json; }); },
      rank: function (type, scope) { return Promise.resolve().then(need).then(function () { return call('GET', '/v1/boss/rank?type=' + (type === 'tier' ? 'tier' : 'event') + (scope === 'region' ? '&scope=region' : ''), null, st.token); }).then(function (r) { if (r.status !== 200) throw new Error('boss'); return r.json; }); }
    },
    code: function () { return code; },
    codeDialog: function () { if (online && code) codeDialog(false); },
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
  // Account code window: shows this account's code and lets the player enter the code of an account they already have.
  function fmt(c) { return c ? c.slice(0, 3) + '-' + c.slice(3) : ''; }
  function codeDialog(first) {
    var old = document.getElementById('sgCode'); if (old) old.remove();
    var back = document.activeElement, o = document.createElement('div'); o.id = 'sgCode';
    o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true'); o.setAttribute('aria-label', 'رمز الحساب');
    o.style.cssText = 'position:fixed;inset:0;z-index:99998;display:grid;place-items:center;padding:18px;background:rgba(8,5,20,.86);direction:rtl;font-family:Tajawal,sans-serif;color:#fff';
    var B = 'width:100%;min-height:46px;margin-top:10px;border-radius:12px;font:700 15px Tajawal,sans-serif;color:#fff;';
    o.innerHTML = '<div style="width:100%;max-width:350px;padding:18px 16px;border-radius:18px;border:3px solid #f2c14a;background:linear-gradient(180deg,#3a2a6e,#191d33);text-align:center">'
      + '<h2 style="margin:0 0 6px;font:400 24px Lalezar,Tajawal,sans-serif;color:#ffd76a">رمز حسابك</h2>'
      + '<p style="margin:0 0 8px;font-size:14px;line-height:1.7">هذا رمزك الخاص. احفظه أو صوّره: إذا فتحت اللعبة من جهاز أو متصفح ثاني تكتبه وترجع لنفس حسابك.</p>'
      + '<div id="sgCodeV" aria-label="رمز حسابك: ' + code.split('').join(' ') + '" style="margin:6px 0;padding:10px;border-radius:12px;background:#0f0c22;border:2px dashed #ffd23f;font:400 34px/1.2 Lalezar,monospace;letter-spacing:4px;color:#ffe9a8;direction:ltr;user-select:all">' + (fmt(code) || '…') + '</div>'
      + '<button id="sgCodeOk" style="' + B + 'border:2px solid #bdf5cd;background:#2f8f4e">' + (first ? 'حفظت الرمز، كمّل' : 'تم') + '</button>'
      + '<p style="margin:14px 0 4px;font-size:13px;color:#d9d0ea">عندك حساب من قبل؟ اكتب رمزه هنا</p>'
      + '<input id="sgCodeIn" inputmode="text" autocapitalize="characters" autocomplete="off" spellcheck="false" maxlength="7" placeholder="ABC-123" aria-label="رمز الحساب القديم، ثلاث حروف وثلاث أرقام" style="width:100%;box-sizing:border-box;min-height:46px;border-radius:12px;border:2px solid #8089ad;background:#0f0c22;color:#fff;text-align:center;font:400 22px Lalezar,monospace;letter-spacing:3px;direction:ltr">'
      + '<button id="sgCodeGo" style="' + B + 'border:2px solid #f2c14a;background:#2b1650">دخول بهذا الرمز</button>'
      + '<p id="sgCodeMsg" role="alert" style="min-height:20px;margin:8px 0 0;font-size:13px;color:#ffb3b3"></p></div>';
    document.body.appendChild(o);
    var done = function () { try { localStorage.setItem('sg-code-ok', '1'); } catch (e) {} o.remove(); try { back && back.focus(); } catch (e) {} };
    var msg = function (t) { document.getElementById('sgCodeMsg').textContent = t; };
    document.getElementById('sgCodeOk').onclick = done;
    document.getElementById('sgCodeGo').onclick = function () {
      var v = document.getElementById('sgCodeIn').value.toUpperCase().replace(/[^A-Z0-9]/g, '');
      if (!/^[A-Z]{3}[0-9]{3}$/.test(v)) { msg('الرمز ثلاث حروف إنجليزية وبعدها ثلاث أرقام.'); return; }
      if (v === code) { msg('هذا رمز حسابك الحالي.'); return; }
      msg('جاري التحقق…');
      call('POST', '/v1/link', { code: v }, st && st.token).then(function (r) {
        if (r.status === 200) { st = { id: r.json.id, token: r.json.token, n: '', pull: 1 }; keep(); try { localStorage.setItem('sg-code-ok', '1'); } catch (e) {} msg('تم، جاري فتح حسابك…'); setTimeout(function () { location.reload(); }, 700); }
        else if (r.status === 429) msg('محاولات كثيرة. جرب بعد ربع ساعة.');
        else msg('الرمز غلط.' + (r.json && r.json.left >= 0 ? ' باقي لك ' + r.json.left + ' محاولات.' : ''));
      }).catch(function () { msg('ما قدرنا نتصل بالسيرفر.'); });
    };
    document.getElementById(first ? 'sgCodeV' : 'sgCodeOk').setAttribute('tabindex', '0'); document.getElementById(first ? 'sgCodeV' : 'sgCodeOk').focus();
  }
  function firstRun() { var ok = null; try { ok = localStorage.getItem('sg-code-ok'); } catch (e) {} if (online && code && !ok) codeDialog(true); }
  function start() { connect().then(function () { firstRun(); setInterval(syncName, 5000); setInterval(syncRank, 20000); setTimeout(function () { upload(true); }, 8000); setInterval(function () { upload(false); }, 15000); document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') upload(true); }); window.addEventListener('pagehide', function () { upload(true); }); setInterval(function () { if (!online) connect(); }, 60000); }); }
  if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
})();
