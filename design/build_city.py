import sys, re, json
sys.path.insert(0, '/home/claude/mc/design')
from pagekit import *

RAW = open('/tmp/old_cities.txt', encoding='utf-8').read()

def city_old(url):
    blk = RAW.split('===== ' + url + ' |', 1)[1].split('\n===== ', 1)[0]
    head = blk.split('\n', 1)[0].split(' | ')
    secs = []; cur = None
    for ln in blk.split('\n')[1:]:
        m = re.match(r'(h2|h3|p): (.*)', ln)
        if not m: continue
        t, x = m.groups()
        if t == 'h2': cur = [x, []]; secs.append(cur)
        elif cur: cur[1].append(x)
    faq = [(q, a.replace('\\u0027', "'")) for q, a in re.findall(r'^FAQ\|' + re.escape(url) + r'\|([^|]+)\|(.+)$', RAW, re.M)]
    return head, secs, faq

def city_data(name):
    for ln in open('/home/claude/mc/design/city_data.txt', encoding='utf-8'):
        if ln.startswith(name + '|'):
            c, n, p25, med, p75, kw, m, y = ln.strip().split('|')
            kw = {k[:-len(re.search(r'\d+$', k).group())]: int(re.search(r'\d+$', k).group()) for k in kw.split(',') if k}
            m = {int(a): int(b) for a, b in (x.split('x') for x in m.split(',') if x)}
            y = {int(a): int(b) for a, b in (x.split('x') for x in y.split(',') if x)}
            return dict(n=int(n), p25=int(p25), med=int(med), p75=int(p75), kw=kw, m=m, y=y)

MONTHS = ['ינואר', 'פברואר', 'מרץ', 'אפריל', 'מאי', 'יוני', 'יולי', 'אוגוסט', 'ספטמבר', 'אוקטובר', 'נובמבר', 'דצמבר']
PLACES = [('אסלה', '🚽', 'אסלה, ביוב וצנרת'), ('חצר', '🌳', 'חצר וגינה'), ('מטבח', '🍽️', 'מטבח וארונות'), ('תקרה', '🏠', 'תקרה וגג'),
          ('מרפסת', '🪴', 'מרפסת'), ('עסק', '🏪', 'עסקים ומשרדים'), ('מחסן', '📦', 'מחסן'), ('מזגן', '❄️', 'מזגן'), ('רכב', '🚗', 'רכב'), ('קיר', '🧱', 'קיר')]

def field_card(city, d, title=None, kicker="מהשטח – נתונים אמיתיים"):
    """כרטיס 'מהשטח' – כל הטקסט כתוב בקוד העמוד"""
    rat, mouse = d['kw'].get('חולדה', 0), d['kw'].get('עכבר', 0)
    rp = round(100 * rat / max(1, rat + mouse))
    places = sorted([(d['kw'].get(k, 0), e, t) for k, e, t in PLACES if d['kw'].get(k, 0)], reverse=True)
    pt = sum(p[0] for p in places) or 1
    lo = max(400, d['p25']); hi = max(lo, d['p75'])
    mx = max(d['m'].values())
    top3 = sorted(d['m'], key=lambda k: -d['m'][k])[:3]
    yrs = sorted(d['y']); since = yrs[0]
    bars = ''.join(f'<li{" class=\"hot\"" if k in top3 else ""}><span style="--h:{round(100 * d["m"].get(k, 0) / mx)}%"></span><b>{MONTHS[k - 1][:3]}׳</b><i>{d["m"].get(k, 0)}</i></li>' for k in range(1, 13))
    chips = ''.join(f'<li>{t}<b>{round(100 * c / pt)}%</b></li>' for c, e, t in places[:6])
    return f'''<section class="field" id="field" aria-labelledby="fh">
<div class="fhd"><p class="kicker">{kicker}</p><h2 id="fh">{title or f"הדברה ולכידת חולדות ועכברים ב{city}"}</h2>
<p class="src">עבודות מכרסמים שביצענו בשנים האחרונות – נתונים מדויקים</p></div>
<div class="fgrid">
<div class="fbig"><b>{d["n"]}</b><span>עבודות לכידה והדברה של מכרסמים ב{city}</span></div>
<div class="fprice"><span>המחיר ברוב העבודות</span><b>{lo:,}–{hi:,} ₪</b><small>המחיר משתנה בהתאם לאופי העבודה ושעת העבודה</small></div>
<div class="fsplit"><span>ממה סובלים תושבי {city}?</span><div class="bar" aria-hidden="true"><i style="width:{rp}%"></i><i></i></div><p class="lg"><b>חולדות {rp}%</b><b>עכברים {100 - rp}%</b></p>
<small>מתוך העבודות שבהן צוין סוג המכרסם</small></div>
</div>
<h3>איפה מצאנו אותם ב{city}?</h3><ul class="fplaces">{chips}</ul>
<h3>מתי הכי הרבה קריאות?</h3><ul class="fmonths" aria-label="מספר העבודות בכל חודש">{bars}</ul>
<p class="fnote">החודשים העמוסים ב{city}: {MONTHS[top3[0] - 1]}, {MONTHS[top3[1] - 1]} ו{MONTHS[top3[2] - 1]}.</p>
</section>'''

