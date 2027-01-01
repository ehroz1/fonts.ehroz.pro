/* fonts.ehroz.pro: вход через Google и база (Supabase). Ключ публичный, права ограничены правилами в самой базе. */
(() => {
  const URL_ = 'https://uqfsxipvbccporjtsfoi.supabase.co', KEY = 'sb_publishable_RWIWeSUBKWz4dGs35_b96w_pAT-HjV9';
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
    login: async () => un(await (await load()).auth.signInWithOAuth({ provider: 'google', options: { redirectTo: location.origin + location.pathname, queryParams: { prompt: 'select_account' } } })),
    logout: async () => { await (await load()).auth.signOut({ scope: 'local' }); },
    admin: async () => un(await (await load()).rpc('is_admin')) === true,
    run: async (f) => un(await f(await load())),
    /* открытые данные каталога, без библиотеки */
    open: async (path) => { const r = await fetch(URL_ + '/rest/v1/' + path, { headers: { apikey: KEY } }); if (!r.ok) throw new Error(r.status); return r.json(); }
  };
})();
