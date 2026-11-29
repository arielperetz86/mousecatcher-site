import sys, re; sys.path.insert(0, '/home/claude/mc/design')
from build_city import *
U = '/doc/לוכד-עכברים-בבאר-שבע'
head, secs, FAQ = city_old(U)
def clean(a): return re.sub(r'\s+', ' ', a.split('\\u003c')[0].replace('\\r\\n', ' ')).strip()
FAQ = [(q, clean(a)) for q, a in FAQ]
FIXT = [('הזמינו אותנו!', 'הזמינו אותי!'), ('הזמנת לוכד עברים בבאר שבע', 'הזמנת לוכד עכברים בבאר שבע'),
        ('ולרוב תצטרכו לפנות לחברה שתשלח אליכם לוכד עכברים 24 שעות בבאר שבע', 'ולרוב תצטרכו לפנות ללוכד עכברים 24/6 בבאר שבע'),
        ('ובתעלות המחסן', 'ובתעלות המזגן'), ('דורשת לא מיומנות', 'דורשת מיומנות'), ('פתרון אפשרי אחרי הוא', 'פתרון אפשרי אחר הוא'),
        ('אחרי שנפתור לכם את בעיית', 'אחרי שאפתור לכם את בעיית'), ('נעזור לכם להבין', 'אעזור לכם להבין'),
        ('אנחנו נשחרר את המכרסם', 'אני משחרר את המכרסם'), ('קטנים, כהים ומחודדים', 'קטנים, כהים ומשוננים בקצוות')]
def fx(x):
    x = x.replace('\xa0', ' ')
    for a, b in FIXT: x = x.replace(a, b)
    return x
secs = [(fx(t), [fx(r) for r in rows]) for t, rows in secs]
FAQ = [(fx(q), fx(a)) for q, a in FAQ]
FAQ[2] = ('האם אתם מגיעים גם בערב ובלילה?', 'כן. אני זמין 24/6 – בכל יום חוץ משבת, גם בשעות הערב והלילה, כי אני יודע כמה קשה לחיות עם מכרסם בבית.')
S = {t: r for t, r in secs}; H = [t for t, _ in secs]
def L(x, a):
    assert a in x, a
    return x.replace(a, f'<a href="#">{a}</a>', 1)
def P(x): return f'<p>{x}</p>\n'
D = city_data('באר שבע')
desc = head[2].replace('בשירות 24 שעות. אנו מציעים', 'בשירות 24/6. אני מציע')

B = f'<h2 id="s0">{H[0]}</h2>\n' + P(S[H[0]][0])
s1 = S[H[1]]
B += f'<h2 id="s1">{H[1]}</h2>\n' + P(L(s1[0], 'להרחקת מכרסמים'))
labels = ['רעשי כרסום בלילה', 'סימני כרסום על מזון', 'גללים בפינות ובארונות', 'כתמי שתן על הקיר']
B += '<div class="signs">' + ''.join(f'<div><span>סימן {i+1}</span><h3>{labels[i]}</h3><p>{x.lstrip("√ ").strip()}</p></div>' for i, x in enumerate(s1[1:5])) + '</div>\n'
B += field_card('באר שבע', D, 'הדברה ולכידת מכרסמים בבאר שבע – הנתונים מהשטח', kicker='מהשכונות של באר שבע – נתונים אמיתיים')
s2 = S[H[2]]
B += f'<h2 id="s2">{H[2]}</h2>\n' + P(s2[0]) + P(L(s2[1], 'מדביר חולדות'))
s3 = S[H[3]]
B += f'<h2 id="s3">{H[3]}</h2>\n' + ''.join(P(x) for x in s3)
s4 = S[H[4]]
B += f'<h2 id="s4">{H[4]}</h2>\n' + P(s4[0]) + P(s4[1])
B += form('צריכים לוכד בבאר שבע?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים בבאר שבע')
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(S[H[5]][0])
# מניעה – באר שבע: קיץ / חורף
B += '''<h2 id="sp">איך מונעים עכברים וחולדות בבאר שבע – מה אתם התושבים יכולים לעשות</h2>
<p>באר שבע היא עיר מדברית, והמכרסמים בה מתנהגים אחרת מאשר במרכז. בקיץ החם והיבש הם מחפשים בעיקר מים, ומגיעים לכל מקום שיש בו טפטוף או השקיה. בחורף, כשהלילות במדבר קרים, הם נכנסים פנימה לחפש חום, ובמערכת העבודות שלי נובמבר הוא החודש העמוס ביותר בעיר. השכונות שבשולי העיר גובלות בשטחים פתוחים ובנחל באר שבע, ובשכונות הוותיקות יש הרבה בתי קרקע עם חצר, מחסן ודשא – בדיוק המקומות שמכרסמים אוהבים.</p>
<p>עוד הבדל: בבאר שבע יש יחסית הרבה עכברים, לא רק חולדות. בערך אחת מכל שלוש קריאות שלי בעיר היא על עכבר, יותר מבתל אביב, בירושלים או בחיפה. עכבר נכנס דרך פתח קטן מאוד, ולכן אטימה היא חלק גדול מהמניעה. כך כדאי להתכונן לכל עונה:</p>
<div class="seas"><div class="hot"><h3>בקיץ – לא להשאיר מים</h3><ul>
<li>תקנו טפטוף ממזגנים, מברזים בחצר ומצנרת ההשקיה.</li>
<li>אל תשאירו בחוץ קערת מים של חיות מחמד בלילה.</li>
<li>השקו בבוקר ולא בערב, כדי שהגינה לא תהיה רטובה בשעות שבהן מכרסמים יוצאים.</li>
<li>גזמו דשא גבוה וצמחייה צפופה ליד קירות הבית.</li>
</ul></div><div class="cold"><h3>לקראת החורף – לסגור את הבית</h3><ul>
<li>אטמו חריצים מתחת לדלתות ובמעברי צנרת – עכבר עובר בפתח ברוחב של עיפרון.</li>
<li>שימו רשת על פתחי האוורור ועל החורים סביב צינור המזגן.</li>
<li>סדרו את המחסן: מדפים במקום ערימות על הרצפה, וקופסאות סגורות במקום שקים.</li>
<li>שמרו אוכל יבש ומזון לחיות בכלים אטומים.</li>
</ul></div></div>
<p>כל השנה חשוב לשמור על פחי אשפה סגורים ולא להשאיר ערימות של עצים, קרטונים וגרוטאות בחצר. כשהמקור הוא בשטח הציבורי – פחים עירוניים, ביוב פתוח או מגרש מוזנח ליד הבית – פנו למוקד העירוני של עיריית באר שבע בטלפון 106. ואם המכרסם כבר בבית, קודם לוכדים אותו, ורק אחר כך סוגרים את הדרך.</p>
<figure class="one"><img src="img/sealed.jpg" alt="סתימת מחילה של חולדה בחצר בית בבאר שבע" width="600" height="599" loading="lazy"><figcaption>מחילה בחצר שנסתמה אחרי הלכידה – כך מונעים מחולדה חדשה להיכנס</figcaption></figure>
'''
B += '<p>קישורים רלוונטיים: <a href="https://www.beer-sheva.muni.il/" rel="noopener" target="_blank">אתר עיריית באר שבע</a>.</p>\n'
B += faq(FAQ, 's6', H[6])

