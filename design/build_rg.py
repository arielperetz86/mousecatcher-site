import sys, re; sys.path.insert(0, '/home/claude/mc/design')
from build_city import *
U = '/doc/לוכד-עכברים-ברמת-גן'
head, secs, FAQ = city_old(U)
def clean(a): return re.sub(r'\s+', ' ', a.split('\\u003c')[0].replace('\\r\\n', ' ')).strip()
FAQ = [(q, clean(a)) for q, a in FAQ]
FIXT = [('ובזמינות 24/7', 'ובזמינות 24/6'), ('העבדה של לוכד חולדות ברמת גן 24 שעות', 'העבודה של לוכד חולדות ברמת גן 24/6'),
        ('תפיסת עכברים 24 שעות ביממה', 'תפיסת עכברים 24/6'), ('המטרה שלנו היא', 'המטרה שלי היא'),
        ('הדברת מכרסמים במקרה שכזה כוללת פיזור פיתיונות מורעלים בתוך בור הביוב עצמו, כשהפיתיונות הם כאלה שמיועדים ספציפית לביוב (יש להם ציפוי מיוחד שמגן עליהם).',
         'הדברת מכרסמים במקרה שכזה כוללת פיזור רעל בתוך בור הביוב עצמו, כשהרעל הוא כזה שמיועד ספציפית לביוב (יש לו ציפוי מיוחד שמגן עליו).'),
        ('יכולה למשוך אדם', 'יכולה לנשוך אדם')]
def fx(x):
    x = x.replace('\xa0', ' ')
    for a, b in FIXT: x = x.replace(a, b)
    return x
secs = [(fx(t), [fx(r) for r in rows]) for t, rows in secs]
FAQ = [(fx(q), fx(a)) for q, a in FAQ]
S = {t: r for t, r in secs}; H = [t for t, _ in secs]
def L(x, a):
    assert a in x, a
    return x.replace(a, f'<a href="#">{a}</a>', 1)
def P(x): return f'<p>{x}</p>\n'
D = city_data('רמת גן')
desc = head[2].replace('שזמין 24 שעות גם בלילה', 'שזמין 24/6 גם בלילה').replace('אנו מציעים', 'אני מציע')

B = f'<h2 id="s0">{H[0]}</h2>\n' + P(S[H[0]][0])
s1 = S[H[1]]
B += f'<h2 id="s1">{H[1]}</h2>\n' + P(s1[0]) + P(s1[1])
B += field_card('רמת גן', D, 'רמת גן במספרים – לכידת חולדות ועכברים מהשטח', kicker='מהבורסה ועד תל בנימין – נתונים אמיתיים')
s2 = S[H[2]]
B += f'<h2 id="s2">{H[2]}</h2>\n' + P(s2[0]) + P(L(s2[1], 'איך לזהות קקי של עכבר או חולדה?')) + P(s2[2])
s3 = S[H[3]]
B += f'<h2 id="s3">{H[3]}</h2>\n' + P(s3[0]) + P(s3[1])
B += f'<h2 id="s4">{H[4]}</h2>\n' + P(S[H[4]][0])
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(L(S[H[5]][0], 'הדברת מכרסמים'))
B += '<figure class="one"><img src="img/sewer.jpg" alt="חולדה בצנרת ביוב בבניין ברמת גן" width="478" height="632" loading="lazy"><figcaption>חולדה בצינור ביוב – מכאן היא עולה אל הבניין</figcaption></figure>\n'
# מקומות מסתור – "מפת דירה"
spots = [x.lstrip('* ').strip() for x in S[H[6]]]
B += f'<h2 id="s6">{H[6]}</h2>\n<p>אלה המקומות שאני בודק ראשונים כשאני נכנס לדירה ברמת גן. לחצו על מקום כדי לראות מה אני מחפש בו:</p>\n'
why = ['סדק או חור ליד צנרת, בעיקר מתחת לכיור ומאחורי הארונות.', 'גללים וריח בפתחי המזגן, והפתח שבו הצינור יוצא מהקיר.', 'חור הניקוז, הפתח של צינור המכונה וחלון השירות.', 'רעשי ריצה בלילה וגללים ליד פתחי האוורור.', 'הצינורות והפתח בקיר שמאחורי המכונה.', 'גללים ושאריות מזון במרווח החם שמאחורי המנוע.', 'סימני כרסום בגב הארונות ובפנלים.', 'חורים בגבס וגללים ליד גופי התאורה.']
B += '<div class="plan">' + ''.join(f'<details><summary><i>{i+1}</i>{x}</summary><p>{why[i]}</p></details>' for i, x in enumerate(spots)) + '</div>\n'
B += form('צריכים לוכד ברמת גן?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים ברמת גן')
# מניעה – רמת גן: לפי דחיפות
B += '''<h2 id="sp">איך מונעים חולדות ועכברים ברמת גן – מה אתם התושבים יכולים לעשות</h2>
<p>ברמת גן כמעט כל הקריאות שלי הן על חולדות: יותר משמונה מכל עשר. העיר צפופה, יש בה הרבה בניינים ישנים לצד מגדלים חדשים, ופרויקטים של התחדשות עירונית ותמ״א 38 הורסים מחילות ודוחפים חולדות אל הבניינים הסמוכים. אזור הבורסה מלא במסעדות ובפחים, ובקצוות העיר יש שטחים ירוקים גדולים – הפארק הלאומי, גני יהושע והירקון – שבהם החולדות חיות ומהם הן נכנסות לשכונות. בבתים הוותיקים יותר, עם גג רעפים וחצר, הן מוצאות מקום מחבוא נוח.</p>
<p>את רוב המניעה אפשר לעשות לבד. סידרתי את מה שכדאי לעשות לפי סדר הדחיפות:</p>
<div class="prio"><div class="p1"><h3>קודם כול</h3><ul><li>שסתום אל חוזר באסלה, אם אתם בקומת קרקע או בבניין ישן.</li><li>מכסים תקינים ואטומים לבורות הביוב בחצר הבניין.</li><li>פחים סגורים בחדר האשפה, ולא שקיות על הרצפה.</li></ul></div>
<div class="p2"><h3>בשבועות הקרובים</h3><ul><li>אטימת מעברי צנרת אל הדירה בצמר פלדה ומלט.</li><li>רשת מתכת על חלון השירות ועל פתחי האוורור.</li><li>אטימת החור סביב צינור המזגן.</li></ul></div>
<div class="p3"><h3>כהרגל קבוע</h3><ul><li>גיזום צמחייה וקיסוס שנוגעים בקירות ובגג.</li><li>לא להשאיר בחוץ בלילה אוכל של חיות מחמד.</li><li>לבדוק פעם בעונה את הרעפים ואת פתחי הגג.</li></ul></div></div>
<p>כשיש אתר בנייה צמוד לבניין, כדאי לבקש מהקבלן ומוועד הבית להציב תיבות האכלה לפני תחילת העבודות, כי זה הזמן שבו חולדות עוברות לבניינים הסמוכים. מפגע ציבורי, כמו פחים עירוניים שגולשים או בור ביוב פתוח ברחוב, מדווחים למוקד העירוני של עיריית רמת גן בטלפון 106. ואם החולדה כבר בבית, קודם לוכדים אותה ורק אחר כך סוגרים את הדרך.</p>
'''
B += f'<h2 id="s7">{H[7]}</h2>\n' + P(S[H[7]][0])
B += '<p>קישורים רלוונטיים: <a href="https://www.ramat-gan.muni.il/" rel="noopener" target="_blank">אתר עיריית רמת גן</a>.</p>\n'
B += faq(FAQ, 's8', H[8])

