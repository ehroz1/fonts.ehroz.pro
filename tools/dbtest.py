import json,subprocess,time,base64
from playwright.sync_api import sync_playwright
T=__import__('tempfile').gettempdir()
O=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/';sv=subprocess.Popen(['python3','-m','http.server','8131','-d',O],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8131/'
b64=lambda o:base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=')
usr={'id':'u1','email':'me@example.org','aud':'authenticated','app_metadata':{},'user_metadata':{},'created_at':'2026-01-01'}
sess=dict(access_token=b64({'alg':'HS256','typ':'JWT'})+'.'+b64({'sub':'u1','exp':4e9})+'.x',refresh_token='r',token_type='bearer',expires_in=3600,expires_at=4000000000,user=usr)
DBS={'adm':True,'s':[dict(id='s1',user_id='u2',email='a@b.c',own=False,name='<img src=x onerror=alert(1)>',author='',url='https://x.org/a',license='Платный',cyr=True,note='Хорош в тексте',status='new',reply=None,created_at='2027-01-01T10:00:00Z')],'c':[],'h':[],'auth':0,'many':False}
LOG=[]
def route(r):
    q=r.request;u=q.url;m=q.method;H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
    def j(o,s=200):r.fulfill(status=s,headers={**H,'content-type':'application/json'},body=json.dumps(o))
    if m=='OPTIONS':return r.fulfill(status=200,headers=H)
    if '/auth/v1/authorize' in u:LOG.append(u);return r.fulfill(status=302,headers={'location':U+'suggest.html?code=abc'})
    if '/auth/v1/token' in u:return j(sess)
    if '/auth/v1/' in u:return j(usr)
    if 'rpc/is_admin' in u:return j(DBS['adm'])
    k='s' if 'fonts_submissions' in u else 'c' if 'fonts_cards' in u else 'h'
    from urllib.parse import parse_qs,urlparse
    P=parse_qs(urlparse(u).query);one='vnd.pgrst.object' in q.headers.get('accept','')
    sel=[x for x in DBS[k] if all(P[f][0][3:]==str(x.get(f)) for f in('id','slug','user_id') if f in P)]
    if m=='GET':
        if 'published' in P:sel=[x for x in sel if x['published']]
        return j(sel)
    if m=='POST':
        if k=='s' and DBS['many']:return j({'message':'too many submissions','code':'P0001'},400)
        d=json.loads(q.post_data);d.setdefault('id','n%d'%len(LOG));LOG.append(d)
        if k=='s':d.update(user_id='u1',email='me@example.org',status='new',reply=None)
        d['created_at']='2027-01-01T11:00:00Z';DBS[k].insert(0,d);return j(d if one else [d],201)
    if m=='PATCH':
        for x in sel:x.update(json.loads(q.post_data))
        return j(sel[0] if one else sel)
    if m=='DELETE':
        for x in sel:DBS[k].remove(x)
        return j([])
