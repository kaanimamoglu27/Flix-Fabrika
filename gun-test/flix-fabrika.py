exec((HERE / "tur_gun.py").read_text(encoding="utf-8"))
import re
PADS=re.findall(r"\{ id: '(\w+)', name: '[^']+', cost",pathlib.Path('kaynak/config.js').read_text())
KEY='flix_fabrika3'; OLD=dict(v=3,t2=1,t3=1,t4=1,money=3000,gems=40,unl=PADS[:19],tut=99,made=400,up={},staff={'tas':0,'kas':0},ctDone=5,ads={'day':'','n':0,'last':0},lastSeen=1); IDS=['sat','bolum','satis']; FIRST=10; BACK=15; DAYS=[2]; VAL="()=>JSON.parse(localStorage.getItem('flix_fabrika3')).gems"
def READY(g): g.p.wait_for_function("document.body.classList.contains('ready')"); time.sleep(3)
def FIRSTDO(g): g.tap('#mmPlay',2.5); g.ev("()=>FlixGun.step('sat')")
def MENU(g): g.tap('#menuB',1); g.tap('[data-a=home]',1.2)
def KART(g):
    g.tap('#mmPlay',2.5); g.tap('#menuB',1.2); g.tap('[data-a=karne]',1.5); g.p.wait_for_selector('#krnP canvas'); time.sleep(1); g.tap('#mAlt',.5)
