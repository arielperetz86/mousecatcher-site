# מחבר את כל העמודים: כתובות אמיתיות, קישורים פנימיים, מפת אתר, robots, עמוד 404 והפניות
import json, re, glob, os, shutil, html as H, urllib.parse
from urllib.parse import quote
from topics_cfg import T
SITE = 'https://www.mousecatcher.co.il'
D = '/home/claude/mc/design/'; OUT = '/home/claude/mc/site/'
crawl = json.load(open('/home/claude/mc/bk/mousecatcher-crawl.json'))['pages']
def h1of(f):
    m = re.search(r'<h1[^>]*>(.*?)</h1>', open(f).read(), re.S); return re.sub('<[^>]+>', '', m.group(1)).strip() if m else ''
norm = lambda s: re.sub(r'[\s\-–"״׳\']', '', s.replace('קריית', 'קרית').replace('הקריות', 'קריות'))
G = {'home': '/', 'g-about': '/אודות', 'g-price': '/מחירון', 'g-reviews': '/המלצות', 'g-contact': '/צור-קשר', 'g-blog': '/בלוג', 'g-areas': '/אזורי-שירות',
     'g-profile': '/פרופיל', 'g-privacy': '/מדיניות-פרטיות', 'g-terms': '/תנאי-שימוש', 'g-access': '/הצהרת-נגישות'}
for t in T: G['p-' + t['dir']] = t['url']
oldh = {norm(p['h1']): u for u, p in crawl.items() if p['h1']}
pages = {}
for f in glob.glob(D + '*/index.html'):
    d = f.split('/')[-2]
    if not (d == 'home' or d.startswith(('c-', 'p-', 'g-'))): continue
    h = h1of(f)
    u = G.get(d) or oldh.get(norm(h)) or oldh.get(norm(h).replace('הדברתחולדותבעסק', 'חולדותבעסק'))
    if not u and d.startswith('c-'): u = '/' + h.replace('הקריות', 'קריות').replace(' ', '-')
    if not u: print('!! אין כתובת', d, h); continue
    pages[d] = (u, h)
url2dir = {u: d for d, (u, h) in pages.items()}
# שמות ← כתובות
NAME = {}

PL = ('לוכד חולדות', '/לוכד-חולדות'); PG = ('מדריכים', '/בלוג'); PR = ('הרחקת מכרסמים', '/הרחקת-מכרסמים'); PD = ('הדברת מכרסמים', '/הדברת-מכרסמים')
PARENT = {**{'/' + x: PL for x in ('חולדה-בתקרה', 'חולדה-במשרד', 'חולדות-בעסק', 'חולדות-בחצר', 'חולדה-במרפסת', 'חולדה-בצנרת', 'חולדה-במזגן', 'חולדה-בקיר', 'לוכד-חולדות-בידיים', 'לכידת-עכברוש')},
          **{'/' + x: PG for x in ('מלכודת-עכברים', 'מלכודת-חולדות', 'רשת-נגד-עכברים', 'תיבות-האכלה-לחולדות', 'שסתום-אל-חוזר', 'קקי-של-עכבר-או-חולדה', 'מה-ההבדל-בין-עכבר-לחולדה')},
          **{'/' + x: PR for x in ('הרחקת-חולדות', 'הרחקת-עכברים', 'הרחקת-חפרפרת')},
          '/עכבר-בארון-מטבח': ('הדברת עכברים', '/הדברת-עכברים'), **{'/' + x: PD for x in ('הדברת-חולדות-בגג-רעפים', 'לוכד-עכברים-הומני')},
          '/פינוי-פגרים': ('דף הבית', '/'), '/פינוי-עכבר-מת': ('פינוי פגרים', '/פינוי-פגרים')}