E=[]
def ok(n,c):print(('ok ' if c else 'FAIL ')+n,flush=True)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':1440,'height':900});c.route('https://uqfsxipvbccporjtsfoi.supabase.co/**',route);g=c.new_page()
    g.on('pageerror',lambda e:E.append(str(e)));g.on('dialog',lambda d:(E.append('XSS'),d.dismiss()))
    g.goto(U+'suggest.html');g.wait_for_timeout(300);ok('guest: no supabase lib',not g.evaluate('!!window.supabase'))
    g.screenshot(path=T+'/s0.png',full_page=True)
    btn=g.locator('form button[type=submit]');btn.click();ok('validation',g.locator('[role=alert]').count()==2 and not LOG)
    I=g.locator('form input[type=text]');I.nth(0).fill('Literata');I.nth(1).fill('TypeTogether');g.fill('form input[type=url]','type-together.com/literata');g.fill('textarea','Для книг')
    btn.click();g.wait_for_selector('text=Заявка у нас',timeout=8000);g.wait_for_timeout(400)
    ok('google only','provider=google' in LOG[0] and 'suggest.html' in LOG[0]);ok('autosent after login',LOG[1]['name']=='Literata' and LOG[1]['url']=='https://type-together.com/literata' and LOG[1]['note']=='Для книг')
    ok('url clean','code=' not in g.url);ok('draft gone',g.evaluate("localStorage.getItem('fonts:draft')") is None);ok('my list',g.locator('.my li').count()==1);g.screenshot(path=T+'/s1.png',full_page=True)
    g.reload();g.wait_for_selector('.my li');ok('signed label',btn.inner_text()=='Отправить заявку');ok('admin link',g.locator('text=Открыть админку').count()==1);g.screenshot(path=T+'/s2.png',full_page=True)
    DBS['many']=True;I.nth(0).fill('X');g.fill('form input[type=url]','x.org');btn.click();g.wait_for_selector('text=Больше пяти');ok('limit msg, text kept',I.nth(0).input_value()=='X')
    g.click('text=Открыть админку');g.wait_for_selector('.it');ok('admin list',g.locator('.it').count()==2);g.screenshot(path=T+'/a0.png',full_page=True)
    a=g.locator('.it').filter(has_text='Literata');a.locator('textarea').fill('Берём, спасибо');a.locator('text=В каталог').first.click();g.wait_for_selector('.ed');g.screenshot(path=T+'/a1.png')
    g.locator('.ed select').nth(0).select_option('serif');g.locator('.ed .ck input').nth(0).check();g.click('text=Сохранить карточку');g.wait_for_selector('.ed',state='detached')
    ok('card+status',DBS['c'][0]['kind']=='serif' and 'ru' in DBS['c'][0]['langs'] and DBS['s'][0]['status']=='added' and DBS['s'][0]['reply']=='Берём, спасибо')
    g.locator('.it').nth(0).locator('text=Отклонить').click();g.wait_for_timeout(500);ok('reject',DBS['s'][1]['status']=='rejected')
    g.click('.tb >> text=Отклонены');d=g.locator('.it button').nth(3);d.click();ok('delete asks',len(DBS['s'])==2);g.locator('text=Точно удалить?').click();g.wait_for_timeout(500);ok('deleted',len(DBS['s'])==1)
    g.locator('nav >> text=Каталог').click();g.fill('input[type=search]','zvezda');g.locator('.rw >> text=Скрыть').click();g.wait_for_timeout(500);ok('hide',DBS['h'][0]['slug']=='zvezda');g.fill('input[type=search]','');g.screenshot(path=T+'/a2.png')
    g.goto(U+'search.html');g.wait_for_timeout(900);t=g.inner_text('#o');ok('search card','Literata' in t and 'TypeTogether' not in t[:0]);ok('hidden gone','Zvezda' not in t);g.fill('input[type=search]' if g.locator('input[type=search]').count() else 'input','literata');g.wait_for_timeout(200)
    r=g.locator('a.row');ok('row link',r.count()==1 and r.first.get_attribute('href')=='https://type-together.com/literata' and r.first.get_attribute('target')=='_blank');g.screenshot(path=T+'/se.png')
    DBS['adm']=False;g.goto(U+'admin/');g.wait_for_selector('text=нет прав');ok('deny',True);g.locator('main >> text=Выйти').click();g.wait_for_selector('text=Вход для администратора');ok('logout',True)
    m=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);DBS['adm']=True;m.route('https://uqfsxipvbccporjtsfoi.supabase.co/**',route);h=m.new_page();h.goto(U+'suggest.html');h.evaluate('s=>localStorage.setItem("sb-uqfsxipvbccporjtsfoi-auth-token",JSON.stringify(s))',sess)
    for q in('suggest.html','admin/'):
        h.goto(U+q);h.wait_for_timeout(900);ok('mobile '+q,h.evaluate('document.documentElement.scrollWidth')<=390);h.screenshot(path=T+'/m'+q[0]+'.png')
    # база недоступна
    x=b.new_context();x.route('https://uqfsxipvbccporjtsfoi.supabase.co/**',lambda r:r.abort());y=x.new_page();y.on('pageerror',lambda e:E.append('off '+str(e)));y.goto(U+'search.html');y.wait_for_timeout(500);ok('catalog without db',y.locator('a.row').count()==40)
    print('errors',E)
finally: sv.kill()