css = FIELD_CSS + r'''
.ph figure img{border-radius:28px;aspect-ratio:5/6;object-fit:cover;transform:rotate(1.5deg)}
.one{margin:18px 0}.one img{width:100%;max-width:380px;display:block;border-radius:20px;border:3px solid var(--ink)}.one figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.plan{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:16px 0;padding:14px;border:3px solid var(--ink);border-radius:20px;background:repeating-linear-gradient(0deg,transparent 0 27px,#e9e3d6 27px 28px),repeating-linear-gradient(90deg,transparent 0 27px,#e9e3d6 27px 28px),#fbf8f1}
.plan details{background:#fff;border:2px solid var(--ink);border-radius:14px;padding:10px 12px}
.plan summary{cursor:pointer;list-style:none;font:700 15.5px Rubik;display:flex;gap:8px;align-items:center}.plan summary::-webkit-details-marker{display:none}
.plan i{font-style:normal;flex:none;width:26px;height:26px;border-radius:50%;background:var(--beam);border:2px solid var(--ink);display:grid;place-items:center;font:900 13px Rubik}
.plan details[open]{border-color:var(--act2);box-shadow:3px 3px 0 var(--act2)}.plan p{margin:8px 0 0;font-size:14.5px;line-height:1.6}
.prio{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:16px 0}
.prio>div{border:3px solid var(--ink);border-radius:18px;padding:14px 16px;background:#fff;border-inline-start-width:12px}
.prio .p1{border-inline-start-color:var(--act2)}.prio .p2{border-inline-start-color:var(--beam)}.prio .p3{border-inline-start-color:#5b8a5b}
.prio h3{font:800 17px Rubik;margin:0 0 8px}.prio ul{margin:0;padding-inline-start:18px}.prio li{margin:5px 0;font-size:15.5px;line-height:1.6}
@media(max-width:900px){.plan{grid-template-columns:1fr 1fr}.prio{grid-template-columns:1fr}}@media(max-width:420px){.plan{grid-template-columns:1fr}}
'''
toc = [('s1', 'למה למהר'), ('field', 'רמת גן במספרים'), ('s2', 'סימנים בבית'), ('s3', 'לכידה או הדברה'), ('s5', 'חולדות בביוב'), ('s6', 'איפה הם מסתתרים'), ('sp', 'איך מונעים'), ('s8', 'שאלות ותשובות')]
hero_html = hero('אזורי שירות', 'לוכד עכברים ברמת גן', 'לוכד עכברים וחולדות', 'לוכד עכברים ברמת גן', 'לכידת חולדות ועכברים בכל שכונות רמת גן',
  'מבנייני מגורים ותיקים ועד מגדלים חדשים – אני מגיע, מאתר מאיפה המכרסם נכנס ולוכד אותו, בדירה, בחצר ובגג הרעפים.',
  'hero.jpg', 'חולדה שנלכדה במלכודת כלוב ברמת גן', 500, 600, S[H[1]][2])
sch = schema('doc/לוכד-עכברים-ברמת-גן', 'לוכד עכברים ברמת גן', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים ברמת גן', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('גוש דן', 'לוכד עכברים בערים שגובלות ברמת גן', [('', 'גבעתיים', 'לוכד עכברים בגבעתיים'), ('', 'בני ברק', 'לוכד עכברים בבני ברק'), ('', 'קריית אונו', 'לוכד עכברים בקריית אונו'), ('', 'פתח תקווה', 'לוכד עכברים בפתח תקווה'), ('', 'גבעת שמואל', 'לוכד עכברים בגבעת שמואל')])
title = head[0].strip().replace('מחיר מ-300 ₪', 'מחיר מ-400 ₪') + ' | הלוכד'
n = page('/home/claude/mc/design/c-ramat-gan/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js='')
print('ok', n, title)
