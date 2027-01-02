import subprocess,time,os,re,glob,json,zipfile,sys
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
O=__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/';B=[]
def R(c):
    c.route('https://uqfsxipvbccporjtsfoi.supabase.co/**',lambda r:r.fulfill(status=200,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'},body='[]'));return c
def bug(*a):B.append(a);print('BUG',*a,flush=True)
pages=sorted(os.path.relpath(p,O) for p in [x for x in glob.glob(O+'*.html') if 'login' not in x]+glob.glob(O+'f/*.html'))+['admin/index.html']
# static
for p in pages:
    s=open(O+p).read()
    for h in set(re.findall(r'(?:href|src)="([^"{#]+)"',s)):
        if h.startswith(('http','data:',"'+")):continue
        if p=='404.html':q=O+h
        else:q=os.path.normpath(os.path.join(O,os.path.dirname(p),h))
        if not os.path.exists(q.split('#')[0]):bug(p,'missing',h)
for z in glob.glob(O+'download/*.zip'):
    f=zipfile.ZipFile(z);n=f.namelist()
    if f.testzip() or not any(x.endswith('.txt') for x in n) or not any(x.lower().endswith(('ttf','otf')) for x in n):bug(z,n)
    for x in n:
        if x.endswith('.txt') and len(f.read(x))<200:bug(os.path.basename(z),'short licence',len(f.read(x)))
sv=subprocess.Popen(['python3','-m','http.server','8130','-d',O],stdout=-3,stderr=-3);time.sleep(1);U='http://localhost:8130/'
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--no-sandbox'])
    def newp(c,nm):
        g=c.new_page();g.on('pageerror',lambda e:bug(nm(),'JS',str(e)[:160]));g.on('console',lambda m:bug(nm(),'console',m.text[:160]) if m.type=='error' else None);g.on('response',lambda r:bug(nm(),r.status,r.url) if r.status>399 else None);return g
    for w,h in((1440,900),(1180,800),(1024,768),(768,1024),(390,844),(320,640)):
        c=R(b.new_context(viewport={'width':w,'height':h},has_touch=w<800,is_mobile=w<800));cur=['']
        g=newp(c,lambda:f'{cur[0]}@{w}')
        for q in pages if w in(1440,390) else [x for x in pages if '/' not in x]+['f/non-bureau-extended.html','f/open-sans.html','f/noto-serif-georgian.html','f/sans-serif-collection.html']:
            cur[0]=q;g.goto(U+q);g.wait_for_timeout(350 if '/' in q else 700)
            r=g.evaluate('''()=>{const W=innerWidth,out=[];const sw=document.documentElement.scrollWidth;if(sw>W)out.push('hscroll '+sw);
            for(const e of document.querySelectorAll('#o a,#o button,#o input,#o select,#o h1,#o h2,#o p,#o dd')){const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;let q=e.parentElement,sc=false;while(q&&q.id!='o'){const o=getComputedStyle(q);if(/auto|scroll|hidden|clip/.test(o.overflowX)&&!q.classList.contains('pg')&&q.parentElement.id!='o')sc=true;q=q.parentElement}if(!sc&&(r.right>W+1||r.left<-1))out.push('out '+e.tagName+' '+(e.textContent||e.className).trim().slice(0,30)+' '+Math.round(r.right));if(/^(BUTTON|A)$/.test(e.tagName)&&!e.textContent.trim()&&!e.getAttribute('aria-label')&&!e.querySelector('[aria-label]'))out.push('nolabel '+e.outerHTML.slice(0,80))}
            for(const i of document.images)if(i.complete&&!i.naturalWidth&&i.src)out.push('img '+i.src);if(/undefined|NaN|\\[object|\\{\\{/.test(document.getElementById('o').innerText))out.push('badtext '+document.getElementById('o').innerText.match(/.{0,30}(undefined|NaN|\\[object|\\{\\{).{0,20}/)[0]);return [...new Set(out)].slice(0,6)}''')
            if r:bug(f'{q}@{w}',r)
            if q.startswith('f/') and w==1440:
                r=g.evaluate('''async()=>{const f=D.faceCss.split(',')[0].replace(/'/g,'');await document.fonts.ready;const o=[];for(const s of D.styles){const d=(s[2]?'italic ':'')+s[0]+' 40px "'+f+'"';const l=await document.fonts.load(d,D.text);if(!l.length)o.push('noface '+d)}const t=document.querySelector('input[dir=auto]');if(t.scrollWidth>t.clientWidth+2)o.push('tester wide '+t.scrollWidth+'/'+t.clientWidth);const h=document.querySelector('h1');if(h.scrollWidth>h.parentElement.parentElement.clientWidth)o.push('h1');const n=document.querySelectorAll('section[aria-label="Знаки"] button').length;if(n<20)o.push('glyphs '+n);if(D.hasOut&&!Object.values(page.out).some(x=>x))o.push('no outline');return o}''')
                if r:bug(q,r)
        c.close()
    c=R(b.new_context(viewport={'width':1440,'height':900},accept_downloads=True,reduced_motion='reduce'));g=newp(c,lambda:'flow')
    # search typing & caret
    g.goto(U+'search.html');g.wait_for_timeout(500);g.click('#q');g.keyboard.type('готик',delay=30);print('готик',g.locator('.row').count(),g.evaluate('document.activeElement.id'))
    g.fill('#q','гротеск');g.evaluate("document.querySelector('#q').setSelectionRange(2,2)");g.keyboard.type('ш');
    if g.input_value('#q')!='гршотеск' or g.evaluate("document.querySelector('#q').selectionStart")!=3:bug('caret',g.input_value('#q'))
    if 'Ничего не найдено' not in g.inner_text('main'):bug('empty state')
    for t in ('Gotham','microsoft','суисс','futura','zzz','  ','Druk','яндекс','вариативный узкий','*(['):
        g.fill('#q',t);g.wait_for_timeout(30);print(repr(t),g.inner_text('main [aria-live=polite]'),end='; ')
    g.fill('#q','');n=0
    while g.locator('text=Показать ещё').count():g.click('text=Показать ещё');n+=1;g.wait_for_timeout(50)
    print('\nrows',g.locator('.row').count(),n);
    L=g.evaluate("[...document.querySelectorAll('.row')].map(a=>[a.querySelector('[role=img]')?.getAttribute('aria-label')||a.querySelector('.nm').innerText,a.getAttribute('href'),a.target,a.querySelector('.nm').offsetWidth,Math.round([...a.querySelectorAll('.nm>span:first-child')].map(x=>x.scrollWidth)[0])])")
    for r in L:
        if r[1] and r[1].startswith('http') and r[2]!='_blank':bug('target',r)
        if r[4]>r[3]+1:bug('name cut',r)
    g.fill('input[placeholder="Свой текст для примера"]','Привет');g.wait_for_timeout(100);g.select_option('main select','az');g.select_option('main select','thin')
    for o in g.locator('aside label').all():
        t=o.inner_text().split('\n');o.click();g.wait_for_timeout(15);k=g.inner_text('main [aria-live=polite]').split()[0]
        if k!=t[-1]:bug('filter count',t,k)
        o.click()
    # home
    g.goto(U+'index.html');g.wait_for_timeout(500)
    for i in range(12):g.click('button[aria-label="Случайный шрифт"]');g.wait_for_timeout(150)
    g.locator('input[aria-label="Жирность"]').fill('700') if False else None
    for L2 in('A','7','@','ё','Щ'):
        g.click(f'.abc button:text-is("{L2}")');g.wait_for_timeout(30);print(L2,g.locator('.cell').count(),end=' ')
    for i in range(9):g.click('button[aria-label="Вперёд"]');g.wait_for_timeout(40)
    g.fill('input[placeholder="Ваше название"]','Очень длинное название');g.wait_for_timeout(100);g.locator('section[aria-label="Шрифты в деле"]').screenshot(path='/tmp/t_car.png')
    # font
    g.goto(U+'f/open-sans.html');g.wait_for_timeout(500);g.click('button[aria-label="Убрать фото с фона"]');ph=g.locator('button[aria-label="Фото на фон"]');ph.click();g.click('button[aria-label="Жёлтый"]');g.click('button[aria-label="Другое фото"]');g.click('button[aria-label="Убрать фото с фона"]')
    g.hover('section[aria-label="Знаки"] button:nth-child(5)');print('\n',g.inner_text('section[aria-label="Знаки"] [aria-live=polite]'));g.check('text=Залить')
    # back, anchors, posters, voice no mic
    g.goto(U+'posters.html');g.wait_for_timeout(300);g.locator('.cover').first.click();g.wait_for_timeout(300);g.go_back();g.wait_for_timeout(300)
    if not g.locator('.pin').count():bug('back')
    g.goto(U+'voice.html');g.wait_for_timeout(300);g.click('.go');g.wait_for_timeout(500);print(g.inner_text('.tp'));g.fill('#w','');g.fill('#w','Здравствуйте');g.wait_for_timeout(100);print('input overflow',g.evaluate("(()=>{const w=document.querySelector('#w');return w.scrollWidth-w.clientWidth})()"));g.click('button[aria-expanded]');g.wait_for_timeout(100);g.screenshot(path='/tmp/t_voice.png');g.keyboard.press('Escape')
    # keyboard focus visible
    g.goto(U+'index.html');g.wait_for_timeout(300)
    for _ in range(3):g.keyboard.press('Tab')
    print(g.evaluate('document.activeElement.textContent.trim()'))
    b.close()
finally: sv.kill()
print(len(B),'bugs')
