/* fonts.ehroz.pro: маленький рендер шаблонов страницы */
(() => {
  for (const n of ['--wamp', '--wosc']) { try { CSS.registerProperty({ name: n, syntax: '<number>', inherits: false, initialValue: '0' }); } catch (e) {} }
  const HOLE = /\{\{ (.*?) \}\}/g, ONE = /^\{\{ (.*?) \}\}$/;
  const get = (s, p) => { if (p === 'true') return true; if (p === 'false') return false; return p.split('.').reduce((a, k) => (a == null ? a : a[k]), s); };
  const str = (s, v) => v.replace(HOLE, (_, p) => { const x = get(s, p); return x == null ? '' : x; });
  const build = (n, s, out) => {
    for (const c of n.childNodes) {
      if (c.nodeType === 3) { const t = str(s, c.data); if (t) out.push({ t: '#', v: t }); continue; }
      if (c.nodeType !== 1) continue;
      const tag = c.localName;
      if (tag === 'sc-for') { const as = c.getAttribute('as'); for (const i of get(s, c.getAttribute('list').slice(3, -3)) || []) build(c, { ...s, [as]: i }, out); continue; }
      if (tag === 'sc-if') { if (get(s, c.getAttribute('value').slice(3, -3))) build(c, s, out); continue; }
      const v = { t: tag, ns: c.namespaceURI, a: {}, e: {}, p: {}, c: [], r: null, h: null };
      for (const a of c.attributes) {
        const m = a.value.match(ONE), nm = a.name;
        if (nm === 'ref') v.r = get(s, m[1]);
        else if (nm === 'inner-html') v.h = get(s, m[1]) || '';
        else if (nm.startsWith('on') && m) v.e[nm.slice(2)] = get(s, m[1]);
        else if (nm === 'checked' && m) v.p.checked = !!get(s, m[1]);
        else if (nm === 'value' && m && /^(input|select|textarea)$/.test(tag)) v.p.value = get(s, m[1]);
        else { const x = a.value.includes('{{') ? str(s, a.value) : a.value; if (x !== '' || !/^(href|target|rel|disabled)$/.test(nm)) v.a[nm] = x; }
      }
      if (v.h == null) build(c, s, v.c);
      out.push(v);
    }
    return out;
  };
  const props = (el, p) => { for (const k in p) if (String(el[k]) !== String(p[k])) el[k] = p[k]; };
  const make = (v) => {
    if (v.t === '#') return (v.el = document.createTextNode(v.v));
    const el = (v.el = document.createElementNS(v.ns, v.t));
    for (const k in v.a) el.setAttribute(k, v.a[k]);
    el.__e = {}; for (const k in v.e) on(el, k, v.e[k]);
    if (v.h != null) el.innerHTML = v.h; else for (const c of v.c) el.appendChild(make(c));
    props(el, v.p); if (v.r) queueMicrotask(() => v.r(el));
    return el;
  };
  const on = (el, k, f) => { if (!(k in el.__e)) el.addEventListener(k, (e) => el.__e[k] && el.__e[k](e)); el.__e[k] = f; };
  const patch = (par, a, b) => {
    for (let i = 0; i < Math.max(a.length, b.length); i++) {
      const o = a[i], n = b[i];
      if (!n) { o.el.remove(); continue; }
      if (!o) { par.appendChild(make(n)); continue; }
      if (o.t !== n.t) { o.el.replaceWith(make(n)); continue; }
      const el = (n.el = o.el);
      if (n.t === '#') { if (o.v !== n.v) el.data = n.v; continue; }
      for (const k in n.a) if (o.a[k] !== n.a[k]) el.setAttribute(k, n.a[k]);
      for (const k in o.a) if (!(k in n.a)) el.removeAttribute(k);
      for (const k in n.e) on(el, k, n.e[k]);
      for (const k in o.e) if (!(k in n.e)) el.__e[k] = null;
      if (n.h != null) { if (o.h !== n.h) el.innerHTML = n.h; } else patch(el, o.h != null ? [] : o.c, n.c);
      props(el, n.p);
    }
  };
  window.DCLogic = class {
    constructor(p) { this.props = p || {}; }
    setState(o) { Object.assign(this.state, typeof o === 'function' ? o(this.state) : o); if (!this.q) { this.q = true; queueMicrotask(() => { this.q = false; this.draw(); }); } }
    draw() { const n = build(this.tpl, this.renderVals(), []); if (this.tree) patch(this.root, this.tree, n); else { this.root.textContent = ''; for (const v of n) this.root.appendChild(make(v)); } this.tree = n; }
  };
  window.mount = (C) => { const c = new C({}); c.tpl = document.getElementById('t').content; c.root = document.getElementById('o'); window.page = c; c.draw(); if (c.ready) c.ready(); };
})();
