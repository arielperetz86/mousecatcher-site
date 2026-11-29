# בסיס משותף לעמודים הפנימיים של הלוכד
import json, re, html as H
SITE = 'https://www.mousecatcher.co.il'
import os
TODAY = os.environ.get('LDATE', '26.11.2026')
ISO = '-'.join(reversed(TODAY.split('.')))
_k = open('/home/claude/mc/design/p-kitchen/index.html', encoding='utf-8').read()
BASE_CSS = re.search(r'<style>(.*?)</style>', _k, re.S).group(1)
# מסירים מהבסיס את הרכיבים הייחודיים של עמוד המטבח
BASE_CSS = re.sub(r'/\* מפת המטבח \*/.*?(?=/\* שיטות \*/)', '', BASE_CSS, flags=re.S)
BASE_CSS = BASE_CSS.replace('/* עמוד שירות: חולדה במטבח. רכיב ייחודי: "מפת המטבח" – בוחרים מקום במטבח ומקבלים מה בודקים שם */', '')
BASE_CSS += '.form .fh small{display:block;font:600 15px Assistant;color:var(--mute);margin-top:4px}\n'

PERSON = {"@type": "Person", "@id": SITE + "/#yehuda", "name": "יהודה פוזאילוב", "jobTitle": "מדביר מוסמך ועורך תוכן",
          "image": SITE + "/img/yehuda.jpg", "worksFor": {"@id": SITE + "/#org"},
          "hasCredential": {"@type": "EducationalOccupationalCredential", "name": "רישיון מדביר במבנים ובשטח פתוח",
                            "credentialCategory": "license", "identifier": "3639", "expires": "2031-07-26",
                            "recognizedBy": {"@type": "GovernmentOrganization", "name": "המשרד להגנת הסביבה"}}}
ORG = {"@type": "LocalBusiness", "@id": SITE + "/#org", "name": "הלוכד", "url": SITE + "/", "telephone": "+972-55-970-6833",
       "areaServed": "IL", "openingHours": "Su-Fr 00:00-23:59"}

def byline():
    return ('<p class="byline"><img src="img/yehuda.jpg" alt="" width="40" height="40"><span><a href="#editor">יהודה פוזאילוב</a>, '
            'מדביר מוסמך <span class="vchip">✔ רישיון בתוקף</span><small>עודכן ' + TODAY + '</small></span></p>\n')

def editor_box(label='נכתב על ידי'):
    return f'''<section class="band" style="padding-top:0"><div class="wrap"><div class="editor" id="editor">
<img class="ed-ph" src="img/yehuda.jpg" alt="יהודה פוזאילוב מדביר מוסמך" width="120" height="120" loading="lazy">
<div><p class="ed-k">{label}</p><h2>יהודה פוזאילוב</h2><p class="ed-role">מדביר מוסמך · רישיון מס׳ 3639 · אוהב ללכוד מכרסמים :)</p>
<p>אני עובד בלכידה והדברה של מכרסמים בדירות, בבתים פרטיים, בעסקים ובבנייני מגורים, ואני אוהב את העבודה הזאת באמת. אין הרגשה טובה יותר מלהגיע לבית שבו אנשים לא ישנו כל הלילה בגלל רעשים בתקרה, ולצאת משם כשהבעיה פתורה והם רגועים.</p>
<p>ברעלים אני משתמש רק כשבאמת צריך: כשיש כמות גדולה של מכרסמים או כשאין דרך ללכוד. גם אז זה נעשה בתיבות האכלה נעולות ובחומרים מאושרים, במקומות שילדים וחיות מחמד לא מגיעים אליהם, ולעולם לא בתוך המטבח או ליד מזון. אני נשוי ואבא לשלושה, אז בטיחות בבית היא דבר שאני לוקח אישית.</p>
<p>כל עמוד באתר עובר אצלי לפני שהוא עולה: אני בודק שהשיטות, ההמלצות והאזהרות נכונות ומתאימות למה שאני פוגש בשטח.</p></div>
<button class="ed-lic" type="button" data-lic><img src="img/license-yehuda.jpg" alt="רישיון מדביר של יהודה פוזאילוב" width="900" height="573" loading="lazy"><span><b>רישיון מדביר במבנים ובשטח פתוח</b>המשרד להגנת הסביבה · בתוקף עד 07/2031 · לחצו להגדלה</span></button>
</div></div></section>
'''

def form(title, small, aria):
    return (f'<div class="inform"><form class="form" aria-label="{aria}"><p class="fh">{title}<small>{small}</small></p>'
            '<input name="n" placeholder="שם מלא" required autocomplete="name"><input name="p" type="tel" placeholder="טלפון" required inputmode="tel">'
            '<input name="c" placeholder="עיר"><button class="btn c" type="submit">שלחו לוכד</button><div class="ok">תודה! אני חוזר אליכם בדקות הקרובות.</div></form></div>\n')

