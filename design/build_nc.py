# בונה משותף לעמודי ערים בלי כרטיס נתונים
import sys, re, json, subprocess
sys.path.insert(0, '/home/claude/mc/design'); sys.path.insert(0, '/home/claude/scr')
from pagekit import *
from oldx import extract
from PIL import Image
V = '/home/claude/mc/imgs/vault/loched/'
D0 = '/home/claude/mc/design/'
EMO = re.compile(r'^([\U0001F000-\U0001FAFF☀-➿][️]?)\s*')
# המרה לגוף ראשון + 24/6 + מחיר – משותף לכל הערים
COMMON = [('24 שעות ביממה', '24/6'), ('24 שעות', '24/6'), ('24/7', '24/6'), ('אנו מציעים לכם', 'אני מציע לכם'), ('אנו מציעים', 'אני מציע'), ('מ-300 ₪', 'מ-400 ₪'), ('\xa0', ' ')]
def fx(x, extra=()):
    for a, b in list(extra) + COMMON: x = x.replace(a, b)
    return x
def P(x): return f'<p>{x}</p>\n'
def L(x, a):
    assert a in x, a
    return x.replace(a, f'<a href="#">{a}</a>', 1)
def old(slug, extra=(), drop=()):
    url = '/doc/' + slug
    o, f = extract(url)
    head = o[0].split(' | ')[1:]
    secs = []; cur = None
    for ln in o[1:]:
        m = re.match(r'(h1|h2|h3|p): (.*)', ln)
        if not m: continue
        t, x = m.groups(); x = fx(x, extra)
        if t == 'h1': continue
        if t == 'h2': cur = [x, []]; secs.append(cur)
        elif cur is not None and not any(d in x for d in drop): cur[1].append(x)
    faqs = [(fx(q, extra), fx(a, extra)) for q, a in (l.split('|')[2:4] for l in f)]
    return [fx(h, extra) for h in head], secs, faqs
def rows(lines):
    """ממיר שורות לפסקאות/רשימות לפי הסימן בתחילת השורה"""
    out = ''; buf = []; kind = None
    def flush():
        nonlocal out, buf, kind
        if not buf: return
        if kind == 'ul': out += '<ul class="ul">' + ''.join(f'<li>{b}</li>' for b in buf) + '</ul>\n'
        elif kind == 'ol': out += '<ol class="ol">' + ''.join(f'<li>{b}</li>' for b in buf) + '</ol>\n'
        elif kind == 'emo': out += '<div class="ico">' + ''.join(f'<div><span>{b}</span></div>' for e, b in buf) + '</div>\n'
        elif kind == 'chip' and max(len(b) for b in buf) > 40:
            def _kv(b):
                h, sep, t = b.partition(':')
                return f'<li><b>{h.strip()}</b><span>{t.strip()}</span></li>' if sep and len(h) < 40 else f'<li><span>{b}</span></li>'
            out += '<ul class="kv">' + ''.join(_kv(b) for b in buf) + '</ul>\n'
        elif kind == 'chip': out += '<p class="chips">' + ''.join(f'<span>{b}</span>' for b in buf) + '</p>\n'
        buf = []; kind = None
    for x in lines:
        if x.startswith('* '): k, v = 'ul', x[2:]
        elif re.match(r'^\d+\. ', x): k, v = 'ol', re.sub(r'^\d+\. ', '', x)
        elif x.startswith('√'): k, v = 'chip', x.lstrip('√ ').strip()
        elif EMO.match(x): k, v = 'emo', (EMO.match(x).group(1), EMO.sub('', x))
        else: k, v = 'p', x
        if k != kind: flush()
        if k == 'p': out += P(v)
        else: kind = k; buf.append(v)
    flush(); return out
