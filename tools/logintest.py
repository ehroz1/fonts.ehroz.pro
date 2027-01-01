# вход через адрес сайта: Google и база поддельные
import json,os,time,hashlib,base64
from urllib.parse import urlparse,parse_qs
from playwright.sync_api import sync_playwright
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';S='https://fonts.ehroz.pro'
b64=lambda o:base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=')
usr={'id':'u1','email':'me@example.org','aud':'authenticated','app_metadata':{},'user_metadata':{},'created_at':'2026-01-01'}
sess=dict(access_token=b64({'alg':'HS256','typ':'JWT'})+'.'+b64({'sub':'u1','exp':4e9})+'.x',refresh_token='r',token_type='bearer',expires_in=3600,expires_at=4000000000,user=usr)
L={};bad=[False]
def site(r):
    p=urlparse(r.request.url).path;p=p+'index.html' if p.endswith('/') else p
    if not os.path.exists(O+p):return r.fulfill(status=404)
    b=open(O+p,'rb').read()
    if p=='/db.js':b=b.replace(b'OWN = false',b'OWN = true')
    r.fulfill(body=b,content_type={'html':'text/html','js':'text/javascript','css':'text/css','svg':'image/svg+xml'}.get(p.split('.')[-1],'application/octet-stream'))
def google(r):
    q={k:v[0] for k,v in parse_qs(urlparse(r.request.url).query).items()};L['g']=q
    r.fulfill(content_type='text/html',body='<script>location.replace('+json.dumps(q['redirect_uri']+'#state='+('evil' if bad[0] else q['state'])+'&id_token=TOK')+')</script>')
def sb(r):
    H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*','content-type':'application/json'};u=r.request.url
    if r.request.method=='OPTIONS':return r.fulfill(status=200,headers=H)
    if '/token' in u:L['t']=json.loads(r.request.post_data);return r.fulfill(headers=H,body=json.dumps(sess))
    if r.request.method=='POST' and 'fonts_' in u:L['ins']=json.loads(r.request.post_data);return r.fulfill(status=201,headers=H,body='[]')
    r.fulfill(headers=H,body='true' if 'is_admin' in u else '[]')
ok=lambda n,c:print(('ok ' if c else 'FAIL ')+n)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--no-sandbox'])
    def ctx():
        c=b.new_context();c.route(S+'/**',site);c.route('https://accounts.google.com/**',google);c.route('https://uqfsxipvbccporjtsfoi.supabase.co/**',sb);return c.new_page()
    g=ctx();g.goto(S+'/suggest.html');g.locator('form input[type=text]').nth(0).fill('Literata');g.fill('form input[type=url]','x.org/a');g.click('form button[type=submit]');g.wait_for_selector('text=Заявка у нас',timeout=9000)
    ok('google sees own address',L['g']['redirect_uri']==S+'/login.html');ok('nonce hashed',hashlib.sha256(L['t']['nonce'].encode()).hexdigest()==L['g']['nonce'] and L['t']['id_token']=='TOK')
    ok('draft sent',L['ins']['name']=='Literata');ok('no token in url','TOK' not in g.url)
    g=ctx();g.goto(S+'/admin/');g.click('text=Войти через Google');g.wait_for_selector('text=Новых заявок нет');ok('admin returns to admin',g.url==S+'/admin/')
    bad[0]=True;L.pop('t');g=ctx();g.goto(S+'/admin/');g.click('text=Войти через Google');g.wait_for_selector('text=Вход не завершён');ok('wrong state refused','t' not in L)