def side_form():
    return ('<form class="form" aria-label="הזמנת לוכד"><p class="fh">לוכד בדרך <small>בדרך כלל עד 30 דקות</small></p>'
            '<input name="n" placeholder="שם" required><input name="p" type="tel" placeholder="טלפון" required inputmode="tel">'
            '<button class="btn c" type="submit">חזרו אליי</button><div class="ok">תודה! חוזר אליכם מיד.</div></form>')

def faq(items, hid, title):
    s = f'<h2 id="{hid}">{title}</h2>\n<div class="faqk">\n'
    for q, a in items:
        s += f'<details><summary>{q}</summary><p>{a}</p></details>\n'
    return s + '</div>\n'

def sib(kicker, title, cards):
    s = f'<section class="band"><div class="wrap"><p class="kicker">{kicker}</p><h2>{title}</h2>\n<div class="sib">\n'
    for icon, name, sub in cards:
        s += f'<a href="#"><i>{icon}</i><div>{name}<span>{sub}</span></div></a>\n'
    return s + '</div></div></section>\n'

def schema(slug, h1, desc, crumbs, faqs, published, img):
    U = SITE + '/' + slug
    bl = [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(crumbs)]
    g = {"@context": "https://schema.org", "@graph": [ORG, PERSON,
         {"@type": "Article", "@id": U + "#article", "headline": h1, "description": desc, "mainEntityOfPage": U, "inLanguage": "he",
          "datePublished": published, "dateModified": ISO, "author": {"@id": SITE + "/#yehuda"}, "reviewedBy": {"@id": SITE + "/#yehuda"},
          "publisher": {"@id": SITE + "/#org"}, "image": SITE + "/img/" + img},
         {"@type": "BreadcrumbList", "itemListElement": bl}]}
    if faqs: g["@graph"].append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faqs]})
    return '<script type="application/ld+json">' + json.dumps(g, ensure_ascii=False) + '</script>'