def fixcrumb(u, h, s):
    if u not in PARENT: return s
    lab, pu = PARENT[u]
    def nav(m):
        cur = re.sub('<[^>]+>', '', m.group(0)).split('›')[-1].strip()
        mid = '' if pu == '/' else f' › <a href="{href(pu)}">{lab}</a>'
        return f'<nav class="crumbs" aria-label="פירורי לחם"><a href="{href("/")}">דף הבית</a>{mid} › {cur}</nav>'
    s = re.sub(r'<nav class="crumbs"[^>]*>.*?</nav>', nav, s, count=1, flags=re.S)
    def ld(m):
        try: j = json.loads(m.group(1))
        except Exception: return m.group(0)
        for x in (j.get('@graph') or [j]):
            if x.get('@type') == 'BreadcrumbList':
                old = x.get('itemListElement', [])
                last = old[-1] if old else {'name': h, 'item': SITE + href(u)}
                it = [{'@type': 'ListItem', 'name': 'דף הבית', 'item': SITE + '/'}] + ([] if pu == '/' else [{'@type': 'ListItem', 'name': lab, 'item': SITE + href(pu)}]) + [dict(last, **{'@type': 'ListItem'})]
                for k, e in enumerate(it, 1): e['position'] = k
                x['itemListElement'] = it
        return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, s, flags=re.S)
for d, (u, h) in pages.items():
    NAME[h] = u
    if d.startswith('c-'): NAME[h.replace('לוכד עכברים ב', '')] = u
ALIAS = {'דף הבית': '/', 'הלוכד': '/', 'הלוכד - לכידת עכברים': '/', 'אזורי שירות': '/אזורי-שירות', 'מדריכים': '/בלוג', 'מקומות': '/בלוג', 'מוצרים ושירותים': '/בלוג', 'שירותים': '/',
 'גללים': '/קקי-של-עכבר-או-חולדה', 'מדביר חולדות': '/הדברת-חולדות', 'מדביר עכברים': '/הדברת-עכברים', 'לוכדן': '/לוכד-חולדות-בידיים',
 'תיבות האכלה': '/תיבות-האכלה-לחולדות', 'מלכודת כלוב': '/לוכד-עכברים-הומני', 'מלכודת דבק': '/מלכודת-עכברים', 'מלכודות קפיץ': '/מלכודת-חולדות',
 'גג רעפים': '/הדברת-חולדות-בגג-רעפים', 'שסתום אל חוזר': '/שסתום-אל-חוזר', 'לוכדי עכברים': '/', 'מחירון': '/מחירון', 'המלצות': '/המלצות', 'צור קשר': '/צור-קשר',
 'אודות': '/אודות', 'בלוג': '/בלוג', 'כל המדריכים': '/בלוג', 'מדיניות פרטיות': '/מדיניות-פרטיות', 'תנאי שימוש': '/תנאי-שימוש', 'הצהרת נגישות': '/הצהרת-נגישות', 'יהודה פוזאילוב': '/פרופיל', 'לוכד עכברים': '/', 'חולדות בבניין': '/חולדות-בבניין'}
NAME.update(ALIAS)
miss = {}
XC = set('נשר אופקים נתיבות סביון ירוחם ערד עכו בנימינה עומר להבים מיתר יקנעם'.split()) | {'טירת כרמל', 'פרדס חנה', 'אור עקיבא', 'קריית ביאליק', 'קריית מוצקין', 'מזכרת בתיה', 'נצרת עילית', 'מגדל העמק', 'בית שאן', 'מבשרת ציון', 'מעלה אדומים', 'גבעת זאב'}
KW = [(r'הבדל', '/הבדלים-בין-סוגי-חולדות'), (r'להיפטר', '/איך-להיפטר-מחולדות'), (r'אוכלים|אוכל', '/מה-אוכל-עכבר'), (r'לשים במלכודת|פיתיון', '/מה-לשים-במלכודת-עכברים-וחולדות'),
      (r'פגר', '/פינוי-פגרים'), (r'מלכודות? עכברים|מלכודות מסוגים', '/מלכודת-עכברים'), (r'שסתום', '/שסתום-אל-חוזר'), (r'אסלה', '/חולדה-באסלה'),
      (r'צנרת', '/חולדה-בצנרת'), (r'תקרות?', '/חולדה-בתקרה'), (r'להרחיק', '/הרחקת-מכרסמים'), (r'מחסנים', '/חולדות-בעסק'), (r'חצרות', '/חולדות-בחצר'),
      (r'שאלכוד|ללכוד חולד|לכידת חולד|ללכידת חולד', '/לוכד-חולדות'), (r'כל האזורים', '/אזורי-שירות'), (r'הדברה נגד חולדות|להדביר את החולדות', '/הדברת-חולדות'), (r'חדר אשפה', '/חולדות-בבניין'), (r'יודעים שיש|לדעת שיש', '/איך-יודעים-שיש-עכבר-בבית'), (r'מלכודות דבק', '/מלכודת-עכברים'), (r'ניטור', '/תיבות-האכלה-לחולדות'), (r'עם ניסיון', '/'), (r'חזרתם|חוזרים', '/האם-עכברים-חוזרים')]
