import re
CSS = '<style id="rt-css">@media(max-width:640px){table.rt{min-width:0!important;width:100%!important;display:block;border-radius:16px}table.rt thead{display:none}table.rt tbody,table.rt tr,table.rt td,table.rt tbody th{display:block;width:auto!important}table.rt tr{border-top:3px solid var(--ink,#1d1d1b);padding:8px 0}table.rt tbody tr:first-child{border-top:0}table.rt td,table.rt tbody th{border:0!important;padding:6px 14px!important;white-space:normal!important;text-align:right!important}table.rt td[data-label]::before,table.rt tbody th[data-label]::before{content:attr(data-label);display:block;font:700 13px Rubik,sans-serif;color:var(--c1,#b5432f);margin-bottom:2px}table.rt tr>*:first-child{font-weight:800;font-size:16.5px}table.rt tr:nth-child(even) td{background:transparent!important}}</style>'
def strip(h): return re.sub(r'<[^>]+>', '', h).strip()
def fix_table(m):
    t = m.group(0)
    if 'class="rt' in t or ' rt"' in t: return t
    rows = re.findall(r'<tr[^>]*>.*?</tr>', t, flags=re.S)
    if not rows: return t
    hdr = [strip(c) for c in re.findall(r'<th[^>]*>(.*?)</th>', rows[0], flags=re.S)]
    if not hdr: return t
    def fr(r):
        if r is rows[0]: return r
        i = [0]
        def fc(c):
            k = i[0]; i[0] += 1
            lab = hdr[k] if k < len(hdr) else ''
            if not lab or 'data-label' in c.group(1): return c.group(0)
            return f'<{c.group(1)} data-label="{lab}"{c.group(2)}>'
        return re.sub(r'<(td|th)([^>]*)>', fc, r)
    for r in rows[1:]: t = t.replace(r, fr(r), 1)
    t = re.sub(r'<table(?![^>]*class=)', '<table class="rt"', t, count=1)
    t = re.sub(r'<table([^>]*)class="([^"]*)"', lambda x: f'<table{x.group(1)}class="{x.group(2)} rt"' if 'rt' not in x.group(2).split() else x.group(0), t, count=1)
    return t
def apply(doc):
    if '<table' not in doc: return doc
    doc = re.sub(r'<table.*?</table>', fix_table, doc, flags=re.S)
    if 'id="rt-css"' not in doc: doc = doc.replace('</head>', CSS + '</head>', 1)
    return doc
if False:
    import glob
    n = 0
    for f in glob.glob('*/index.html'):
        s = open(f).read(); s2 = apply(s)
        if s2 != s: open(f, 'w').write(s2); n += 1
    print('עודכנו', n, 'עמודים')
TXT = [('עולה בדרך כלל 500 ₪', 'עולה בדרך כלל 500–600 ₪'), ('היא 850 ₪ + מע״מ', 'מתחילה מ-850 ₪ + מע״מ'), ('עלתה 1,200 ₪ + מע״מ', 'עלתה 1,200–1,500 ₪ + מע״מ')]
def prices(doc):
    def f(m):
        v = max(int(m.group(1).replace(',', '')), 400)
        return f'>החל\u00a0מ-{v:,}\u00a0₪<'
    doc = re.sub(r'>\s*(\d[\d,]{2,5})\s*(?:₪|ש&quot;ח|ש"ח|ש״ח)\s*<(?!/b>\s*<[^>]*>\s*מחיר התחלתי)', f, doc)
    for a, b in TXT: doc = doc.replace(a, b)
    return doc
_apply0 = apply
def apply(doc): return prices(_apply0(doc))

