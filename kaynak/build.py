import base64, re, subprocess, sys, os
here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'flix-fabrika.html')
subprocess.run(['npx', 'esbuild', 'game.js', '--bundle', '--format=iife', '--minify', '--target=es2020', '--outfile=bundle.js', '--log-level=warning'], cwd=here, check=True)
fd = os.path.join(here, '..', 'fonts')
# fonts/ repoda yok: yoksa aynı yazı tipleri yayındaki ../index.html'in içinden alınır (sıra, aile, kalınlık ve aralık eşleşmeli)
old = {} if os.path.isdir(fd) else {(m[0], m[1], m[2], m[4]): m[3] for m in re.findall(r"@font-face\{font-family:(\w+);font-style:(\w+);font-weight:(\d+);font-display:block;src:url\(data:font/woff2;base64,([^)]+)\) format\('woff2'\)(?:;unicode-range:([^}]+))?\}", open(os.path.join(here, '..', 'index.html'), encoding='utf-8').read())}
def ff(fam, file, w, st='normal', rng=None):
    b = old[(fam, st, str(w), rng or '')] if old else base64.b64encode(open(os.path.join(fd, file), 'rb').read()).decode()
    return "@font-face{font-family:%s;font-style:%s;font-weight:%s;font-display:block;src:url(data:font/woff2;base64,%s) format('woff2')%s}" % (fam, st, w, b, (';unicode-range:' + rng) if rng else '')
fonts = ''.join([ff('BC', 'barlow-condensed-latin-900-italic.woff2', 900, 'italic'), ff('BC', 'barlow-condensed-latin-ext-900-italic.woff2', 900, 'italic', 'U+0100-024F'),
  ff('R', 'rubik-latin-400-normal.woff2', 400), ff('R', 'rubik-latin-ext-400-normal.woff2', 400, 'normal', 'U+0100-024F'),
  ff('R', 'rubik-latin-500-normal.woff2', 500), ff('R', 'rubik-latin-ext-500-normal.woff2', 500, 'normal', 'U+0100-024F'),
  ff('R', 'rubik-latin-700-normal.woff2', 700), ff('R', 'rubik-latin-ext-700-normal.woff2', 700, 'normal', 'U+0100-024F'),
  ff('R', 'rubik-latin-800-normal.woff2', 800), ff('R', 'rubik-latin-ext-800-normal.woff2', 800, 'normal', 'U+0100-024F')])
logo = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(here, 'logo.webp'), 'rb').read()).decode()
html = open(os.path.join(here, 'shell.html')).read().replace('/*FONTS*/', fonts).replace('/*LOGO*/', logo)
js = open(os.path.join(here, 'bundle.js')).read().replace('</script', '<\\/script')
ads = ''.join('window.AD_%s="data:image/webp;base64,%s";' % (k, base64.b64encode(open(os.path.join(here, f), 'rb').read()).decode()) for k, f in [('RUSH', 'ad_rush.webp'), ('F321', 'ad_321.webp')])
import glob
hw = ''
for L in ('tr', 'en'):
    fs = [os.path.join(here, 'howto', 'w', '%s_%s.webp' % (L, n)) for n in ('tuy', 'makine', 'montaj', 'test', 'kasa', 'pad')]
    hw += 'window.HOWTO_%s=[%s];' % (L.upper(), ','.join('"data:image/webp;base64,%s"' % base64.b64encode(open(f, 'rb').read()).decode() for f in fs if os.path.exists(f)))
html = html.replace('/*ADS*/', ads).replace('/*HOWTO*/', hw)
html = html.replace('<script>/*SHARE*/</script>', '<script>/*SHARE*/</script>\n<script>/* FLIX gun */\n' + open(os.path.join(here, 'flix-gun.js'), encoding='utf-8').read() + '</script>')
html = html.replace('/*INTRO*/', open(os.path.join(here, 'intro.html')).read()).replace('/*GAME*/', js).replace('/*SHARE*/', open(os.path.join(here, '..', 'app', 'www', 'flix-share.js'), encoding='utf-8').read()).replace('/*SES*/', open(os.path.join(here, 'flix-ses.js'), encoding='utf-8').read() + open(os.path.join(here, 'ses.js'), encoding='utf-8').read())
# FLIX i18n (6 languages): ../i18n/flix-i18n.js + the translation table, right after the charset
sys.path.insert(0, os.path.join(here, '..', 'i18n')); import apply_i18n
blk, _ = apply_i18n.block(); m = re.search(r'<meta charset="?[uU][tT][fF]-8"?\s*/?>', html); assert m, 'charset'; html = html[:m.end()] + '\n' + blk + '\n' + html[m.end():]
open(out, 'w').write(html); print(out, len(html) // 1024, 'KB')