from tocfix import fix as _tocfix
def page(path, *, title, desc, css, schema_tag, hero, now='', body, toc, extra_sections='', js='', editor=True, aside=True):
    import re as _re, zlib as _z
    _E = _re.compile(r'[\U0001F300-\U0001FAFF\u2B50\u3030\u2600-\u26FF\u2700-\u2712\u2714-\u27BF]\uFE0F?\s?')
    _keep = lambda x: _E.sub(lambda m: m.group(0) if m.group(0).strip() in ('☎', '✔', '✓') else '', x)
    body, extra_sections, js, hero, css = _keep(body), _keep(extra_sections), _keep(js), _keep(hero), _keep(css)
    _pal = [('#f2b705', '#c0392b', '#1f6f5c'), ('#3d6fb6', '#f2b705', '#8e44ad'), ('#c0392b', '#1f6f5c', '#f2b705'), ('#1f6f5c', '#3d6fb6', '#e67e22'), ('#8e44ad', '#e67e22', '#3d6fb6')]
    a, b2, c2 = _pal[_z.crc32(path.encode()) % len(_pal)]
    css += f"""
/* במקום אימוג'י – סימון צבעוני, משתנה מעמוד לעמוד */
main i:empty{{display:inline-block;flex:none;width:16px;height:16px;min-width:16px;border-radius:5px;background:{a};border:2px solid var(--ink);font-size:0;vertical-align:middle;margin-inline-end:6px}}
main :nth-child(3n+2)>i:empty{{background:{b2}}}main :nth-child(3n)>i:empty{{background:{c2}}}
.sib a{{border-inline-start:6px solid {a}}}.sib a:nth-child(3n+2){{border-inline-start-color:{b2}}}.sib a:nth-child(3n){{border-inline-start-color:{c2}}}
"""
    body = _re.sub(r'>([^<]+)<', lambda m: '>' + _re.sub(r'(\d)-(\d)', '\\1\u2011\\2', m.group(1)) + '<', body)
    css += '\n/* כותרות בתוך הטקסט – בלי ירידת שורה מיותרת, ובלי מילה בודדת בשורה */\n.art h2{font-size:clamp(24px,2.1vw,28px);text-wrap:pretty}.art h3{text-wrap:pretty}\n'
    css += '\n/* תמונות בתוך הטקסט – ממורכזות */\n.fig img,.one img,.pic1 img,figure.pic img{margin-inline:auto}.fig figcaption,.one figcaption,.pic1 figcaption,figure.pic figcaption{text-align:center}\n'
    doc = f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{H.escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@500;700;800&family=Assistant:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
{schema_tag}
<style>{BASE_CSS}
{css}</style>
</head>
<body>
<main>
{hero}
{now}
<section class="band"><div class="wrap pbody">
<article class="art">
{body}
</article>
{('<aside class="aside"><nav class="toc" aria-label="תוכן העמוד"><b>בעמוד הזה</b><ol>' + ''.join(f'<li><a href="#{a}">{t}</a></li>' for a, t in toc) + '</ol></nav>' + side_form() + '</aside>') if aside else ''}
</div></section>
{editor_box() if editor else ''}
{extra_sections}
</main>
<script src="common.js"></script>
<script>{{
{js}
}}</script>
</body>
</html>'''
    # מחיר בכותרת לגוגל בעמודי הערים – תמיד "מ-350 ₪"
    if '/c-' in path:
        doc = re.sub(r'(<title>[^<]*?)מ-\s?\d{3}\s?₪', r'\1מ-350 ₪', doc, count=1)
    # שנות ניסיון – תמיד "מעל 10" בכל האתר
    for _a, _b in [(' תקבלו ממני אחריות לחודש שלם – עד שהנגיעות תסתיים – כך שבמהלך אותו חודש אחזור להדברה ולכידה שוב ובחינם אם נמצאו עוד מכרסמים.', ''), ('ואני נזהה את המזיק עבורכם, אאתר את הנקודות שדרכן הוא חדר לביתכם, נאטום אותם וכמובן שנטפל בכל מכת החולדות', 'ואני אזהה את המזיק, אאתר את הנקודות שדרכן הוא חדר לביתכם, אאטום אותן ואטפל בכל מכת החולדות'), (' ועכברים אחריות מלאה, וטיפים שיעזרו', ' ועכברים, וגם טיפים שיעזרו'), (' כדי להבטיח לכם ראש שקט באמת תקבלו על השירות של מדביר חולדות ועכברים אחריות מלאה, וטיפים שיעזרו לכם', ' כדי להבטיח לכם ראש שקט באמת, תקבלו ממני גם טיפים שיעזרו לכם'), ('מרכיב נוסף בשירות האיכותי הוא אחריות מלאה על כל פעולה וכמו כן תקבלו המלצות וטיפים', 'מרכיב נוסף בשירות האיכותי הוא המלצות וטיפים'), (' במחיר זול כולל אחריות', ' במחיר הוגן'), (', באחריות מלאה ובמחירים אטרקטיביים', ' ובמחירים הוגנים'), (' ובאחריות מלאה על כל עבודה', ''), (' שמעניק אחריות מלאה על השירות סומך על עצמו', ' סומך על העבודה שלו'), (' יתן לכם אחריות מלאה לעבודה,', ' יטפל בבעיה עד הסוף,'), (', במחירים נמוכים ובאחריות מלאה,', ', במחירים הוגנים,'), (' ובאחריות מלאה', ''), (', ואתם מקבלים עליו אחריות', ''), (', ההתקנה והאחריות', ' וההתקנה'), (' · כולל התקנה ואחריות', ' · כולל התקנה'), (' - באחריות, במהירות ובמקצועיות!', ' – במהירות ובמקצועיות!'), (', עם אחריות מלאה על כל עבודה ומחירים נמוכים', ', במחירים הוגנים'), (', למחירים נמוכים ולאחריות מלאה על כל עבודה', ' ולמחירים הוגנים')]:
        doc = doc.replace(_a, _b)
    for _a, _b in [('מ-15 שנה', 'מ-10 שנים'), ('מ-15 שנים', 'מ-10 שנים'), ('מעל 15 שנה', 'מעל 10 שנים'), ('מעל 15 שנים', 'מעל 10 שנים'),
                   ('מעל ל-15 שנות', 'מעל 10 שנות'), ('ניסיון של 15 שנה', 'ניסיון של מעל 10 שנים'), ('מתוך 15 שנות', 'מתוך יותר מ-10 שנות'), ('15+ שנות', '10+ שנות')]:
        doc = doc.replace(_a, _b)
    import rtables; open(path, 'w', encoding='utf-8').write(rtables.apply(_tocfix(doc)))
    return len(doc)

def hero(crumb2, crumb3, kicker, h1, sub, lead, img, alt, w, h, cap, cta_wa='שלחו תמונה בוואטסאפ'):
    return f'''<section class="ph"><div class="wrap">
<div>
<nav class="crumbs" aria-label="פירורי לחם"><a href="#">דף הבית</a> › <a href="#">{crumb2}</a> › {crumb3}</nav>
<p class="kicker">{kicker}</p>
<h1>{h1}</h1>
<p class="subh">{sub}</p>
{byline()}<p class="lead">{lead}</p>
<div class="cta"><a class="btn y" href="tel:0559706833">☎ 055-970-6833</a><a class="btn w" href="https://wa.me/972559378507">{cta_wa}</a></div>
</div>
<figure><img src="img/{img}" alt="{alt}" width="{w}" height="{h}"><figcaption>{cap}</figcaption></figure>
</div></section>'''