KVCSS = '<style id="kv-css">.kv{list-style:none;margin:16px 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}.kv li{background:#fff;border:2px solid var(--ink,#1d1d1b);border-inline-start:8px solid var(--c1,#b5432f);border-radius:14px;padding:12px 16px;line-height:1.65}.kv b{display:block;font:800 17px Rubik,sans-serif;margin-bottom:4px}.kv span{display:block;font-size:15.5px;color:#333}</style>'
def kv(doc):
    def f(m):
        items = re.findall(r'<span>(.*?)</span>', m.group(1), flags=re.S)
        if not items or max(len(strip(i)) for i in items) <= 40: return m.group(0)
        def li(b):
            h, sep, t = b.partition(':')
            return f'<li><b>{h.strip()}</b><span>{t.strip()}</span></li>' if sep and len(strip(h)) < 40 else f'<li><span>{b}</span></li>'
        return '<ul class="kv">' + ''.join(li(i) for i in items) + '</ul>'
    doc = re.sub(r'<p class="chips">(.*?)</p>', f, doc, flags=re.S)
    if 'class="kv"' in doc and 'id="kv-css"' not in doc: doc = doc.replace('</head>', KVCSS + '</head>', 1)
    return doc
_apply1 = apply
def apply(doc): return kv(_apply1(doc))

import illus
COMP = [(r'<div class="k-cards">(.*?)</div>\s*(?=<(?:h2|p|div class="(?!k-)|section|figure|/))', r'<div>', 'div'),]
def _inject(block, opener, textrx):
    used = set()
    def f(m):
        seg = m.group(0)
        if 'class="ill"' in seg: return seg
        t = strip(seg); h = re.search(r'<(h3|b)>(.*?)</\1>', seg, flags=re.S)
        ttl = strip(h.group(2)) if h else strip(m.group(2).split('</button>')[0])
        return m.group(1) + illus.svg(t, used, ttl) + m.group(2)
    return re.sub(textrx, f, block, flags=re.S)
def ills(doc):
    b0, b1 = doc.find('<main'), doc.find('</main>')
    if b0 < 0: return doc
    body = doc[b0:b1]
    # כל רכיב: מוצאים את העטיפה ומוסיפים איור לכל פריט בתוכה
    specs = [('k-cards', r'(<div>)(<h3>.*?</h3><p>.*?</p>)'), ('k-mo', r'(<div>)(<h3>.*?</h3><p>.*?</p>)'),
             ('k-steps', r'(<div><span>\d+</span>)(<h3>.*?</h3><p>.*?</p>)'), ('k-tl', r'(<li>)(<b>.*?</b><span>.*?</span>)'),
             ('k-tabs', r'(<button[^>]*>)([^<]*</button>)'), ('k-pick', r'(<button[^>]*>)([^<]*</button>)'),
             ('k-cmp', r'(<h3>)([^<]*</h3>)'), ('k-met', r'(<div><b>)([^<]*</b>)'), ('scq', r'(<div class="sc-q"[^>]*>)(<div><p>.*?</p>)'), ('kv', r'(<li>)(<b>.*?</b>.*?</li>|<span>.*?</span></li>)')]
    for cls, rx in specs:
        out, pos = [], 0
        for m in re.finditer(r'<(div|ol|ul) class="' + cls + r'"[^>]*>', body):
            if m.start() < pos: continue
            tag, d, k = m.group(1), 0, m.start()
            for t in re.finditer(r'<(/?)' + tag + r'\b[^>]*>', body[m.start():]):
                d += -1 if t.group(1) else 1
                if d == 0: k = m.start() + t.end(); break
            out.append(body[pos:m.start()]); out.append(_inject(body[m.start():k], None, rx)); pos = k
        out.append(body[pos:]); body = ''.join(out)
    # רשימת סימון ← כרטיסים עם איור
    def chkl(m):
        used = set(); lis = re.findall(r'<li>(.*?)</li>', m.group(1), flags=re.S)
        return '<ul class="kv">' + ''.join(f'<li>{illus.svg(strip(x), used)}<span>{x}</span></li>' for x in lis) + '</ul>'
    body = re.sub(r'<ul class="chk">(.*?)</ul>', chkl, body, flags=re.S)
    # בדיקה עצמית עם תיבות סימון ← בדיקה שאלה אחרי שאלה
    def chkb(m):
        blk = m.group(0)
        qs = [strip(x) for x in re.findall(r'<label><input type="checkbox"><span>(.*?)</span></label>', blk, flags=re.S)]
        rs = re.findall(r'<p class="res r(\d)"[^>]*>(.*?)</p>', blk, flags=re.S)
        if not qs or not rs: return blk
        T = {0: 'כנראה שאין מכרסם כרגע', 1: 'כדאי לבדוק מקרוב', 2: 'כנראה שיש מכרסם בבית'}
        return illus.scan(qs, [[int(k), T.get(int(k), ''), strip(v)] for k, v in rs], 'בדיקה עצמית', keep_id='chk')
    body = re.sub(r'<div class="chk" id="chk">.*?</p></div>', chkb, body, flags=re.S)
    doc = doc[:b0] + body + doc[b1:]
    if 'class="ill"' in doc and 'id="ill-css"' not in doc: doc = doc.replace('</head>', illus.CSS + '</head>', 1)
    if 'class="kv"' in doc and 'id="kv-css"' not in doc: doc = doc.replace('</head>', KVCSS + '</head>', 1)
    if 'class="scq"' in doc and 'id="sc-css"' not in doc:
        doc = doc.replace('</head>', illus.QCSS + '</head>', 1).replace('</body>', illus.QJS + '</body>', 1)
    return doc
