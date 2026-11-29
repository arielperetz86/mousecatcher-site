import sys, re; sys.path.insert(0, '/home/claude/mc/design')
from build_city import *
U = '/doc/לוכד-עכברים-באשדוד'
head, secs, FAQ = city_old(U)
FIXT = [('בשתן ובגללים השם משאירים', 'בשתן ובגללים שהם משאירים'), ('בעדן החלון', 'באדן החלון'),
        ('ואז תרצו להזמין לוכד עכברים 24 שעות באשדוד', 'ואז תרצו להזמין לוכד עכברים 24/6 באשדוד'), ('לחזור וליהכנס', 'לחזור ולהיכנס'),
        ('בכל שעה של היום ובכל יום בשבוע', 'בכל שעה, שישה ימים בשבוע')]
def fx(x):
    x = x.replace('\xa0', ' ')
    for a, b in FIXT: x = x.replace(a, b)
    return x
secs = [(fx(t), [fx(r) for r in rows]) for t, rows in secs]
S = {t: r for t, r in secs}; H = [t for t, _ in secs]
def L(x, a):
    assert a in x, a
    return x.replace(a, f'<a href="#">{a}</a>', 1)
def P(x): return f'<p>{x}</p>\n'
D = city_data('אשדוד')
desc = head[2].replace('שזמין 24 שעות גם בלילה', 'שזמין 24/6 גם בלילה').replace('אנו מציעים', 'אני מציע')

B = f'<h2 id="s0">{H[0]}</h2>\n' + P(S[H[0]][0])
s1 = S[H[1]]
B += f'<h2 id="s1">{H[1]}</h2>\n' + P(s1[0]) + P(s1[1])
B += field_card('אשדוד', D, 'חולדות ועכברים באשדוד – מה מגלים בעבודות שלי', kicker='מהרובעים של אשדוד – נתונים אמיתיים')
s2 = S[H[2]]
B += f'<h2 id="s2">{H[2]}</h2>\n' + P(s2[0]) + P(s2[1])
s3 = S[H[3]]
B += f'<h2 id="s3">{H[3]}</h2>\n' + P(s3[0])
tips = [(s3[i].lstrip('√ ').strip(), s3[i + 1]) for i in (1, 3, 5)]
B += '<div class="tips">' + ''.join(f'<div><h3>{t}</h3><p>{L(p, "מדביר חולדות") if "מדביר חולדות" in p else p}</p></div>' for t, p in tips) + '</div>\n'
B += '<figure class="one"><img src="img/hole.jpg" alt="פתח של מחילת חולדה ליד בית באשדוד" width="600" height="608" loading="lazy"><figcaption>פתח של מחילה ליד הבית – בדיוק מה שצריך לאטום אחרי הלכידה</figcaption></figure>\n'
# H[4] היה ריק באתר הישן – פסקה חדשה
B += f'''<h2 id="s4">{H[4]}</h2>
<p>הדברת חולדות באשדוד אני ממליץ לבצע מיד כשיש סימן לחולדה שמגיעה מבחוץ: חולדה שעלתה באסלה, חולדות שמגיחות מבור ביוב בחצר הבניין, או סימנים שחוזרים בחדר האשפה ובמחסן. באשדוד האסלה היא המקום שמופיע הכי הרבה במערכת העבודות שלי, הרבה לפני המטבח, ולכן ברוב המקרים ההדברה מתחילה בבורות הביוב. אני מכניס לבור רעל שמיועד לביוב, עם ציפוי שמגן עליו מהרטיבות, ובמקביל מציב בחצר תיבות האכלה סגורות שרק מכרסמים יכולים להיכנס אליהן. בתוך הבית עצמו אני מעדיף לכידה, כדי שלא תמות חולדה במקום מסתור ותסריח. וכשחולדה כבר עלתה באסלה, הפתרון הקבוע הוא שסתום אל חוזר, שמונע מהחולדה הבאה לעלות באותה הדרך.</p>
'''
s5 = S[H[5]]
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(s5[0]) + P(s5[1])
B += form('צריכים לוכד באשדוד?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים באשדוד')
# מניעה – אשדוד: מסלול החולדה מהביוב לאסלה
B += '''<h2 id="sp">איך מונעים חולדות ועכברים באשדוד – מה אתם התושבים יכולים לעשות</h2>
<p>אשדוד היא עיר חוף שנבנתה על חול, וזה משפיע על המכרסמים בה. בקרקע חולית קל לחולדות לחפור מחילות, השכונות החדשות נבנו ליד החולות ולאורך נחל לכיש, ואזור הנמל והתעשייה מספק להן מזון ומחסה. ברובעים הוותיקים יש בנייני רכבת ובתים עם קומת קרקע וחצר, וביוב ישן שחולדות עוברות בו בקלות. לכן המניעה באשדוד מתמקדת קודם כול בדרך שבה החולדה מגיעה מהביוב אל הבית.</p>
<p>כך נראית הדרך הזו, ומה אפשר לעשות בכל שלב כדי לחסום אותה:</p>
<ol class="route">
<li><b>רשת הביוב של העיר</b><span>כאן החולדות חיות. מפגע ברחוב, כמו בור ביוב פתוח או שבור, מדווחים למוקד העירוני של עיריית אשדוד בטלפון 106.</span></li>
<li><b>בור הביוב בחצר הבניין</b><span>בדקו שהמכסה שלם ויושב במקומו. בבניין משותף כדאי לבקש מוועד הבית טיפול קבוע ברעל ייעודי לביוב.</span></li>
<li><b>הצנרת בתוך הבניין</b><span>צנרת ישנה או סדוקה, ופתחים שבהם היא נכנסת לדירה, צריך לתקן ולאטום בצמר פלדה ובמלט.</span></li>
<li><b>האסלה בדירה</b><span>שסתום אל חוזר הוא המחסום האחרון. בקומת קרקע ובבניינים ותיקים הוא כמעט חובה.</span></li>
</ol>
<p>מעבר לביוב, אל תשאירו בחצר אוכל של חיות מחמד בלילה, סגרו את פחי האשפה, גזמו צמחייה שצמודה לקירות ושימו רשת על חלון השירות ועל פתחי האוורור. ואם החולדה כבר בבית, קודם לוכדים אותה, ורק אחר כך סוגרים את הדרך שבה הגיעה.</p>
'''
B += f'<h2 id="s6">{H[6]}</h2>\n' + P(S[H[6]][0])
B += '<p>קישורים רלוונטיים: <a href="https://www.ashdod.muni.il/" rel="noopener" target="_blank">אתר עיריית אשדוד</a>.</p>\n'

