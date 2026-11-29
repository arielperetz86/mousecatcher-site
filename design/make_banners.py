# באנרים חדשים בעיצוב האתר במקום הבאנרים הישנים (האלט לא משתנה)
import json, re, os, zlib, asyncio, base64, io, sys
from PIL import Image
BAN = [0,6,10,36,37,38,47,48,49,51,52,53,55,56,57,59,60,61,62,64,66,67,74,75,76,77,78,79,80,81,82,84,86,87,88,89,90,94,95,99,102,103,104]
rows = json.load(open('/home/claude/mc/picmap.json'))
F = '/home/claude/fonts/fontsource-rubik/files/'
def ff(w, sub): return base64.b64encode(open(F + f'rubik-{sub}-{w}-normal.woff2', 'rb').read()).decode()
FONT = ''.join(f"@font-face{{font-family:R;font-weight:{w};src:url(data:font/woff2;base64,{ff(w, sub)})}}" for w in (500, 700, 800, 900) for sub in ('latin', 'hebrew'))
SPEC = [(r'חפרפרת|חולד ', 'טיפול בגינה בלי לפגוע בה'), (r'גג|רעפים', 'טיפול בגג ובעליית הגג'), (r'מזגן', 'בדיקה של התעלות והחיווט'),
        (r'ביוב|אסלה|צנרת', 'רעל ייעודי בבור הביוב'), (r'הומני|כלוב', 'שחרור בשטח פתוח'), (r'מת |פגר|פינוי', 'איתור לפי הריח וחיטוי'),
        (r'רשת', 'רשת מתכת לכל פתח'), (r'עסק|משרד|מסעדה', 'הגעה בשעה שנוחה לעסק'), (r'תיב', 'תיבות נעולות ובטוחות'),
        (r'מלכודת|פיתיון|לשים', 'מלכודת ופיתיון נכונים'), (r'מרפסת', 'בודק איך היא טיפסה'), (r'קיר|תקרה', 'פותח רק כמה שצריך'),
        (r'ביד|בידיים', 'לכידה ביד על המקום'), (r'מטבח|ארון', 'בלי רעל ליד המזון'), (r'חצר|גינה', 'טבעת הגנה סביב הבית')]
POOL = ['לכידה על המקום', 'רישיון המשרד להגנת הסביבה', 'החל מ-400 ₪', 'ייעוץ בחינם בוואטסאפ', 'לכידה גם בלילה', 'בלי ריסוס בתוך הבית', 'מעל 10 שנות ניסיון', 'פריסה ארצית']
def chips(alt):
    out = [t for rx, t in SPEC if re.search(rx, alt)][:1]
    h = zlib.crc32(alt.encode())
    p = POOL[h % len(POOL):] + POOL[:h % len(POOL)]
    for x in p:
        if len(out) == 3: break
        if x not in out: out.append(x)
    return out
CROP = {0: (0, .45, .28, 1), 38: (.1, .4, .46, 1), 47: (.1, .4, .46, 1), 48: (.12, .4, .46, 1), 90: (.12, .42, .46, 1), 99: (.14, .42, .46, 1), 104: (.14, .42, .46, 1)}
CUR = [None]
def photo(path):
    from PIL import ImageEnhance
    im = Image.open(path).convert('RGB'); W, H = im.size
    a, b_, c, d = CROP.get(CUR[0], (.1, .3, .46, 1))
    im = im.crop((int(W * a), int(H * b_), int(W * c), int(H * d)))
    if CUR[0] == 10: im = ImageEnhance.Brightness(im).enhance(2.2)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=88); return base64.b64encode(b.getvalue()).decode()
LOGO = '<svg viewBox="0 0 64 64" width="58" height="58"><circle cx="32" cy="32" r="29" fill="#ffd24a"/><circle cx="32" cy="32" r="21" fill="none" stroke="#0f1c26" stroke-width="4"/><path d="M32 3v10M32 51v10M3 32h10M51 32h10" stroke="#0f1c26" stroke-width="4"/><ellipse cx="33" cy="35" rx="12" ry="8" fill="#0f1c26"/><circle cx="24" cy="29" r="4" fill="#0f1c26"/></svg>'
def html(r, c1):
    ch = ''.join(f'<span>{x}</span>' for x in chips(r['alt']))
    return f'''<html dir="rtl"><head><meta charset="utf-8"><style>{FONT}*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;font-family:R;background:#0f1c26;color:#fff;position:relative;overflow:hidden}}
.ph{{position:absolute;left:46px;top:50px;width:470px;height:530px;border:7px solid #ffd24a;border-radius:34px;overflow:hidden;transform:rotate(-2.5deg);box-shadow:18px 18px 0 {c1}}}.ph img{{width:100%;height:100%;object-fit:cover}}
.tx{{position:absolute;right:60px;top:56px;width:590px}}.br{{display:flex;align-items:center;gap:14px;font:900 40px R;color:#ffd24a}}.br small{{display:block;font:500 20px R;color:#cfd8de}}
h1{{font:900 62px/1.12 R;margin:34px 0 18px}}.ln{{width:120px;height:9px;border-radius:9px;background:#ffd24a;margin-bottom:28px}}
.ch{{display:flex;flex-wrap:wrap;gap:12px}}.ch span{{background:#fff;color:#0f1c26;border-radius:999px;padding:11px 22px;font:700 24px R;border-inline-start:9px solid {c1}}}
.ft{{position:absolute;right:60px;bottom:52px;display:flex;align-items:center;gap:16px;max-width:590px}}.ft b{{background:#ffd24a;color:#0f1c26;border-radius:18px;padding:14px 26px;font:900 32px R}}.ft i{{font:700 20px R;white-space:nowrap;font-style:normal;color:#cfd8de}}</style></head>
<body><div class="ph"><img src="data:image/jpeg;base64,{photo('/home/claude/mc/imgs' + r['src'])}"></div><div class="tx"><div class="br">{LOGO}<div>הלוכד<small>לכידת עכברים וחולדות</small></div></div>
<h1>{r['alt']}</h1><div class="ln"></div><div class="ch">{ch}</div></div><div class="ft"><b dir="ltr">055-970-6833</b><i>24/6 · בדרך כלל עד 30 דקות</i></div></body></html>'''
async def main(idx):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        for i in idx:
            CUR[0] = i; r = rows[i]; s = open(r['dir'] + '/index.html').read()
            m = re.search(r'--c1:([^;]+);', s); c1 = m.group(1) if m else '#b5432f'
            await pg.set_content(html(r, c1)); await pg.wait_for_timeout(150)
            png = f'/home/claude/mc/ban/{i}.png'; await pg.screenshot(path=png)
            Image.open(png).convert('RGB').save(f"{r['dir']}/img/{r['pic']}", 'WEBP', quality=80)
            s = re.sub(r'(<img src="img/' + re.escape(r['pic']) + r'"[^>]*?)width="\d+" height="\d+"', r'\1width="1200" height="630"', s)
            open(r['dir'] + '/index.html', 'w').write(s)
        await b.close()
if __name__ == '__main__':
    idx = [int(x) for x in sys.argv[1:]] or BAN
    asyncio.run(main(idx))