def resolve(label):
    l = re.sub(r'\s+', ' ', label).strip()
    if l in NAME: return NAME[l]
    n = norm(l)
    c = [(len(h), u) for h, u in NAME.items() if n and (norm(h) == n or norm(h).startswith(n) or n in norm(h))]
    if c: return min(c)[1]
    c = [(len(h), u) for h, u in NAME.items() if len(norm(h)) > 4 and norm(h) in n]
    if c: return max(c)[1]
    for rx, u in KW:
        if re.search(rx, l): return u
    if 'לוכד עכברים ב' in l or l in XC: return '/אזורי-שירות'
    miss[l] = miss.get(l, 0) + 1; return None
def href(u): return quote(u, safe='/')
def link_doc(d, s):
    me = pages[d][0]; seen = set()
    b0 = s.find('<article'); b1 = s.find('</article>')
    def f(m):
        attrs, inner = m.group(1) + m.group(2), m.group(3)
        b = re.search(r'<(b|strong|h3)[^>]*>(.*?)</\1>', inner, re.S)
        lab = re.sub('<[^>]+>', '', b.group(2) if b else re.split(r'<(?:span|small)', inner)[0])
        if d == 'g-areas' and 'data-c=' in attrs: lab = 'לוכד עכברים ב' + re.search(r'data-c="([^"]*)"', attrs).group(1)
        u = resolve(lab)
        if not u: return inner if 'class=' not in attrs and m.start() > b0 and m.start() < b1 else m.group(0)
        if u == me and not re.search(r'class="(?:crumb|bc)', attrs):
            return inner if (b0 < m.start() < b1) else m.group(0).replace('href="#"', f'aria-current="page" href="{href(u)}"')
        intext = b0 < m.start() < b1 and not re.search(r'class=|data-', attrs)
        if intext:
            if u in seen: return inner
            seen.add(u)
        return m.group(0).replace('href="#"', f'href="{href(u)}"', 1)
    return re.sub(r'<a ((?:(?!href=)[^>])*)href="#"([^>]*)>(.*?)</a>', f, s, flags=re.S)
CITIES = sorted({h.replace('לוכד עכברים ב', '') for d, (u, h) in pages.items() if d.startswith('c-')})
def enrich(d, s, u):
    def f(m):
        try: j = json.loads(m.group(1))
        except Exception: return m.group(0)
        g = j.get('@graph') or [j]
        for x in g:
            if x.get('@type') == 'LocalBusiness':
                x.update({'image': SITE + '/img/yehuda.jpg', 'logo': SITE + '/img/yehuda.jpg', 'priceRange': '₪₪', 'description': 'לכידה והדברה של עכברים, חולדות וחפרפרות בפריסה ארצית, 24/6',
                          'areaServed': [{'@type': 'City', 'name': c} for c in CITIES] if d in ('home', 'g-areas') else {'@type': 'Country', 'name': 'ישראל'},
                          'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'opens': '00:00', 'closes': '23:59'}]})
                x.pop('openingHours', None)
        for x in g:
            if x.get('@type') == 'BreadcrumbList':
                it = [e for e in x.get('itemListElement', []) if e.get('name') != 'שירותים']
                for k, e in enumerate(it, 1): e['position'] = k
                x['itemListElement'] = it
        types = {x.get('@type') for x in g}
        if 'FAQPage' not in types:
            qa = re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>\s*<p>(.*?)</p>', s, re.S)
            qa = [(re.sub('<[^>]+>', '', q).strip(), re.sub('<[^>]+>', '', a).strip()) for q, a in qa if 'faq' in s[max(0, s.find(q) - 3000):s.find(q)]]
            if len(qa) >= 2: g.append({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]})
        if d.startswith('c-') or d in SERVICE:
            city = pages[d][1].replace('לוכד עכברים ב', '') if d.startswith('c-') else None
            g.append({'@type': 'Service', 'name': pages[d][1], 'serviceType': 'לכידה והדברה של מכרסמים', 'provider': {'@id': SITE + '/#org'},
                      'areaServed': {'@type': 'City', 'name': city} if city else {'@type': 'Country', 'name': 'ישראל'},
                      'offers': {'@type': 'Offer', 'priceCurrency': 'ILS', 'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': 350, 'priceCurrency': 'ILS'}}})
        if d == 'p-valve' and 'Service' not in types:  # שסתום אל חוזר: 850–1,500 ₪ (שסתום לבד / לכידה + שסתום)
            g.append({'@type': 'Service', 'name': 'התקנת שסתום אל חוזר לביוב', 'serviceType': 'התקנת שסתום אל חוזר נגד חולדות', 'provider': {'@id': SITE + '/#org'},
                      'areaServed': {'@type': 'Country', 'name': 'ישראל'},
                      'offers': {'@type': 'Offer', 'priceCurrency': 'ILS', 'priceSpecification': {'@type': 'PriceSpecification', 'minPrice': 850, 'maxPrice': 1500, 'priceCurrency': 'ILS'}}})
        if '@graph' in j: j['@graph'] = g
        return '<script type="application/ld+json">' + json.dumps(j, ensure_ascii=False) + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', f, s, flags=re.S)
