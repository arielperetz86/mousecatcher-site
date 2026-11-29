import sys, re; sys.path.insert(0, '/home/claude/mc/design')
from build_city import *
U = '/doc/לוכד-עכברים-בחיפה'
head, secs, FAQ = city_old(U)
def clean(a): return re.sub(r'\s+', ' ', a.split('\\u003c')[0].replace('\\r\\n', ' ')).strip()
FAQ = [(q, clean(a)) for q, a in FAQ]
FAQ[3] = (FAQ[3][0], 'כשמשחררים את החולדה או העכבר במרחק של ק״מ ומעלה מהמקום שבו נתפסו, אין סיכוי שהם יחזרו אליכם.')
FIXT = [('מצד שני, האופציה להרעיל את החולדות היא למעשה האפשרות האחרונה שבה יבחר מדביר מקצועי. החולדות מתרכזות בתוך בורות ביוב, וקשה מאד עד בלתי אפשרי לאתר אותן אחרי ההרעלה. מה שזה אומר בעצם הוא שהן עלולות למות, להסריח ולזהם את כל הסביבה. לכן, הדבר הנכון ביותר לעשות הוא ללכוד חולדות שנמצאות בתוך בניין או בית ולהחזיר את החיים לקדמותם.', 'ההדברה מתחלקת לפי המקום. בבורות הביוב, שבהם החולדות מתרכזות, אני מכניס רעל שמיועד לביוב, עם ציפוי שמגן עליו מהרטיבות. בתוך הבניין או הבית אני לוכד את החולדה ולא מרעיל אותה, כי חולדה שאוכלת רעל בפנים עלולה למות במקום מסתור, בתוך קיר או מתחת לארון, ולהסריח. כך מטפלים במקור שבביוב, ומחזירים את הבית לקדמותו.'), ('אנו ערוכים לספק שירותי לכידת עכבר או לכידת חולדה בחיפה בכל שעה לאורך היממה ובמחיר מצוין!', 'אני ערוך לספק שירותי לכידת עכבר או לכידת חולדה בחיפה 24/6 ובמחיר מצוין!'),
        ('הם יכולים להתחבר בתוך ארונות המבטח', 'הם יכולים להתחבא בתוך ארונות המטבח'),
        ('נדאג ללכידה באמצעות תיבות האכלה סגורות', 'אדאג לטיפול באמצעות תיבות האכלה סגורות'),
        ('לוכד חולדות בחיפה 24/7 לשירותכם', 'לוכד חולדות בחיפה 24/6 לשירותכם'),
        ('אנו זמינים לקריאות מכם לאורך כל שעות היממה ונוכל לשלוח לוכד עכברים בחיפה 24 שעות שיפעל', 'אני זמין לקריאות שלכם 24/6 ויכול להגיע כלוכד עכברים בחיפה כדי לפעול'),
        ('אנו מתחייבים לשירות מהיר, אדיב ומקצועי בכל שעה ויום, כולל סופי שבוע, חגים ומועדים, בין אם', 'אני מתחייב לשירות מהיר, אדיב ומקצועי, בין אם'),
        ('בנוסף ניתן להתייעץ עם לוכד חולדות בחיפה טלפונית לפני הגעתו,', 'בנוסף אפשר להתייעץ איתי בטלפון לפני שאני מגיע,'),
        ('חיות מלמד', 'חיות מחמד'),
        ('אנחנו יודעים איפה הם מתחבאים, אנחנו יודעים לזהות מראש את נתיבי התנועה שלהם ובהתאם אנחנו יודעים', 'אני יודע איפה הם מתחבאים, אני יודע לזהות מראש את נתיבי התנועה שלהם ובהתאם אני יודע'),
        ('אנחנו נאתר עבורכם את המקומות שדרכם הגיעו העכברים, ונמליץ לכם', 'אני אאתר עבורכם את המקומות שדרכם הגיעו העכברים, ואמליץ לכם')]
def fx(x):
    x = x.replace("\xa0", " ")
    for a, b in FIXT: x = x.replace(a, b)
    return x
secs = [(fx(t), [fx(r) for r in rows]) for t, rows in secs]
FAQ = [(fx(q), fx(a)) for q, a in FAQ]
S = {t: r for t, r in secs}; H = [t for t, _ in secs]
def L(x, a):
    assert a in x, a
    return x.replace(a, f'<a href="#">{a}</a>', 1)
def P(x): return f'<p>{x}</p>\n'
D = city_data('חיפה')
desc = head[2].replace('24 שעות ביממה! אנו מציעים', '24/6! אני מציע')

