import sys, re; sys.path.insert(0, '/home/claude/mc/design')
from build_city import *
U = '/doc/לוכד-עכברים-בנתניה'
head, secs, FAQ = city_old(U)
FIXT = [('החולדה נוטה להשאיר בבית גללים שמאד דומים בצורתם לגרגירי אורז.', 'העכבר משאיר גללים קטנים שדומים בצורתם לגרגירי אורז, עם קצוות משוננים, והחולדה משאירה גללים גדולים יותר, עם קצה מחודד.'), ('בנוסף, היא משאירה את הגללים הללו באותו מקום.', 'בנוסף, הם נוטים להשאיר את הגללים באותו מקום.'), ('סביר להניח שיש חולדה בבית.', 'סביר להניח שיש מכרסם בבית.'), ('בבית קרקע המדביר יצטרך לשים רעלים בביוב, על מנת שהחולדות והעכברים יברחו למעלה.', 'בבית קרקע המדביר יצטרך לשים בבורות הביוב רעל שמיועד לביוב, כדי לטפל בחולדות שחיות בהם לפני שהן מגיעות לבית.'), ('וימצאו את מותם לאחר 48 שעות לכל היותר. אל דאגה, החולדות והעכברים לא ימותו בקרבת הבית שלכם, הם תמיד מעדיפים למות הרחק מהסביבה שבה הם שהו.', 'וימצאו את מותם בדרך כלל תוך 3–5 ימים. תיבות ההאכלה מוצבות מחוץ לבית, ולכן בתוך הבית עצמו אני מעדיף לכידה: חולדה שאכלה רעל בפנים עלולה למות במקום מסתור, בתוך קיר או מתחת לארון, ולהסריח.'), ('עליכם להזמין לוכד עכברים בנתניה דרכנו שיתפוס', 'עליכם להזמין לוכד עכברים בנתניה שיתפוס')]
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
D = city_data('נתניה')
desc = head[2].replace('שזמין 24 שעות', 'שזמין 24/6').replace('אנו מציעים', 'אני מציע')
ids = {}
B = ''
for i, h in enumerate(H):
    ids[h] = f's{i}'
    rows = S[h]
    if i == 1: rows = [L(rows[0], 'מדביר עכברים')]
    if i == 8: rows = [L(rows[0], 'איך יודעים שיש חולדה או עכבר בבית')]
    if i == 9:
        B += f'<h2 id="s{i}">{h}</h2>\n<div class="alert"><b>חשוב</b><p>{rows[0]}</p></div>\n'; continue
    B += f'<h2 id="s{i}">{h}</h2>\n' + ''.join(P(r) for r in rows)
    if i == 0: B += field_card('נתניה', D, 'מכרסמים בנתניה – הנתונים מהעבודות שלי', kicker='מהטיילת ועד השכונות החדשות – נתונים אמיתיים')
    if i == 8: B += '<figure class="one"><img src="img/curtain.jpg" alt="וילון שחולדה כרסמה בבית בנתניה" width="400" height="478" loading="lazy"><figcaption>וילון שחולדה כרסמה – גם זה סימן שיש חולדה בבית</figcaption></figure>\n'
    if i == 5:
        B += form('צריכים לוכד בנתניה?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים בנתניה')
# מניעה – נתניה: סיבוב בדיקה מבחוץ ומבפנים
B += '''<h2 id="sp">איך מונעים חולדות ועכברים בנתניה – מה אתם התושבים יכולים לעשות</h2>
<p>נתניה בנויה לאורך החוף, ובכל אזור בה הבעיה נראית קצת אחרת. לאורך הטיילת וסביב כיכר העצמאות יש ריכוז גדול של מסעדות, בתי מלון ופחים, ושם החולדות מוצאות מזון בשפע. בשכונות הוותיקות יש הרבה בתים פרטיים ובתי קרקע עם חצר, מחסן וגינה, והשכונות החדשות בדרום העיר נבנו ליד חולות ושטחים פתוחים שמהם המכרסמים מגיעים. במערכת העבודות שלי רוב הקריאות בעיר הן על חולדות, והן מתחלקות בין האסלה, המטבח, החצר ובתי העסק.</p>
<p>הדרך הכי פשוטה למנוע מכרסמים היא סיבוב בדיקה של רבע שעה סביב הבית, פעם בכמה חודשים. כך אני ממליץ לעשות אותו:</p>
<div class="walk"><div><h3>מבחוץ</h3><ol>
<li>מכסי בורות הביוב בחצר – שלמים ויושבים במקומם.</li>
<li>פחי האשפה – עם מכסה סגור, בלי שקיות לידם.</li>
<li>צמחייה – לא נוגעת בקירות, בגג או בחלונות.</li>
<li>מחילות – חורים בקרקע ליד הקירות ומתחת לריצוף.</li>
<li>אוכל ומים – בלי קערות של חיות מחמד ופירות שנפלו מהעצים.</li>
</ol></div><div><h3>מבפנים</h3><ol>
<li>מעברי צנרת – בארון הכיור ומאחורי מכונת הכביסה, אטומים.</li>
<li>האסלה – בבית קרקע או בבניין ישן כדאי שסתום אל חוזר.</li>
<li>פתחי אוורור וחלון השירות – עם רשת מתכת.</li>
<li>צינור המזגן – בלי חור פתוח סביבו בקיר.</li>
<li>מזון יבש – בכלים סגורים, לא בשקיות פתוחות.</li>
</ol></div></div>
<p>לבתי עסק, בעיקר מסעדות ובתי קפה באזור הטיילת, כדאי להחזיק תיבות האכלה קבועות סביב המבנה ולהוציא את הפסולת בסוף כל משמרת. מפגע ציבורי, כמו פחים עירוניים שגולשים או בור ביוב פתוח ברחוב, מדווחים למוקד העירוני של עיריית נתניה בטלפון 106. ואם המכרסם כבר בבית, קודם לוכדים אותו ורק אחר כך סוגרים את הדרך שבה נכנס.</p>
'''
B += '<p>קישורים רלוונטיים: <a href="https://www.netanya.muni.il/" rel="noopener" target="_blank">אתר עיריית נתניה</a>.</p>\n'