HEB = 'U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F'; LAT = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
FONTCSS = ''.join(f"@font-face{{font-family:{fam};font-style:normal;font-weight:{w};font-display:swap;src:url(/fonts/{fam.lower()}-{sub}-{w}-normal.woff2) format('woff2');unicode-range:{rng}}}" for fam, ws in (('Rubik', (500, 700, 800)), ('Assistant', (400, 600, 700))) for w in ws for sub, rng in (('hebrew', HEB), ('latin', LAT)))
FIXCSS = '.kicker{color:#a8361a!important}.k-cmp h3{filter:brightness(.8)}.band form.form p{color:#0f1c26}.band form.form p small{color:#3d4b53}.vchip{background:#176b3c!important}.crumbs a{text-decoration:underline!important}.phill{display:grid;place-items:center;width:100%;max-height:440px;background:#fbf3e4 radial-gradient(#e9dcc1 1.5px,transparent 1.6px) 0 0/18px 18px;border:3px solid var(--ink,#1d1d1b);border-radius:18px;box-shadow:8px 8px 0 var(--c2,#f2c94c);margin:0 auto}.phill[style='']{aspect-ratio:4/3}.phill .ill{width:62%;height:auto;max-width:280px}.card .im .noro,.card .im .noro svg{display:block;width:100%;height:100%}.card .im .phill{height:100%;border:0;box-shadow:none;border-radius:0;max-height:none}.ed-n{color:inherit;text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}.fh2 a{color:inherit;text-decoration:none}.fh2 a:hover{text-decoration:underline}nav.menu>a,nav.menu .dd>button{flex-shrink:0}html body table.rt{display:table!important;width:100%!important;min-width:0!important;border-collapse:separate!important;border-spacing:0!important;border:2px solid #0f1c26!important;border-radius:14px!important;overflow:hidden!important;background:#fff!important;box-shadow:none!important;font-size:16px;line-height:1.5;margin:16px 0}html body table.rt thead{display:table-header-group!important}html body table.rt tbody{display:table-row-group!important}html body table.rt tr{display:table-row!important;border:0!important;padding:0!important;background:transparent!important}html body table.rt td,html body table.rt th{display:table-cell!important;width:auto!important;border:0!important;border-top:1px solid #e3ddd0!important;padding:11px 12px!important;text-align:right!important;vertical-align:top!important;white-space:normal!important;background:transparent!important;font-size:inherit!important;color:#1d1d1b}html body table.rt td+td,html body table.rt th+th,html body table.rt th+td{border-inline-start:1px solid #ece6da!important}html body table.rt td::before,html body table.rt th::before{display:none!important;content:none!important}html body table.rt thead th,html body table.rt>tbody:first-child>tr:first-child>th{background:#0f1c26!important;color:#fff!important;font:800 15.5px/1.3 Rubik,sans-serif!important;border-top:0!important;vertical-align:bottom!important;border-inline-start-color:#2a3a46!important}html body table.rt tr>td:first-child,html body table.rt tbody tr:not(:first-child)>th{font-weight:700!important}html body table.rt tbody tr:nth-child(even)>td{background:#faf6ee!important}.tw{overflow-x:auto}html body table.rt .rate i:not(.on){background:#e3ddd0!important;border-color:#d6cfc0!important}@media(max-width:640px){html body table.rt{font-size:14px}html body table.rt td,html body table.rt th{padding:9px 7px!important}html body table.rt thead th,html body table.rt>tbody:first-child>tr:first-child>th{font-size:13.5px!important}html body table.rt .rate{gap:1px}html body table.rt .rate i{width:7px!important;height:7px!important;min-width:0!important;border-radius:2px}html body table.rt .rn{display:block;margin:2px 0 0}}nav.menu{gap:10px!important}nav.menu>a,nav.menu .dd>a{white-space:nowrap;padding:10px 12px!important;border-radius:10px;text-decoration:none;font:600 15.5px Assistant!important;color:#e3edf1;flex-shrink:0}nav.menu .dd>a:hover,nav.menu .dd:hover>a{background:var(--night2);color:#fff}.dd{display:flex;align-items:center}nav.menu>.dd{flex-shrink:0}nav.menu .dd>.ddb{padding:10px 4px!important;margin:0!important;font:700 12px/1 Arial,sans-serif!important;color:#ffd24a!important;background:none;border:0;cursor:pointer;border-radius:8px;flex-shrink:0}nav.menu .dd>a{padding-inline-end:6px!important}.dd ul{display:block!important;visibility:hidden;opacity:0;top:100%!important;margin:8px 0 0!important;transition:opacity .15s,visibility 0s .35s;z-index:70}.dd ul::before{content:'';position:absolute;inset-inline:0;top:-14px;height:14px}.dd:hover ul,.dd:focus-within ul,.dd.open ul{visibility:visible;opacity:1;transition-delay:0s}header .wrap{max-width:min(1640px,97vw)!important}@media(min-width:1440px) and (max-width:1699px){nav.menu{gap:2px!important}nav.menu>a,nav.menu .dd>a{padding:9px 8px!important;font-size:15px!important}nav.menu .dd>a{padding-inline-end:3px!important}nav.menu .dd>.ddb{padding:9px 2px!important}.top .tel{padding-inline:14px!important}}@media(max-width:1439px){nav.menu{display:none!important}.burger{display:block!important}.top .tel{display:none!important}nav.menu.open{display:flex!important;flex-direction:column;align-items:stretch;position:absolute;top:72px;inset-inline:0;background:var(--ink);border-bottom:3px solid var(--beam);padding:10px max(4vw,16px)}nav.menu.open .dd{display:block}nav.menu.open .dd>a{display:block}nav.menu.open .ddb{display:none}nav.menu.open .dd ul{visibility:visible;opacity:1;margin:0!important}nav.menu.open .dd ul::before{display:none}nav.menu.open .dd ul{display:block;position:static;border:0;box-shadow:none;padding:0 12px;background:transparent;color:#fff}nav.menu.open{max-height:calc(100vh - 72px);max-height:calc(100dvh - 72px);overflow-y:auto;overscroll-behavior:contain;padding-bottom:170px!important}}'
HOMEDESC = 'לוכד עכברים וחולדות 24/6 בכל הארץ: לכידה על המקום והדברה מקצועית. מגיע בדרך כלל עד 30 דקות, החל מ-350 ₪, ברישיון המשרד להגנת הסביבה.'
def perf(d, s):
    s = re.sub(r'<link[^>]*fonts\.g(?:oogleapis|static)\.com[^>]*>\n?', '', s)
    pre = '<link rel="preload" href="/fonts/rubik-hebrew-800-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/assistant-hebrew-400-normal.woff2" as="font" type="font/woff2" crossorigin>'
    s = s.replace('</title>', '</title>\n' + f'<style>{FONTCSS}{FIXCSS}</style><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#0f1c26">', 1)
    css = re.search(r'<link rel="stylesheet" href="([^"]*style\.css)">', s)
    if css:
        p = OUT + urllib.parse.unquote(css.group(1)).lstrip('/')
        src = D + d + '/style.css' if d else D + 'home/style.css'
        s = s.replace(css.group(0), '<style>' + open(src).read() + '</style>', 1)
    s = re.sub(r'<a href="[^"]*">שירותים</a> › ', '', s)
    s = s.replace('<span class="rate" aria-label', '<span class="rate" role="img" aria-label')
    lds = re.findall(r'<script type="application/ld\+json">.*?</script>', s, re.S)
    for x in lds: s = s.replace(x, '', 1)
    s = s.replace('</body>', ''.join(lds) + '\n</body>', 1)
    s = re.sub(r'<script src="([^"]*common\.js)"></script>', r'<script src="\1" defer></script>', s)
    s = s.replace('<title>לוכד עכברים מחיר החל מ-350 ₪ [פריסה ארצית - עד 30 דקות הגעה] | הלוכד</title>', '<title>לוכד עכברים החל מ-350 ₪ – פריסה ארצית, הגעה עד 30 דקות | הלוכד</title>')
    if 'name="description"' not in s: s = s.replace('</title>', f'</title>\n<meta name="description" content="{HOMEDESC}">', 1)
    return s
