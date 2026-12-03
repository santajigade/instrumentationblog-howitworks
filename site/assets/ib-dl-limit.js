/* instrumentationblog.in: daily download limit for free files (Excel, PDF, Word, ZIP).
   10 free downloads per browser per day. An email unlocks 15 per day on that browser.
   The email is confirmed with a 6 digit code sent by /wp-json/ib/v1/lead/start and checked by /lead/verify
   (WPCode PHP snippet "IB download leads", id 21940). */
(function () {
  if (window.__ibDlLimit) return; window.__ibDlLimit = 1;
  var EXT = /\.(xlsx|xlsm|xls|pdf|zip|docx|csv)$/i, FREE = 10, MORE = 15, KEY = 'ib_dl';

  function today() { var d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function load() {
    try { var s = JSON.parse(localStorage.getItem(KEY) || '{}'); if (s.d !== today()) { s.d = today(); s.n = 0; } return s; }
    catch (e) { return null; }
  }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  function isFile(a) {
    if (!a || !a.getAttribute('href')) return false;
    try { var u = new URL(a.href, location.href); } catch (e) { return false; }
    return u.hostname.replace(/^www\./, '') === 'instrumentationblog.in' && EXT.test(u.pathname);
  }
  function ga(name, p) { try { if (window.gtag) window.gtag('event', name, p || {}); } catch (e) {} }
  function start(href) {
    var t = document.createElement('a'); t.href = href; t.setAttribute('download', ''); t.setAttribute('data-ib-ok', '1');
    t.style.display = 'none'; document.body.appendChild(t); t.click(); setTimeout(function () { t.remove(); }, 1000);
  }

  var css = '.ibdl-bg{position:fixed;inset:0;background:rgba(11,37,64,.6);z-index:2147483000;display:flex;align-items:center;justify-content:center;padding:16px}' +
    '.ibdl{background:#fff;color:#1f2937;max-width:440px;width:100%;border-radius:14px;padding:26px 24px;box-shadow:0 20px 50px rgba(0,0,0,.3);font:17px/1.55 "Segoe UI",Arial,sans-serif;position:relative}' +
    '.ibdl h3{margin:0 0 8px;font-size:21px;color:#0b2540;font-family:inherit}.ibdl p{margin:0 0 14px;font-size:17px}' +
    '.ibdl input[type=email]{width:100%;box-sizing:border-box;font:17px "Segoe UI",Arial,sans-serif;padding:11px 12px;border:2px solid #cbd5e1;border-radius:8px;margin:0 0 10px}' +
    '.ibdl button{font:600 17px "Segoe UI",Arial,sans-serif;background:#0b2540;color:#fff;border:0;border-radius:8px;padding:11px 18px;cursor:pointer;width:100%}' +
    '.ibdl .x{position:absolute;top:8px;right:12px;background:none;color:#64748b;width:auto;padding:4px 8px;font-size:22px}' +
    '.ibdl small{display:block;color:#64748b;font-size:14px;margin-top:10px}.ibdl .err{color:#b91c1c;font-size:15px;min-height:20px}' +
    '.ibdl .hp{position:absolute;left:-9999px}';

  function post(path, data) {
    return fetch('/wp-json/ib/v1/lead/' + path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error((j && j.message) || 'Something went wrong. Please try again.'); return j; }); });
  }

  function modal(href, s) {
    if (document.querySelector('.ibdl-bg')) return;
    var st = document.createElement('style'); st.textContent = css + '.ibdl .lnk{background:none;color:#0b5cad;width:auto;padding:0;font-size:15px;font-weight:400;text-decoration:underline;margin-top:10px}.ibdl input.code{letter-spacing:8px;font-size:22px;text-align:center}'; document.head.appendChild(st);
    var bg = document.createElement('div'); bg.className = 'ibdl-bg';
    var file = href.split('/').pop();
    if (s.e) {
      bg.innerHTML = '<div class="ibdl" role="dialog" aria-modal="true"><button class="x" aria-label="Close">×</button><h3>Daily download limit reached</h3>' +
        '<p>You have downloaded ' + MORE + ' files today. Please come back tomorrow for more free templates and sheets.</p><button class="ok">OK</button></div>';
    } else {
      bg.innerHTML = '<div class="ibdl" role="dialog" aria-modal="true"><button class="x" aria-label="Close">×</button><div class="body"></div></div>';
    }
    document.body.appendChild(bg);
    function close() { bg.remove(); }
    bg.addEventListener('click', function (e) { if (e.target === bg || e.target.className === 'x' || e.target.className === 'ok') close(); });
    document.addEventListener('keydown', function k(e) { if (e.key === 'Escape') { close(); document.removeEventListener('keydown', k); } });
    if (s.e) return;
    var box = bg.querySelector('.body'), email = '';

    function stepEmail() {
      box.innerHTML = '<h3>You have used today\'s ' + FREE + ' free downloads</h3>' +
        '<p>Enter your email and we will send you a 6 digit code. The code unlocks up to ' + MORE + ' downloads a day on this browser.</p>' +
        '<form novalidate><input type="email" name="email" placeholder="you@company.com" required autocomplete="email">' +
        '<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off"><div class="err"></div>' +
        '<button type="submit">Send code</button></form>' +
        '<small>We may email you new free guides and tools now and then. No spam, unsubscribe anytime. See our <a href="/privacy-policy/" target="_blank">privacy policy</a>.</small>';
      var f = box.querySelector('form'), inp = f.email, err = f.querySelector('.err'), btn = f.querySelector('button');
      inp.value = email; setTimeout(function () { inp.focus(); }, 50);
      f.addEventListener('submit', function (e) {
        e.preventDefault();
        var v = inp.value.trim().toLowerCase();
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) { err.textContent = 'Please enter a valid email address.'; return; }
        btn.disabled = true; btn.textContent = 'Sending code...'; err.textContent = '';
        post('start', { email: v, website: f.website.value, page: location.pathname, file: file })
          .then(function () { email = v; ga('download_code_sent', { file_name: file }); stepCode(); })
          .catch(function (x) { btn.disabled = false; btn.textContent = 'Send code'; err.textContent = x.message; });
      });
    }

    function stepCode() {
      box.innerHTML = '<h3>Check your email</h3>' +
        '<p>We sent a 6 digit code to <strong></strong>. Enter it below to unlock your download. Please also check your spam folder.</p>' +
        '<form novalidate><input class="code" type="text" name="code" inputmode="numeric" maxlength="6" autocomplete="one-time-code" placeholder="000000">' +
        '<div class="err"></div><button type="submit">Verify and download</button></form>' +
        '<button class="lnk resend" type="button">Send a new code</button> &nbsp; <button class="lnk change" type="button">Change email</button>';
      box.querySelector('p strong').textContent = email;
      var f = box.querySelector('form'), inp = f.code, err = f.querySelector('.err'), btn = f.querySelector('button');
      setTimeout(function () { inp.focus(); }, 50);
      inp.addEventListener('input', function () { inp.value = inp.value.replace(/\D/g, '').slice(0, 6); });
      box.querySelector('.change').addEventListener('click', stepEmail);
      box.querySelector('.resend').addEventListener('click', function () {
        var b = this; b.disabled = true; err.textContent = 'Sending a new code...';
        post('start', { email: email, website: '', page: location.pathname, file: file })
          .then(function () { err.textContent = 'A new code has been sent.'; setTimeout(function () { b.disabled = false; }, 30000); })
          .catch(function (x) { err.textContent = x.message; b.disabled = false; });
      });
      f.addEventListener('submit', function (e) {
        e.preventDefault();
        if (inp.value.length !== 6) { err.textContent = 'Please enter the 6 digit code from the email.'; return; }
        btn.disabled = true; btn.textContent = 'Checking...'; err.textContent = '';
        post('verify', { email: email, code: inp.value })
          .then(function () {
            s.e = 1; s.n = (s.n || 0) + 1; save(s); ga('download_unlock', { file_name: file });
            close(); start(href);
          })
          .catch(function (x) { btn.disabled = false; btn.textContent = 'Verify and download'; err.textContent = x.message; });
      });
    }
    stepEmail();
  }

  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a') : null;
    if (!isFile(a) || a.getAttribute('data-ib-ok')) return;
    var s = load(); if (!s) return; /* storage blocked: allow */
    var lim = s.e ? MORE : FREE;
    if ((s.n || 0) < lim) { s.n = (s.n || 0) + 1; save(s); return; }
    e.preventDefault(); e.stopImmediatePropagation();
    ga('download_limit_reached', { file_name: a.href.split('/').pop(), unlocked: s.e ? 'yes' : 'no' });
    modal(a.href, s);
  }, true);
})();
