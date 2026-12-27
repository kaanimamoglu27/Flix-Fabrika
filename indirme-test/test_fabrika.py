#!/usr/bin/env python3
"""Flix Fabrika 2.7: real Chrome, real touches. Usage: python3 test_fabrika.py <repo> <out>"""
import base64, json, pathlib, re, sys, threading, http.server, functools, time
from playwright.sync_api import sync_playwright
REPO, OUT = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve(); OUT.mkdir(parents=True, exist_ok=True)
HERE = pathlib.Path(__file__).resolve().parent
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(REPO))); threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:%d/' % srv.server_port
PADS = re.findall(r"\{ id: '(\w+)', name: '[^']+', cost", (REPO / 'kaynak/config.js').read_text())
res = []
def ok(c, t): res.append(bool(c)); print(('ok   ' if c else 'FAIL ') + t, flush=True)
def save(n, **k):
    d = dict(v=3, t2=1, t3=1, t4=1, money=300, gems=40, unl=PADS[:n], tut=99, made=n * 23, up={}, staff={'tas': 0, 'kas': 0}, ctDone=n // 2, ads={'day': '', 'n': 0, 'last': 0}, cos={'skin': 'kraliyet', 'acc': 'sapka', 'floor': 'nane', 'wskin': 'karisik', 'wacc': 'kask', 'own': ['kraliyet', 'yok', 'sapka', 'nane', 'karisik', 'kask']}, paid={}, txn=[], bonus={}, ipm=n * 40, earn=n * n * 75, lastInter=0)
    d.update(k); return d
LAST = [None]
class G:
    def __init__(s, b, size=(844, 390), sv=None, native=None, lang='tr-TR', extra='', path=None, debug=True):
        s.ctx = b.new_context(viewport={'width': size[0], 'height': size[1]}, device_scale_factor=2, has_touch=True, is_mobile=True, locale=lang, accept_downloads=True); s.errs = []
        if native is not None: s.ctx.add_init_script('window.__opt=%s;' % json.dumps(native) + (HERE / 'mock.js').read_text())
        if sv is not None: s.ctx.add_init_script("if(!sessionStorage.__s){sessionStorage.__s=1;localStorage.setItem('flix_fabrika3',%s);}" % json.dumps(json.dumps(sv)))
        if sv is not None: s.ctx.add_init_script("if(!localStorage.flix_gun_v1){const d=new Date();localStorage.flix_gun_v1=JSON.stringify({old:1,st:{},rounds:5,last:Date.now(),day:d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()})}")
        if extra: s.ctx.add_init_script(extra)
        s.p = LAST[0] = s.ctx.new_page(); s.p.set_default_timeout(60000); s.p.on('pageerror', lambda e: s.errs.append(str(e)))
        s.p.goto(BASE + (path or ('app/www/index.html' if native is not None else 'index.html')) + ('?debug' if debug else '')); s.p.wait_for_function("document.body.classList.contains('ready')"); s.w(3500)
    def w(s, ms): s.p.wait_for_timeout(ms)
    def ev(s, j): return s.p.evaluate(j)
    def shot(s, n): s.p.screenshot(path=str(OUT / (n + '.png')))
    def tap(s, sel):  # a real touch at the middle of the button (some buttons pulse, so Playwright's own tap would wait for ever)
        l = s.p.locator(sel).first; l.wait_for(state='visible'); s.ev("(()=>{const e=document.querySelector(%s),r=e.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)e.scrollIntoView({block:'center'})})()" % json.dumps(sel)); q = l.bounding_box()
        for _ in range(30):  # panels slide in: wait until the middle stands still
            s.w(200); o, q = q, l.bounding_box()
            if abs(o['x'] + o['width'] / 2 - q['x'] - q['width'] / 2) + abs(o['y'] + o['height'] / 2 - q['y'] - q['height'] / 2) < 2 and 0 < q['x'] + q['width'] / 2 < s.p.viewport_size['width'] and 0 < q['y'] + q['height'] / 2 < s.p.viewport_size['height']: break
        s.p.touchscreen.tap(q['x'] + q['width'] / 2, q['y'] + q['height'] / 2)
    def still(s, on=True): s.ev('()=>{window.__still=%s}' % ('true' if on else 'false')); s.w(300)
    def play(s): s.tap('#mmPlay'); s.p.wait_for_function("!document.body.classList.contains('menu')"); s.w(900)
    def close(s, t): ok(not s.errs, t + ': no page errors %s' % s.errs[:2]); s.ctx.close()
FIT = """(sel)=>{const r=document.querySelector(sel).getBoundingClientRect(),bad=[];if(r.left<-1||r.top<-1||r.right>innerWidth+1||r.bottom>innerHeight+1)bad.push('outside '+[r.left,r.top,r.right,r.bottom].map(Math.round));
 document.querySelectorAll(sel+' button').forEach(e=>{if(!e.offsetParent)return;const q=e.getBoundingClientRect();if(q.bottom>innerHeight+1||q.right>innerWidth+1||q.left<-1||q.top<-1)bad.push('button outside: '+e.textContent);if(e.scrollWidth>e.clientWidth+2)bad.push('cut: '+e.textContent);});return bad;}"""
def card(g, n):
    d = g.ev("()=>{const c=document.querySelector('#krnP canvas');return c&&[c.width,c.height,c.toDataURL('image/png')]}"); ok(d and d[0] == 1080 and d[1] == 1350, n + ': card is 1080x1350')
    if d: (OUT / (n + '.png')).write_bytes(base64.b64decode(d[2].split(',')[1]))
def first(b):
    for loc, want in [('tr-TR', 'tr'), ('de-DE', 'de'), ('pt-BR', 'en'), ('en-US', 'en')]:
        g = G(b, lang=loc); ok(g.ev("()=>document.documentElement.lang") == want, 'first start %s opens in %s' % (loc, want))
        g.shot('ilk-menu-' + loc[:2]); g.play(); g.w(1500); g.shot('ilk-oyun-' + loc[:2]); ok(g.ev("()=>document.querySelector('#goal').classList.contains('show')"), 'first seconds: a goal is shown: ' + g.ev("()=>document.querySelector('#goal').textContent")); g.close('first ' + loc)
def cards(b):
    for n, lang, size, tag in [(7, 'tr-TR', (568, 320), 'kucuk'), (19, 'tr-TR', (844, 390), 'orta'), (19, 'en-US', (568, 320), 'kucuk-en'), (len(PADS), 'en-US', (932, 430), 'buyuk-en'), (len(PADS), 'tr-TR', (932, 430), 'buyuk'), (19, 'tr-TR', (390, 844), 'dik')]:
        up = {'spd': 4, 'cap': 6, 'kar': 6, 'cek': 3} if n > 15 else {}; g = G(b, size, save(n, up=up, staff={'tas': min(6, n // 5), 'kas': 0}), lang=lang); g.play(); g.w(1500); g.shot('oyun-' + tag)
        g.tap('#menuB'); g.p.wait_for_function("document.querySelector('#sheet').classList.contains('show')"); g.w(700); g.shot('ayarlar-' + tag); g.tap('[data-a=karne]'); g.p.wait_for_selector('#krnP canvas'); g.w(1100); g.shot('karne-' + tag); card(g, 'kart-' + tag); bad = g.ev("sel=>(%s)(sel)" % FIT, ) if False else g.p.evaluate(FIT, '#mCard'); ok(not bad, 'karne fits %s %s' % (size, bad))
        with g.p.expect_download() as d: g.tap('#mAlt')
        ok(d.value.suggested_filename == 'flix-fabrika.png', 'web: picture downloaded'); g.w(300); ok(g.ev("()=>document.querySelector('#modal').classList.contains('show')"), 'card stays open after sharing'); g.tap('#mOk'); g.w(700); ok(not g.ev("()=>document.querySelector('#modal').classList.contains('show')"), 'DEVAM closes it'); g.shot('oyun-sonra-' + tag); g.close(tag)
    g = G(b, (844, 390), save(12, earn=None)); s = g.ev("()=>{}")
    g.close('old save')
def milestone(b):
    i = PADS.index('bina'); g = G(b, (844, 390), save(i, money=5000, lastInter=1), native={'prices': {}}); g.play(); g.w(500)
    pos = g.ev("()=>__fb.padPos('bina')"); g.ev("([x,z])=>__fb.tp(x,z)" if False else "()=>{const p=__fb.padPos('bina');__fb.tp(p[0],p[1]);}"); g.p.wait_for_function("__fb.SV.unl.includes('bina')", timeout=90000); g.p.wait_for_selector('#krnP canvas', timeout=90000); g.w(100)
    ok(g.ev("()=>document.querySelector('#mOk').disabled"), 'milestone: buttons are locked at first'); g.w(900); g.shot('donum-noktasi'); g.w(4000); ok(not g.ev("()=>__log.some(x=>x[0]==='ad')"), 'milestone with an overdue ad: nothing opens by itself')
    b1 = g.p.locator('#mOk').bounding_box(); x, y = b1['x'] + b1['width'] / 2, b1['y'] + b1['height'] / 2; g.p.touchscreen.tap(x, y); g.p.touchscreen.tap(x, y); g.w(3500); ok(not g.ev("()=>__log.some(x=>x[0]==='ad')"), 'milestone DEVAM (double tap): no ad'); g.close('milestone')
MASH = "()=>{window.__mash=(x,y,ms)=>new Promise(r=>{const t0=performance.now(),i=setInterval(()=>{const e=document.elementFromPoint(x,y)||document.body;if(e.tagName!=='CANVAS')for(const [C,k] of [[PointerEvent,'pointerdown'],[PointerEvent,'pointerup'],[MouseEvent,'click']])e.dispatchEvent(new C(k,{bubbles:true,cancelable:true,clientX:x,clientY:y,pointerId:7}));if(performance.now()-t0>ms){clearInterval(i);r()}},90)})}"
def ads(b):
    # overdue interstitial: closing a panel may only bring the break card; the ad needs DEVAM; a fast double tap never lands on the ad.
    # A watcher inside the page presses DEVAM the moment the card shows and again after 0.3 / 0.6 / 0.9 s: those presses must do nothing.
    WATCH = "()=>{window.__w=[];const M=document.querySelector('#modal'),o=new MutationObserver(()=>{if(!M.classList.contains('show'))return;o.disconnect();const t0=performance.now(),k=document.querySelector('#mOk'),p=()=>{k.click();__w.push([Math.round(performance.now()-t0),k.disabled,M.classList.contains('show'),!!document.querySelector('#flixAdGate')])};p();for(const t of [300,600,900])setTimeout(p,t)});o.observe(M,{attributes:true})}"
    for mode in ('bekle', 'cift', 'surekli'):
        g = G(b, (844, 390), save(12, lastInter=1), native={'prices': {}}); g.play(); g.tap('#menuB'); g.p.wait_for_function("document.querySelector('#sheet').classList.contains('show')"); g.still(); g.w(1500); g.ev(WATCH); ok(not g.ev("()=>__log.some(x=>x[0]==='ad')"), 'panel open: no ad'); g.tap('#shX'); g.p.wait_for_function("document.querySelector('#modal').classList.contains('show')", polling=100); g.w(1300)
        W = g.ev("()=>__w"); print(W); ok(len(W) == 4 and all(d and m and not k for _, d, m, k in W), 'break card: presses in the first second are ignored')
        if mode == 'bekle': g.shot('kisa-mola'); g.w(6000); ok(not g.ev("()=>__log.some(x=>x[0]==='ad')") and g.ev("()=>document.querySelector('#modal').classList.contains('show')"), 'waiting 6 s on the card: no ad by itself'); g.close('ads bekle'); continue
        q = g.p.locator('#mOk').bounding_box(); x, y = q['x'] + q['width'] / 2, q['y'] + q['height'] / 2
        if mode == 'cift':
            g.p.touchscreen.tap(x, 5); g.w(800); g.p.touchscreen.tap(x, y); g.p.touchscreen.tap(x, y); g.w(250); g.shot('reklam-perdesi'); g.w(3500); L = g.ev("()=>__log"); d = [e[2] for e in g.ev("()=>__ev") if e[0] == 'pointerdown'][-2:]; print('tap gap', d[1] - d[0], 'ms, ad after', [v[2] - d[1] for v in L if v[0] == 'ad'], 'ms')
            ok(d[1] - d[0] < 700, 'the two taps were a fast double tap'); ok(sum(k == 'ad' for k, *_ in L) == 1, 'DEVAM then opens one ad')
        else: g.ev(MASH); g.ev('()=>__mash(%d,%d,4500)' % (x, y)); g.w(1500); L = g.ev("()=>__log"); ok(not any(k == 'ad' for k, *_ in L), 'tapping without a pause: the ad is skipped')
        ok(g.ev("()=>__adTaps") == 0, mode + ': no tap landed on the ad'); g.close('ads ' + mode)
def native(b):
    PR = {'fab_gems_100': ['₺29,99', 29990000], 'fab_gems_300': ['₺79,99', 79990000], 'fab_gems_800': ['₺179,99', 179990000], 'fab_gems_2000': ['₺399,99', 399990000], 'fab_starter': ['₺49,99', 49990000], 'fab_noads': ['₺89,99', 89990000], 'fab_vip': ['₺149,99', 149990000]}
    for share, want in (('ok', 'Arkadaşına meydan oku'), ('cancel', 'Arkadaşına meydan oku'), ('fail', 'Gönderilemedi, tekrar dene')):
        g = G(b, (844, 390), save(12), native={'prices': PR, 'share': share}); g.play(); g.tap('#menuB'); g.p.wait_for_function("document.querySelector('#sheet').classList.contains('show')"); g.still(); g.w(900); g.tap('[data-a=karne]'); g.p.wait_for_selector('#krnP canvas'); g.w(1000); g.tap('#mAlt'); g.p.wait_for_function('__sent.length', polling=100); g.w(500); s = g.ev("()=>[__file&&[__file.path,__file.directory,__file.data.slice(0,8)],__sent[0]]"); print(s)
        ok(s[0] and s[0][0] == 'flix-fabrika.png' and s[0][1] == 'CACHE' and s[0][2] == 'iVBORw0K' and s[1]['files'] == ['file:///cache/flix-fabrika.png'] and 'indir/fabrika/' in s[1]['text'], 'native share sheet gets the picture and text (%s)' % share); ok(g.ev("()=>document.querySelector('#mAlt').textContent") == want, share + ' -> ' + want); g.shot('paylas-' + share); g.close('share ' + share)
    for lang in ('tr-TR', 'en-US'):
        for size, tag in (((568, 320), 'kucuk'), ((932, 430), 'buyuk')):
            g = G(b, size, save(12), native={'prices': PR}, lang=lang); g.play(); g.tap('#shopB'); g.still(); g.w(1500); g.shot('magaza-%s-%s' % (tag, lang[:2])); ok(g.ev("()=>document.querySelectorAll('[data-a^=\"iap:\"]').length") == 7, 'shop lists 7 products'); t = g.ev("()=>document.querySelector('#shBody').innerText"); ok(t.count('EN UYGUN') + t.count('BEST VALUE') == 1 and 'POP' not in t, 'one true best-value label'); ok('₺399,99' in t, 'store price shown'); ok('geri yükle' in t or 'Restore' in t, 'restore button'); g.ev("()=>{document.querySelector('#shBody').scrollTop=9999}"); g.w(300); g.shot('magaza-alt-%s-%s' % (tag, lang[:2])); g.close('shop')
        g = G(b, (568, 320), save(12), native={'prices': {}, 'platform': 'android'}, lang=lang); g.play(); g.w(9000); g.tap('#shopB'); g.still(); g.w(1500); g.shot('magaza-urun-yok-' + lang[:2]); t = g.ev("()=>document.querySelector('#shBody').innerText"); print(t); ok(g.ev("()=>document.querySelectorAll('[data-a^=\"iap:\"]').length") == 0 and ('açık değil' in t or 'not open' in t), 'no products: explained, nothing sellable'); g.close('no products')
    g = G(b, (844, 390), save(12), native={'prices': PR}, extra="localStorage.setItem('flix_review_v1',JSON.stringify({rounds:9,days:3,day:'x',sessions:4,asks:[],ver:'',wait:0}));"); g.w(3000); ok(not g.ev("()=>__log.some(x=>x[0]==='review')"), 'no rating window on launch'); g.play(); g.tap('#menuB'); g.p.wait_for_function("document.querySelector('#sheet').classList.contains('show')"); g.still(); g.w(900); g.tap('[data-a=home]'); g.still(False); g.w(4500); ok(g.ev("()=>__log.filter(x=>x[0]==='review').length") == 1, 'rating window once, back in the main menu'); g.close('review')
with sync_playwright() as pw:
    b = pw.chromium.launch(channel='chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for t in (first, cards, milestone, ads, native):
        if len(sys.argv) > 3 and t.__name__ not in sys.argv[3:]: continue
        try: t(b)
        except Exception as e:
            try: LAST[0].screenshot(path=str(OUT / ('cokme-' + t.__name__ + '.png'))); print(LAST[0].evaluate('()=>[document.body.className,window.__log,(window.__ev||[]).slice(-25),(()=>{const e=document.querySelector("#shX").getBoundingClientRect(),q=document.elementFromPoint(e.left+9,e.top+9);return [e.left,e.top,q&&(q.id||q.outerHTML.slice(0,80))]})()]'))
            except Exception as x: print(x)
            ok(False, t.__name__ + ' crashed: ' + str(e)[:600])
    b.close()
print('%d/%d passed' % (sum(res), len(res))); (OUT / 'ozet.txt').write_text('%d/%d passed' % (sum(res), len(res)))
