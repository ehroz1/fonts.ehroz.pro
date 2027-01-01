/* fonts.ehroz.pro: вход через Google и база (Supabase). Ключ публичный, права ограничены правилами в самой базе. */
(() => {
  const URL_ = 'https://uqfsxipvbccporjtsfoi.supabase.co', KEY = 'sb_publishable_RWIWeSUBKWz4dGs35_b96w_pAT-HjV9';
  /* Вход через адрес самого сайта, чтобы Google показывал fonts.ehroz.pro. Работает, когда SITE/login.html добавлен в Google Cloud → Clients → Authorized redirect URIs. */
  const SITE = 'https://fonts.ehroz.pro', OWN = false, CLIENT = '969080874113-bigq8ia9m20e9qs0p5jrqou71nou0e5j.apps.googleusercontent.com';
  const here = document.currentScript.src.replace(/db\.js.*$/, '');
  let client;
  const load = () => (client ??= new Promise((ok, no) => { const s = document.createElement('script'); s.src = here + 'supabase.js'; s.onload = () => ok(window.supabase.createClient(URL_, KEY, { auth: { flowType: 'pkce', persistSession: true, detectSessionInUrl: true } })); s.onerror = () => { client = null; no(new Error('load')); }; document.head.append(s); }));
  const params = () => new URLSearchParams(location.search + '&' + location.hash.slice(1));
  const un = (r) => { if (r.error) throw r.error; return r.data; };
  window.DB = {
    load,
    /* вошёл ли человек раньше в этом браузере: гостям библиотека не грузится */
    known: () => { try { return params().has('code') || Object.keys(localStorage).some((k) => /^sb-.*-auth-token$/.test(k)); } catch (e) { return false; } },
    failed: () => params().has('error'),
    clean: () => { if (/[?&#](code|error)=/.test(location.href)) history.replaceState(null, '', location.pathname); },
    me: async () => { const c = await load(), s = un(await c.auth.getSession()).session; return s ? s.user : null; },
    login: async () => {
      const back = location.pathname;
      if (!OWN || location.origin !== SITE) return un(await (await load()).auth.signInWithOAuth({ provider: 'google', options: { redirectTo: location.origin + back, queryParams: { prompt: 'select_account' } } }));
      const rnd = () => Array.from(crypto.getRandomValues(new Uint8Array(24)), (b) => b.toString(16).padStart(2, '0')).join('');
      const nonce = rnd(), state = rnd();
      const hash = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(nonce))), (b) => b.toString(16).padStart(2, '0')).join('');
      sessionStorage.setItem('fonts:login', JSON.stringify({ nonce, state, back }));
      location.assign('https://accounts.google.com/o/oauth2/v2/auth?' + new URLSearchParams({ client_id: CLIENT, redirect_uri: SITE + '/login.html', response_type: 'id_token', scope: 'openid email profile', nonce: hash, state, prompt: 'select_account' }));
    },
    /* login.html: Google вернул подписанный ответ, меняем его на вход в базу */
    finish: async () => {
      const p = new URLSearchParams(location.hash.slice(1)); history.replaceState(null, '', location.pathname);
      let m = null; try { m = JSON.parse(sessionStorage.getItem('fonts:login')); sessionStorage.removeItem('fonts:login'); } catch (e) {}
      const back = m && /^\/(admin\/|suggest\.html)$/.test(m.back) ? m.back : '/suggest.html';
      try { if (!m || p.get('state') !== m.state || !p.get('id_token')) throw 0; un(await (await load()).auth.signInWithIdToken({ provider: 'google', token: p.get('id_token'), nonce: m.nonce })); location.replace(back); }
      catch (e) { location.replace(back + '?error=login'); }
    },
    logout: async () => { await (await load()).auth.signOut({ scope: 'local' }); },
    admin: async () => un(await (await load()).rpc('is_admin')) === true,
    run: async (f) => un(await f(await load())),
    /* открытые данные каталога, без библиотеки */
    open: async (path) => { const r = await fetch(URL_ + '/rest/v1/' + path, { headers: { apikey: KEY } }); if (!r.ok) throw new Error(r.status); return r.json(); }
  };
})();