_apply2 = apply
def apply(doc): return ills(_apply2(doc))

def radios(doc):
    b0, b1 = doc.find('<main'), doc.find('</main>')
    if b0 < 0: return doc
    body = doc[b0:b1]
    def bb(m):
        blk = m.group(0); qs = []
        for fs in re.findall(r'<fieldset>(.*?)</fieldset>', blk, flags=re.S):
            o = re.findall(r'value="(\d+)"><span>(.*?)</span>', fs)
            qs.append(('מה מתאים יותר למצב שלכם?', [(strip(t), int(v)) for v, t in o]))
        return illus.scan(qs, [[0, 'אפשר לנסות ללכוד לבד', 'הציבו מלכודת אחת בדיוק במקום שבו ראיתם את העכבר. אם הוא לא נלכד תוך יום או יומיים, הזמינו לוכד.'], [2, 'עדיף שלוכד מקצועי יטפל בזה', 'ייתכן שיש בבית יותר ממכרסם אחד, ובלי לדעת איפה הוא מסתתר קשה מאוד ללכוד אותו לבד.']], 'מאזניים: לבד או לוכד?', keep_id='sc')
    body = re.sub(r'<div class="scale" id="sc">.*?</p></div>', bb, body, flags=re.S)
    def vs(m):
        blk = m.group(0); qs = []
        for q in re.findall(r'<div class="q">(.*?)</div>', blk, flags=re.S):
            h = re.sub(r'^\d+\.\s*', '', strip(re.search(r'<b>(.*?)</b>', q).group(1)))
            qs.append((h, [(strip(t), int(v)) for v, t in re.findall(r'value="(\d+)">([^<]*)</label>', q)]))
        R = {k: strip(v) for k, v in re.findall(r'<div data-r="(\w+)" hidden>(.*?)</div>', blk, flags=re.S)}
        sp = lambda x: (x.split(' ', 2)[0] + ' ' + x.split(' ', 2)[1], x.split(' ', 2)[2]) if x else ('', '')
        t = lambda k: [sp(R[k])[0], sp(R[k])[1]]
        return illus.scan(qs, [[0] + t('mouse'), [3] + t('unk'), [6] + t('rat')], 'מי מסתובב אצלכם?', keep_id='s3')
    body = re.sub(r'<div class="quiz" id="s3">.*?</div></div></div>', vs, body, flags=re.S)
    doc = doc[:b0] + body + doc[b1:]
    if 'class="scq"' in doc and 'id="sc-css"' not in doc:
        doc = doc.replace('</head>', illus.QCSS + '</head>', 1).replace('</body>', illus.QJS + '</body>', 1)
    return doc
_apply3 = apply
def apply(doc): return ills(radios(_apply3(doc)))
if __name__ == '__main__':
    import glob
    n = 0
    for f in glob.glob('*/index.html'):
        s = open(f).read(); s2 = apply(s)
        if s2 != s: open(f, 'w').write(s2); n += 1
    print('עודכנו', n, 'עמודים')