css = FIELD_CSS + r'''
.ph figure img{border-radius:28px 28px 120px 28px;aspect-ratio:1/1;object-fit:cover}
.one{margin:18px 0}.one img{width:100%;max-width:420px;display:block;border-radius:20px;border:3px solid var(--ink)}.one figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.signs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0}
.signs>div{background:#fff;border:3px solid var(--ink);border-radius:18px;padding:16px;border-top-width:10px;border-top-color:var(--act2)}
.signs span{font:800 13px Rubik;color:var(--act2)}.signs h3{font:800 18px Rubik;margin:2px 0 8px}.signs p{margin:0;font-size:15.5px;line-height:1.7}
.seas{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}
.seas>div{border:3px solid var(--ink);border-radius:20px;padding:16px 18px;background:#fff}
.seas .hot{background:#fff3e6}.seas .cold{background:#eef5fb}
.seas h3{font:800 18px Rubik;margin:0 0 8px}.seas ul{margin:0;padding-inline-start:20px}.seas li{margin:6px 0;font-size:16px;line-height:1.65}
@media(max-width:700px){.signs,.seas{grid-template-columns:1fr}}
'''
toc = [('s1', 'סימנים למכרסם'), ('field', 'נתונים מהשטח'), ('s2', 'איפה הם מסתתרים'), ('s4', 'הדברת חולדות'), ('sp', 'איך מונעים'), ('s6', 'שאלות נפוצות')]
hero_html = hero('אזורי שירות', 'לוכד עכברים בבאר שבע', 'לוכד עכברים וחולדות', 'לוכד עכברים בבאר שבע', 'לכידת עכברים וחולדות בכל שכונות באר שבע',
  'מהשכונות הוותיקות ועד השכונות החדשות בשולי העיר – אני מגיע, מוצא איפה המכרסם מסתתר ולוכד אותו, בבית, בחצר ובעסק.',
  'hero.jpg', 'חולדה שנלכדה בבית עסק בבאר שבע', 400, 391, 'חולדה שנלכדה בין כבלים בבית עסק')
sch = schema('doc/לוכד-עכברים-בבאר-שבע', 'לוכד עכברים בבאר שבע', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים בבאר שבע', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('בנגב', 'לוכד עכברים ביישובים סביב באר שבע', [('', 'עומר', 'לוכד עכברים בעומר'), ('', 'להבים', 'לוכד עכברים בלהבים'), ('', 'מיתר', 'לוכד עכברים במיתר'), ('', 'אופקים', 'לוכד עכברים באופקים'), ('', 'נתיבות', 'לוכד עכברים בנתיבות')])
title = head[0].strip().replace('24 שעות החל מ-300 ₪', '24/6 החל מ-400 ₪') + ' | הלוכד'
n = page('/home/claude/mc/design/c-beer-sheva/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js='')
print('ok', n, title)