FIELD_CSS = r'''
.field{background:var(--ink);color:#fff;border-radius:28px;padding:26px;margin:28px 0;box-shadow:10px 10px 0 var(--beam)}
.field .kicker{color:var(--beam)}.field h2{color:#fff;margin:4px 0 6px}.field h3{color:var(--beam);font:800 19px Rubik;margin:22px 0 10px}
.field .src{color:#b9c6cd;font-size:15px;margin:0}
.fgrid{display:grid;grid-template-columns:1fr 1fr 1.4fr;gap:14px;margin-top:18px}
.fgrid>div{background:#fff;color:var(--ink);border-radius:20px;padding:16px}
.fbig b{display:block;font:900 58px/1 Rubik;color:var(--act2)}.fbig span{font-weight:700}
.fprice span,.fsplit span{display:block;font:800 15px Rubik;color:var(--mute)}.fprice b{display:block;font:900 32px Rubik;margin:6px 0}.fprice small,.fsplit small{font-size:13px;color:var(--mute)}
.fsplit .bar{display:flex;height:44px;border-radius:12px;overflow:hidden;border:3px solid var(--ink);margin:10px 0 6px}
.fsplit .bar i{font-style:normal;display:flex;align-items:center;justify-content:center;font:800 14px Rubik;background:var(--beam2);flex:1;white-space:nowrap;padding:0 6px}
.fsplit .bar i:first-child{background:var(--act2);flex:none}.fsplit .lg{display:flex;justify-content:space-between;margin:0 0 4px;font:800 16px Rubik}.fsplit .lg b:first-child{color:var(--act2)}
.fplaces{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.fplaces li{display:flex;align-items:center;gap:8px;background:#22343f;border:2px solid #3c5564;border-radius:999px;padding:6px 14px;font-weight:700}
.fplaces em{font-style:normal}.fplaces b{color:var(--beam)}
.fmonths{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(12,1fr);gap:6px;align-items:end;height:150px}
.fmonths li{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;gap:4px}
.fmonths span{width:100%;height:var(--h);min-height:4px;background:#3c5564;border-radius:6px 6px 2px 2px}
.fmonths li.hot span{background:var(--beam)}.fmonths b{font:700 12px Rubik;color:#b9c6cd}.fmonths i{font-style:normal;font-size:11px;color:#8aa0ab}
.fnote{margin:12px 0 0;color:#dbe3e8}
@media(max-width:800px){.fgrid{grid-template-columns:1fr}.field{padding:18px}.fmonths{gap:3px}.fmonths b{font-size:10px}}
'''

import re as _re
EMO = _re.compile('[\U0001F000-\U0001FAFF\u2300-\u23FF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200d]+\\s*')
def noemo(x): return EMO.sub('', x).strip()

def cell(x):
    n = x.count('⭐')
    if n: return f'<span class="rate" aria-label="{n} מתוך 5">' + ''.join(f'<i{" class=on" if k < n else ""}></i>' for k in range(5)) + f'</span><span class="rn">{n}/5</span>'
    m = x.count('💰')
    if m: return '₪' * m
    return noemo(x)
