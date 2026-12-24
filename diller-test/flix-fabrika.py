import re
PADS = re.findall(r"\{ id: '(\w+)', name: '[^']+', cost", pathlib.Path('kaynak/config.js').read_text())
def sv(n): return dict(v=3, t2=1, t3=1, t4=1, money=3000, gems=40, unl=PADS[:n], tut=99, made=n * 23, up={}, staff={'tas': 1, 'kas': 0}, ctDone=n // 2, ads={'day': '', 'n': 0, 'last': 0})
def wait(g): g.p.wait_for_function("document.body.classList.contains('ready')"); time.sleep(3)
def ilk(b, l, d):
    g = P(b, l, d); wait(g); print('dil', l, g.ev("()=>[document.documentElement.lang,FlixI18n.lang,localStorage.flixLegalLang]")); g.scan('01-menu'); g.tap('#mmLang', 1); g.scan('02-dil'); g.tap('#shX', .8); g.tap('#mmPlay', 3); g.scan('03-oyun'); g.end()
def ekranlar(b, l, d):
    g = P(b, l, d, 'flix_fabrika3', sv(19)); wait(g); g.scan('10-menu'); g.tap('#mmPlay', 2.5); g.scan('11-oyun'); g.tap('#menuB', 1.2); g.scan('12-ayar'); g.tap('[data-a=howto]', 1); g.scan('13-nasil'); g.tap('#shX')
    g.tap('#shopB', 1.2); n = g.ev("()=>document.querySelectorAll('#shTabs button').length")
    for i in range(max(1, n)):
        if n: g.ev("i=>document.querySelectorAll('#shTabs button')[i].click()", i); time.sleep(.7)
        g.scan('14-panel%d' % i); g.ev("()=>{const e=document.querySelector('#shBody');e.scrollTop=e.scrollHeight}"); g.scan('14-panel%d-alt' % i)
    g.tap('#shX'); g.tap('#menuB', 1.2); g.tap('[data-a=karne]', 1.5); g.p.wait_for_selector('#krnP canvas'); time.sleep(1); g.scan('15-karne'); (OUT / ('kart-karne-%s-%s.png' % (l, d))).write_bytes(base64.b64decode(g.ev("()=>document.querySelector('#krnP canvas').toDataURL('image/png')").split(',')[1])); g.tap('#mAlt', .5); g.card('karne2'); g.end()
STEPS = [ilk, ekranlar]