SERVICE = {'p-' + t['dir'] for t in T if t.get('crumb', 'שירותים') == 'שירותים'} | {'p-rats', 'p-mice'}
# בונים את התיקייה לאתר
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
sm = []
import subprocess
HF = json.loads(subprocess.check_output(['node', '/home/claude/mc/hf.js', D + 'home/common.js']))
CJS = re.sub(r"document\.body\.insertAdjacentHTML\('(?:afterbegin|beforeend)',(?:top|foot)\);\n", '', open(D + 'home/common.js').read())
for d, (u, h) in pages.items():
    s = open(D + d + '/index.html').read()
    s = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + '\n' + HF['top'], s, count=1)
    s = s.replace('<script src="common.js"></script>', HF['foot'] + '\n<script src="common.js"></script>', 1)
    s = link_doc(d, s)
    s = enrich(d, s, u)
    s = perf(d, s)
    s = fixcrumb(u, h, s)
    s = s.replace('<p class="ed-k">נכתב על ידי</p><h2>יהודה פוזאילוב</h2>', f'<p class="ed-k">נכתב על ידי</p><h2><a class="ed-n" href="{href("/פרופיל")}">יהודה פוזאילוב</a></h2>') if u != '/פרופיל' else s
    s = re.sub(r'(<figure[^>]*>(?:(?!</figure>).)*?<img(?:(?!</figure>).)*?)<figcaption[^>]*>.*?</figcaption>', r'\1', s, flags=re.S)
    for a, b in (('מדריכים', 'בלוג'), ('מקומות', 'בלוג'), ('מוצרים ושירותים', 'בלוג')): s = s.replace(f'"item": "{SITE}/{a}"', f'"item": "{SITE}/{b}"')
    s = s.replace(f'"item": "{SITE}/שירותים"', f'"item": "{SITE}/"')
    s = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + SITE + href(u), s)
    if 'rel="canonical"' not in s: s = s.replace('</title>', f'</title>\n<link rel="canonical" href="{SITE}{href(u)}">', 1)
    s = s.replace('href="#editor">', 'href="#editor">')
    pre = (href(u).rstrip('/') + '/') if u != '/' else '/'
    s = re.sub(r'((?:src|href)=")(style\.css|common\.js|img/)', lambda m: m.group(1) + pre + m.group(2), s)
    tgt = OUT + u.strip('/') + ('/' if u != '/' else '')
    os.makedirs(tgt, exist_ok=True)
    open(tgt + 'index.html', 'w').write(s)
    for x in os.listdir(D + d):
        if x == 'index.html': continue
        p = D + d + '/' + x
        (shutil.copytree(p, tgt + x, dirs_exist_ok=True) if os.path.isdir(p) else shutil.copy(p, tgt + x))
    open(tgt + 'common.js', 'w').write(CJS.replace('"img/license-yehuda.jpg"', '"' + pre + 'img/license-yehuda.jpg"'))
    m = re.search(r'"dateModified": "([^"]+)"', s)
    sm.append((u, m.group(1) if m else '2026-11-28'))