css = FIELD_CSS + r'''
.ph figure img{border-radius:50%;aspect-ratio:1/1;object-fit:cover}
.one{margin:18px 0}.one img{width:100%;max-width:380px;display:block;border-radius:20px;border:3px solid var(--ink)}.one figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.alert{border:3px solid var(--act2);border-radius:18px;background:#fff4ef;padding:16px 18px;margin:14px 0;display:flex;gap:14px;align-items:flex-start}
.alert b{flex:none;background:var(--act2);color:#fff;border-radius:10px;padding:6px 12px;font:800 15px Rubik}.alert p{margin:0}
.walk{display:grid;grid-template-columns:1fr 1fr;gap:0;margin:16px 0;border:3px solid var(--ink);border-radius:20px;overflow:hidden;background:#fff}
.walk>div{padding:16px 18px}.walk>div+div{border-inline-start:3px dashed var(--line)}
.walk h3{font:800 18px Rubik;margin:0 0 10px;display:inline-block;background:var(--beam);border:2px solid var(--ink);border-radius:999px;padding:4px 16px}
.walk ol{margin:0;padding-inline-start:22px}.walk li{margin:7px 0;font-size:16px;line-height:1.6}
@media(max-width:700px){.walk{grid-template-columns:1fr}.walk>div+div{border-inline-start:0;border-top:3px dashed var(--line)}.alert{flex-direction:column}}
'''
short = ['למה הלוכד', 'מתי לוכד עכברים', 'מתי לוכד חולדות', 'איך מאתרים', 'איך מדבירים', 'בית קרקע', 'למה הם מגיעים', 'איפה הם מסתתרים', 'סימנים לחולדה', 'אם חולדה תקפה']
toc = [('s0', short[0]), ('field', 'נתונים מהשטח')] + [(f's{i}', short[i]) for i in range(1, 10)] + [('sp', 'איך מונעים')]
hero_html = hero('אזורי שירות', 'לוכד עכברים בנתניה', 'לוכד עכברים וחולדות', 'לוכד עכברים בנתניה', 'לכידת עכברים וחולדות בכל שכונות נתניה',
  'מבתים פרטיים בשכונות הוותיקות ועד דירות ומסעדות ליד הטיילת – אני מגיע, מאתר את המכרסם ולוכד אותו על המקום.',
  'hero.jpg', 'לכידת חולדה בחדר אמבטיה בנתניה', 350, 355, 'לכידת חולדה בחדר האמבטיה')
sch = schema('doc/לוכד-עכברים-בנתניה', 'לוכד עכברים בנתניה', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים בנתניה', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('השרון', 'לוכד עכברים בערים ליד נתניה', [('', 'כפר יונה', 'לוכד עכברים בכפר יונה'), ('', 'אבן יהודה', 'לוכד עכברים באבן יהודה'), ('', 'חדרה', 'לוכד עכברים בחדרה'), ('', 'רעננה', 'לוכד עכברים ברעננה'), ('', 'כפר סבא', 'לוכד עכברים בכפר סבא')])
title = head[0].strip().replace('24 שעות', '24/6').replace('מ-300 ₪', 'מ-400 ₪') + ' | הלוכד'
n = page('/home/claude/mc/design/c-netanya/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js='')
print('ok', n, title)