B = f'<h2 id="s0">{H[0]}</h2>\n' + P(S[H[0]][0])
B += f'<h2 id="s1">{H[1]}</h2>\n' + P(L(S[H[1]][0], 'איך יודעים שיש עכבר בבית?'))
B += f'<h2 id="s2">{H[2]}</h2>\n' + P(L(S[H[2]][0], 'למדביר עכברים מקצועי'))
B += '<figure class="one"><img src="img/shutter.jpg" alt="חולדה מטפסת על תריס חלון בדירה בחיפה" width="454" height="463" loading="lazy"><figcaption>חולדה על תריס של חלון – ככה הן מגיעות גם לקומות גבוהות</figcaption></figure>\n'
B += field_card('חיפה', D, 'עכברים וחולדות בחיפה – מה מראות העבודות שלי', kicker='מההר ועד העיר התחתית – נתונים אמיתיים')
B += f'<h2 id="s3">{H[3]}</h2>\n' + P(S[H[3]][0])
s5 = S[H[4]]
B += f'<h2 id="s4">{H[4]}</h2>\n'
B += '''<ol class="road"><li><b>בדיקה</b><span>סימני כרסום, גללים ומקום שבו ראיתם את המכרסם</span></li><li><b>זיהוי</b><span>עכבר או חולדה, ובערך כמה</span></li><li><b>מסלול</b><span>השביל הקבוע מהמחבוא אל האוכל</span></li><li><b>מלכודות</b><span>לאורך השביל, עם פיתיון</span></li><li><b>איסוף</b><span>חזרה לבית, איסוף ושחרור בשטח פתוח</span></li></ol>\n'''
B += P(s5[0]) + P(s5[1])
s6 = S[H[5]]
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(s6[0]) + P(L(s6[1], 'תיבות האכלה סגורות'))
B += f'<h2 id="s6">{H[6]}</h2>\n' + P(S[H[6]][0])
B += f'<h2 id="s7">{H[7]}</h2>\n' + P(S[H[7]][0])
B += form('צריכים לוכד בחיפה?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים בחיפה')
# מניעה – חיפה: טבלת "מה רואים – מה עושים"
B += '''<h2 id="sp">איך מונעים עכברים וחולדות בחיפה – מה אתם התושבים יכולים לעשות</h2>
<p>חיפה בנויה על ההר, ולכן הבעיה בה שונה מבעיה של עיר מישורית. כמעט כל שכונה גובלת בוואדי או ביער של הכרמל, והמכרסמים חיים בשטחים הפתוחים האלה ועולים אל הבניינים שבקצה. הרבה בניינים בעיר בנויים על מדרון, עם קומת עמודים, מחסנים וחללים פתוחים מתחת לבניין, שהם מקום מחבוא נוח וחשוך. בעיר התחתית ובאזור הנמל יש בניינים ישנים, ביוב ותיק ומסעדות צפופות. ויש עוד גורם שקיים כמעט רק בחיפה: חזירי הבר מפילים פחים בלילה ומפזרים את האשפה ברחוב, וזה מזון זמין לחולדות.</p>
<p>במערכת העבודות שלי, כמעט שלוש מכל ארבע קריאות בחיפה הן על חולדה, והאסלה היא המקום שממנו הן מגיעות הכי הרבה. החדשות הטובות הן שרוב הדרכים שלהן אל הבית אפשר לסגור. אלה הדברים שאני רואה הכי הרבה בבתים בחיפה, ומה אתם יכולים לעשות:</p>
<div class="tscroll"><table class="fix"><thead><tr><th>מה רואים בבית או בבניין</th><th>מה אפשר לעשות</th></tr></thead><tbody>
<tr><td>הבניין גובל בוואדי, ביער או בשטח פתוח</td><td>גזמו צמחייה שנוגעת בקירות ובגג, והתקינו רשת מתכת בפתחי האוורור ובחלונות של קומת הקרקע.</td></tr>
<tr><td>קומת עמודים, מחסנים או חלל פתוח מתחת לבניין</td><td>פנו גרוטאות וקרטונים, סגרו את החלל ברשת או בדלת, ואחסנו דברים על מדפים ולא על הרצפה.</td></tr>
<tr><td>פחים שחזירי בר הפילו ואשפה מפוזרת</td><td>השתמשו בפחים עם מכסה נעול או במסתור סגור לפחים, ואל תוציאו שקיות אשפה לרחוב בלילה.</td></tr>
<tr><td>חולדה שעלתה באסלה בבניין ישן</td><td>שסתום אל חוזר באסלה סוגר את הדרך מהביוב לתמיד, וכדאי במיוחד בקומת קרקע ובבניינים ישנים.</td></tr>
<tr><td>חולדות על תריסים, צנרת חיצונית ומרפסות</td><td>אטמו את המעבר של הצנרת אל הבית ושימו רשת על חלון השירות. חולדה מטפסת גם לקומות גבוהות.</td></tr>
<tr><td>חורים סביב צינורות המזגן והגז</td><td>מלאו את החור בצמר פלדה וסגרו מעליו במלט או בסיליקון, כי סיליקון לבד המכרסמים יכרסמו.</td></tr>
</tbody></table></div>
<p>כשהבעיה מגיעה מהשטח הציבורי – פחים עירוניים, בור ביוב פתוח או מגרש מוזנח – פנו למוקד העירוני של עיריית חיפה בטלפון 106. ואם המכרסם כבר בתוך הבית, המניעה לא תוציא אותו: קודם לוכדים, ורק אחר כך סוגרים את הדרך שבה הוא נכנס.</p>
'''
B += f'<h2 id="s8">{H[8]}</h2>\n' + P(L(S[H[8]][0], 'הדברת מכרסמים'))
B += f'<h2 id="s9">{H[9]}</h2>\n' + P(S[H[9]][0])
B += f'<h2 id="s10">{H[10]}</h2>\n' + P(S[H[10]][0])
B += '<p>קישורים רלוונטיים: <a href="https://www.haifa.muni.il/" rel="noopener" target="_blank">אתר עיריית חיפה</a>.</p>\n'
B += faq(FAQ, 's11', H[11])