def table(cells, ncol, cls='tbl'):
    h = cells[:ncol]; r = [cells[i:i + ncol] for i in range(ncol, len(cells), ncol)]
    return (f'<div class="tw"><table class="{cls}"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in h) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in r) + '</tbody></table></div>\n')
def imgs(dirn, pairs):
    import os; os.makedirs(D0 + dirn + '/img', exist_ok=True)
    for f in ['style.css', 'common.js']: subprocess.run(['cp', D0 + 'c-tel-aviv/' + f, D0 + dirn + '/'])
    for f in ['yehuda.jpg', 'license-yehuda.jpg']: subprocess.run(['cp', D0 + 'c-tel-aviv/img/' + f, D0 + dirn + '/img/'])
    sz = {}
    for s, d in pairs:
        im = Image.open(V + s).convert('RGB')
        if im.width > 900: im = im.resize((900, round(im.height * 900 / im.width)))
        im.save(D0 + dirn + '/img/' + d, quality=82, optimize=True); sz[d] = im.size
    return sz
BASE_NC = r'''
.ul{margin:12px 0;padding-inline-start:22px}.ul li{margin:6px 0;line-height:1.7}
.ol{margin:12px 0;padding-inline-start:24px}.ol li{margin:8px 0;line-height:1.7}
.kv{list-style:none;margin:16px 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}.kv li{background:#fff;border:2px solid var(--ink);border-inline-start:8px solid var(--c1,#b5432f);border-radius:14px;padding:12px 16px;line-height:1.65}.kv b{display:block;font:800 17px Rubik;margin-bottom:4px}.kv span{display:block;font-size:15.5px;color:#333}.chips{display:flex;flex-wrap:wrap;gap:8px}.chips span{border:2px solid var(--ink);border-radius:999px;padding:5px 14px;background:#fff;font:600 15px Assistant}
.ico{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px;margin:14px 0;counter-reset:ic}.ico>div{counter-increment:ic;position:relative;background:#fff;border:2px solid var(--ink);border-inline-start:8px solid var(--beam);border-radius:14px;padding:12px 14px 12px 40px;font:600 15.5px/1.55 Assistant}.ico>div::after{content:counter(ic,decimal-leading-zero);position:absolute;top:10px;left:12px;font:800 13px Rubik;color:var(--mute)}.ico>div:nth-child(3n+2){border-inline-start-color:var(--act2)}.ico>div:nth-child(3n){border-inline-start-color:var(--ink)}
.tw{overflow-x:auto;margin:16px 0}.tbl{width:100%;min-width:520px;border-collapse:separate;border-spacing:0;border:3px solid var(--ink);border-radius:16px;overflow:hidden;background:#fff;font-size:15.5px}
.tbl th{background:var(--ink);color:#fff;font:700 15px Rubik;padding:10px;text-align:right}.tbl td{padding:10px;border-top:1px solid var(--line);border-inline-start:1px solid var(--line);vertical-align:top;line-height:1.6}
.one{margin:18px 0}.one img{width:100%;max-width:400px;display:block;border-radius:20px;border:3px solid var(--ink)}.one figcaption{font-size:14px;color:var(--mute);margin-top:6px}
'''
def fig(src, alt, w, h, cap): return f'<figure class="one"><img src="img/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"><figcaption>{cap}</figcaption></figure>\n'
def check(path, words=('שלנו', 'אנו ', 'אנחנו', 'נגיע', 'נשמח', '24 שעות', '24/7', '300 ₪', 'u003c', 'מאיתנו', 'אצלנו')):
    import html
    s = open(path, encoding='utf-8').read()
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script(?![^>]*ld)[\s\S]*?</script>|<style[\s\S]*?</style>', '', s)))
    for k in words:
        f = re.findall('.{0,40}' + re.escape(k) + '.{0,25}', t)
        if f: print('!!', k, f[:3])
def hero_noimg(crumb3, kicker, h1, sub, lead, cta_wa='שלחו תמונה בוואטסאפ'):
    h = hero('אזורי שירות', crumb3, kicker, h1, sub, lead, 'x.jpg', '', 1, 1, '', cta_wa)
    h = re.sub(r'<figure>.*?</figure>', '', h, flags=re.S)
    return h.replace('<section class="ph">', '<section class="ph noimg">', 1)
NOIMG_CSS = '.ph.noimg .wrap{grid-template-columns:minmax(0,820px)!important;justify-content:start}.ph.noimg .wrap>div{max-width:820px}\n'