css = FIELD_CSS + r'''
.ph figure img{border-radius:120px 28px 28px 28px;aspect-ratio:4/5;object-fit:cover}
.one{margin:18px 0}.one img{width:100%;max-width:400px;display:block;border-radius:20px;border:3px solid var(--ink)}.one figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.tips{display:grid;gap:12px;margin:16px 0}
.tips>div{background:#fff;border:3px solid var(--ink);border-radius:18px;padding:16px;border-top:10px solid var(--beam)}
.tips h3{font:800 18px Rubik;margin:0 0 8px}.tips p{margin:0;font-size:16px;line-height:1.7}
.route{list-style:none;margin:16px 0;padding:0 0 0 0;position:relative;counter-reset:r}
.route li{counter-increment:r;position:relative;padding:0 64px 18px 0}
.route li::before{content:counter(r);position:absolute;right:0;top:0;width:46px;height:46px;border-radius:12px;background:var(--ink);color:var(--beam);display:grid;place-items:center;font:900 20px Rubik}
.route li::after{content:"";position:absolute;right:21px;top:48px;bottom:2px;width:4px;background:repeating-linear-gradient(180deg,var(--act2) 0 8px,transparent 8px 14px)}.route li:last-child::after{display:none}
.route b{display:block;font:800 17px Rubik;padding-top:10px}.route span{display:block;font-size:16px;line-height:1.7;background:#fff;border:2px solid var(--line);border-radius:14px;padding:10px 14px;margin-top:6px}
'''
toc = [('s1', 'מה עכברים מחפשים'), ('field', 'נתונים מהשטח'), ('s3', 'טיפים לפני הלכידה'), ('s4', 'מתי מדבירים חולדות'), ('sp', 'איך מונעים'), ('s6', 'הזמנת לוכד')]
hero_html = hero('אזורי שירות', 'לוכד עכברים באשדוד', 'לוכד עכברים וחולדות', 'לוכד עכברים באשדוד', 'לכידת עכברים וחולדות בכל רובעי אשדוד',
  'מהרובעים הוותיקים ועד השכונות החדשות ליד החוף – אני מגיע, מוצא מאיפה המכרסם נכנס ולוכד אותו, בבית, בחצר ובעסק.',
  'hero.jpg', 'חולדה שנלכדה במלכודת בארון מטבח באשדוד', 342, 438, 'חולדה שנלכדה בארון מטבח')
sch = schema('doc/לוכד-עכברים-באשדוד', 'לוכד עכברים באשדוד', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים באשדוד', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('השפלה הדרומית', 'לוכד עכברים ביישובים ליד אשדוד', [('', 'אשקלון', 'לוכד עכברים באשקלון'), ('', 'יבנה', 'לוכד עכברים ביבנה'), ('', 'גן יבנה', 'לוכד עכברים בגן יבנה'), ('', 'קריית מלאכי', 'לוכד עכברים בקריית מלאכי'), ('', 'גדרה', 'לוכד עכברים בגדרה')])
title = head[0].strip().replace('מחיר מ-300 ₪', 'מחיר מ-400 ₪') + ' | הלוכד'
n = page('/home/claude/mc/design/c-ashdod/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js='')
print('ok', n, title)