css = FIELD_CSS + r'''
.ph figure img{border-radius:50% 50% 28px 28px;aspect-ratio:5/6;object-fit:cover;object-position:center 30%}
.one{margin:18px 0}.one img{width:100%;max-width:420px;display:block;border-radius:20px;border:3px solid var(--ink)}.one figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.road{list-style:none;padding:0;margin:16px 0;display:grid;grid-template-columns:repeat(5,1fr);gap:0;counter-reset:r;position:relative}
.road li{counter-increment:r;text-align:center;padding:0 6px;position:relative}
.road li::before{content:counter(r);display:grid;place-items:center;width:44px;height:44px;margin:0 auto 8px;border-radius:50%;background:var(--beam);border:3px solid var(--ink);font:900 18px Rubik;position:relative;z-index:1}
.road li::after{content:"";position:absolute;top:21px;right:50%;width:100%;height:3px;background:var(--ink)}.road li:last-child::after{display:none}
.road b{display:block;font:800 16px Rubik}.road span{display:block;font-size:14px;color:var(--mute);line-height:1.5}
@media(max-width:700px){.road{grid-template-columns:1fr;gap:10px}.road li{display:grid;grid-template-columns:44px 1fr;gap:4px 12px;text-align:right;align-items:center}.road li::before{grid-row:span 2;margin:0}.road li::after{top:44px;right:21px;width:3px;height:calc(100% - 34px)}}
.tscroll{overflow-x:auto;margin:14px 0}
.fix{width:100%;min-width:480px;border-collapse:separate;border-spacing:0;border:3px solid var(--ink);border-radius:18px;overflow:hidden;background:#fff;font-size:16px}
.fix th{background:var(--ink);color:#fff;font:800 16px Rubik;padding:12px;text-align:right}
.fix td{padding:12px;border-top:2px solid var(--line);vertical-align:top;line-height:1.65}.fix td:first-child{font-weight:700;width:38%;background:var(--beam2);border-inline-end:2px solid var(--line)}
@media(max-width:600px){.fix{min-width:0;border-radius:16px}.fix thead{display:none}.fix tr,.fix td{display:block;width:auto!important}.fix td:first-child{border-inline-end:0}.fix tr+tr td:first-child{border-top:3px solid var(--ink)}.fix td+td{border-top:0}}
'''
toc = [('s1', 'מקומות מסתור'), ('field', 'נתונים מהשטח'), ('s4', 'איך לוכדים'), ('s5', 'רעל – מותר?'), ('sp', 'איך מונעים'), ('s8', 'זמינות 24/6'), ('s11', 'שאלות נפוצות')]
hero_html = hero('אזורי שירות', 'לוכד עכברים בחיפה', 'לוכד עכברים וחולדות', 'לוכד עכברים בחיפה', 'לכידת עכברים וחולדות בכל שכונות חיפה והכרמל',
  'מהכרמל ועד העיר התחתית, מבתים על המדרון ועד דירות בקומה גבוהה – אני מגיע, מאתר את השביל של המכרסם ולוכד אותו.',
  'hero.jpg', 'לכידת עכבר בלילה בחיפה', 350, 410, 'עכבר שנלכד בלילה ליד בניין מגורים')
sch = schema('doc/לוכד-עכברים-בחיפה', 'לוכד עכברים בחיפה', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים בחיפה', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('הקריות והסביבה', 'לוכד עכברים בערים ליד חיפה', [('', 'קריית אתא', 'לוכד עכברים בקריית אתא'), ('', 'קריית ביאליק', 'לוכד עכברים בקריית ביאליק'), ('', 'קריית מוצקין', 'לוכד עכברים בקריית מוצקין'), ('', 'נשר', 'לוכד עכברים בנשר'), ('', 'טירת כרמל', 'לוכד עכברים בטירת כרמל')])
title = head[0].strip().replace('מחיר מ-300 ₪', 'מחיר מ-400 ₪') + ' | הלוכד'
n = page('/home/claude/mc/design/c-haifa/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js='')
print('ok', n, title)