shutil.copytree('/home/claude/mc/fonts', OUT + 'fonts', dirs_exist_ok=True)
open(OUT + 'favicon.svg', 'w').write(re.search(r"const LOGO='(<svg.*?</svg>)'", open(D + 'home/common.js').read()).group(1).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
# תמונות: webp, תמונה קטנה ליהודה, עדיפות לתמונה הראשית
from PIL import Image
for f in glob.glob(OUT + '**/index.html', recursive=True):
    dd = os.path.dirname(f); h = open(f).read()
    def wp(m):
        src = m.group(2); rel = urllib.parse.unquote(src)
        fp = OUT + rel.lstrip('/')
        if not os.path.isfile(fp): return m.group(0)
        small = 'yehuda.jpg' in rel and re.search(r'width="(40|120)"', m.group(0))
        out = fp.rsplit('.', 1)[0] + ('-s' if small else '') + '.webp'
        if not os.path.exists(out):
            im = Image.open(fp).convert('RGB')
            if small: im.thumbnail((240, 240))
            elif im.width > 1200: im = im.resize((1200, round(im.height * 1200 / im.width)))
            im.save(out, 'WEBP', quality=80)
        return m.group(1) + src.rsplit('.', 1)[0] + ('-s' if small else '') + '.webp' + m.group(3)
    h = re.sub(r'(<img[^>]*?src=")([^"]+\.(?:jpg|jpeg|png))("[^>]*>)', wp, h)
    h = re.sub(r'(<section class="ph[^"]*">(?:(?!</section>).)*?<figure[^>]*>\s*<img )(?![^>]*fetchpriority)', r'\1fetchpriority="high" ', h, count=1, flags=re.S)
    h = h.replace('"img/license-yehuda.jpg"', '"img/license-yehuda.webp"')
    open(f, 'w').write(h)
# מפת אתר
open(OUT + 'sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'<url><loc>{SITE}{href(u)}</loc><lastmod>{lm}</lastmod></url>\n' for u, lm in sorted(sm)) + '</urlset>\n')
open(OUT + 'robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {SITE}/sitemap.xml\n')
# הפניות: כתובות ישנות שאין להן עמוד חדש
red = {}
for u in crawl:
    if u not in url2dir:
        best = resolve(crawl[u]['h1'] or '') or '/'
        red[u] = best
print('הפניות:', red)
print('לא נמצא יעד:', sorted(miss.items(), key=lambda x: -x[1])[:40])
json.dump({'pages': {d: u for d, (u, h) in pages.items()}, 'redirects': red}, open('/home/claude/mc/urlmap.json', 'w'), ensure_ascii=False, indent=1)
# עמוד 404
import build_auto as A
A.page('/tmp/404/index.html', title='העמוד לא נמצא | הלוכד', desc='העמוד שחיפשתם לא נמצא באתר הלוכד.', css=A.BASE_NC + A.NOIMG_CSS + '.e4{font:900 110px Rubik;color:var(--c1);margin:0}.e4l{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin:16px 0}.e4l a{display:block;border:2px solid var(--ink);border-radius:14px;padding:12px;background:#fff;font:800 16px Rubik;color:var(--ink);text-decoration:none}',
  schema_tag='', hero=A.hero_noimg('404', 'שגיאה 404', 'העמוד לא נמצא', 'נראה שהמכרסם הזה ברח… העמוד שחיפשתם לא קיים או שהכתובת השתנתה', 'אפשר לחזור לדף הבית, לבחור עיר או לקרוא את המדריכים.').replace('<a href="#">אזורי שירות</a> › ', ''),
  body='<p class="e4" aria-hidden="true">404</p><div class="e4l">' + ''.join(f'<a href="{href(u)}">{t}</a>' for t, u in [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('מחירון', '/מחירון'), ('כל המדריכים', '/בלוג'), ('לוכד חולדות', '/לוכד-חולדות'), ('צור קשר', '/צור-קשר')]) + '</div>',
  toc=[], editor=False, aside=False)
e = open('/tmp/404/index.html').read().replace('<title>', '<meta name="robots" content="noindex">\n<title>', 1)
e = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + '\n' + HF['top'], e, count=1).replace('<script src="common.js"></script>', HF['foot'] + '\n<script src="common.js"></script>', 1)
e = link_doc('home', e) if False else e
e = re.sub(r'((?:src|href)=")(style\.css|common\.js|img/)', lambda m: m.group(1) + '/' + m.group(2), e)
e = re.sub(r'<a ((?:(?!href=)[^>])*)href="#"([^>]*)>(.*?)</a>', lambda m: m.group(0).replace('href="#"', 'href="' + href(resolve(re.sub('<[^>]+>', '', re.split(r'<(?:span|small)', m.group(3))[0])) or '/') + '"', 1), e, flags=re.S)
open(OUT + '404.html', 'w').write(perf('', e))
open(OUT + '.htaccess', 'w').write('''# הלוכד – הגדרות שרת
DirectoryIndex index.html
DirectorySlash Off
ErrorDocument 404 /404.html
AddDefaultCharset UTF-8
RewriteEngine On
# בלי www ← עם www (את המעבר ל-https עושים בהגדרות של uPress)
RewriteCond %{HTTP_HOST} !^www\\. [NC]
RewriteRule ^(.*)$ https://www.mousecatcher.co.il/$1 [R=301,L,NE]
# כתובת עם לוכסן בסוף ← בלי לוכסן
RewriteCond %{REQUEST_FILENAME} -d
RewriteRule ^(.+)/$ /$1 [R=301,L,NE]
# תיקייה ← index.html שלה
RewriteCond %{REQUEST_FILENAME} -d
RewriteCond %{REQUEST_FILENAME}/index.html -f
RewriteRule ^(.+)$ $1/index.html [L]
<IfModule mod_expires.c>
ExpiresActive On
ExpiresByType image/webp "access plus 1 year"
ExpiresByType image/jpeg "access plus 1 year"
ExpiresByType image/png "access plus 1 year"
ExpiresByType font/woff2 "access plus 1 year"
ExpiresByType image/svg+xml "access plus 1 year"
ExpiresByType text/css "access plus 1 month"
ExpiresByType application/javascript "access plus 1 month"
</IfModule>
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript application/xml
</IfModule>
''')
print(len(pages), 'עמודים')

shutil.copy('/home/claude/mc/design/lead.php', OUT + 'lead.php')


# --- favicon files + Open Graph tags (technical; no date change) ---
for fn in ('favicon.ico', 'apple-touch-icon.png'):
    shutil.copy('/home/claude/mc/fav/' + fn, OUT + fn)
for f in glob.glob(OUT + '**/index.html', recursive=True):
    h = open(f).read()
    if 'property="og:title"' in h: continue
    def gx(p):
        m = re.search(p, h, re.S); return m.group(1).strip() if m else ''
    t = gx(r'<title>(.*?)</title>'); d = gx(r'<meta name="description" content="(.*?)"'); c = gx(r'<link rel="canonical" href="(.*?)"')
    if not t or not c: continue
    main = h[h.find('<main'):] if '<main' in h else h
    cands = [x for x in re.findall(r'<img[^>]+src="([^"]+\.(?:jpg|jpeg|png|webp))"', main) if not re.search(r'yehuda|license|logo|icon|avatar', x)]
    src = cands[0] if cands else '/img/hero-hand.webp'
    src = urllib.parse.unquote(src)
    lp = OUT + src.lstrip('/') if src.startswith('/') else os.path.join(os.path.dirname(f), src)
    try:
        from PIL import Image as _I
        im0 = _I.open(lp).convert('RGB'); W, HH = 1200, 630; r = max(W / im0.width, HH / im0.height)
        im0 = im0.resize((round(im0.width * r), round(im0.height * r)), _I.LANCZOS)
        l, tp = (im0.width - W) // 2, (im0.height - HH) // 2
        im0.crop((l, tp, l + W, tp + HH)).save(os.path.join(os.path.dirname(f), 'og.jpg'), quality=82, optimize=True, progressive=True)
        img = (c if c.endswith('/') else c + '/') + 'og.jpg'
    except Exception as e:
        print('og img fail', f, e); img = SITE + '/img/hero-hand.webp'
    og = (f'<meta property="og:type" content="{"website" if c.rstrip("/") == SITE else "article"}"><meta property="og:locale" content="he_IL">'
          f'<meta property="og:site_name" content="הלוכד"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}">'
          f'<meta property="og:url" content="{c}"><meta property="og:image" content="{img}"><meta name="twitter:card" content="summary_large_image">')
    h = h.replace('<link rel="canonical"', og + '\n<link rel="canonical"', 1)
    open(f, 'w').write(h)
