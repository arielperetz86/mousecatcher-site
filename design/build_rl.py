from build_nc import *
SL = 'לוכד-עכברים-בראשון-לציון'; U = '/doc/' + SL; DIR = 'c-rishon'
X = [('יגיע אליכם תוך 30 דקות בלבד!', 'מגיע אליכם בדרך כלל תוך 30 דקות!'),
     ('בכל שעה ובכל יום ניתן להזמין דרכנו גם מדביר', 'אפשר להזמין דרכי 24/6 גם מדביר'),
     ('אנחנו תמיד מעדיפים ללכוד את העכברים על המקום, ונבחר לעשות זאת', 'אני תמיד מעדיף ללכוד את העכברים על המקום, ואבחר לעשות זאת'),
     ('נעשה כל שביכולתנו כדי לתפוס', 'אעשה כל שביכולתי כדי לתפוס'), ('תקבלו מאיתנו המלצות', 'תקבלו ממני המלצות'),
     ('בהקדם , גם', 'בהקדם, גם'), ('בבניין , כש', 'בבניין, כש'), ('תוך במיומנות', 'במיומנות'), ('כך הסיכוי לזה שהמפגע יחמיר', 'כך גדל הסיכוי שהמפגע יחמיר')]
head, S, FAQ = old(SL, X, drop=('סרטון לכידת', 'בשכונת ראשונים'))
H = [t for t, _ in S]; R = [r for _, r in S]
sz = imgs(DIR, [('tevot-haachala-achbarim-hatzer.jpeg', 'hero.jpg'), ('mechila-huld-hatzer.jpeg', 'hole.jpg')])
desc = head[2]
B = f'<h2 id="s0">{H[0]}</h2>\n' + rows(R[0])
B += f'<h2 id="s1">{H[1]}</h2>\n' + P(R[1][0]) + P(L(R[1][1], 'איך לדעת שיש עכבר בבית?'))
B += f'<h2 id="s2">{H[2]}</h2>\n' + rows(R[2])
B += fig('hole.jpg', 'פתח של מחילת חולדה בחצר בית בראשון לציון', *sz['hole.jpg'], 'מחילה של חולדה בחצר – מכאן היא יוצאת בלילה')
B += f'<h2 id="s3">{H[3]}</h2>\n' + rows(R[3])
# שיטות – כרטיסים עם מד הצלחה (במקום טבלה רגילה)
r4 = R[4]; i = r4.index('שיטות לכידה')
B += f'<h2 id="s4">{H[4]}</h2>\n' + rows(r4[:i])
cells = r4[i:i + 20]; meth = [cells[j:j + 4] for j in range(4, 20, 4)]
B += '<p>בטבלה הבאה סידרתי את ארבע השיטות, עם אחוזי ההצלחה ביום הראשון. הפס מראה כמה מהמקרים נפתרים כבר ביום הראשון בכל שיטה:</p>\n<div class="meter">'
for name, pro, con, pct in meth:
    top = int(re.findall(r'\d+', pct)[-1])
    B += (f'<div class="m"><h3>{name}</h3><div class="bar" role="img" aria-label="הצלחה ביום הראשון {pct}"><span style="width:{top}%"></span><b dir="ltr">{pct}</b></div>'
          f'<p><em>יתרון:</em> {pro}</p><p><em>חיסרון:</em> {con}</p></div>')
B += '</div>\n'
B += f'<h2 id="s5">{H[5]}</h2>\n' + rows(R[5])
B += form('צריכים לוכד בראשון לציון?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים בראשון לציון')
B += f'<h2 id="s6">{H[6]}</h2>\n' + P(R[6][0]) + P(L(R[6][1], 'תיבות האכלה')) + P(R[6][2])
B += f'<h2 id="s7">{H[7]}</h2>\n' + P(L(R[7][0], 'גג רעפים'))
B += '''<h2 id="sp">איך מונעים חולדות ועכברים בראשון לציון – מה אתם התושבים יכולים לעשות</h2>
<p>ראשון לציון היא עיר של ניגודים, וזה ניכר גם בקריאות שאני מקבל ממנה. במושבה הוותיקה שבמרכז העיר יש בתים פרטיים ישנים עם חצרות, עצי פרי ומחסנים, ובשכונות כמו ראשונים ונחלת יהודה יש הרבה בתי קרקע עם גינה. במערב העיר נבנו שכונות חדשות ומגדלים ליד החולות, ופרויקטים של התחדשות עירונית ובנייה חדשה מוציאים חולדות מהקרקע אל הבניינים הסמוכים, כמו שכתבתי למעלה. לכן המניעה בעיר משתנה לפי עונות השנה ולפי מה שקורה ליד הבית.</p>
<p>חילקתי את מה שכדאי לעשות לפי עונות, כי בכל עונה המכרסמים מחפשים משהו אחר:</p>
<div class="season">
<div class="w"><h3>חורף</h3><p>בגשמים הראשונים חולדות ועכברים מחפשים מחסה יבש וחם. לפני החורף אטמו מעברי צנרת, בדקו את הרעפים ואת פתחי הגג, ושימו רשת על פתחי האוורור.</p></div>
<div class="s"><h3>אביב</h3><p>זו עונת ההמלטות. בדקו את המחסן ואת החצר, פנו ערימות של קרשים, קרטונים וגרוטאות, וגזמו צמחייה שצמודה לקירות.</p></div>
<div class="u"><h3>קיץ</h3><p>בחום המכרסמים מחפשים מים. תקנו טפטופים מברזים בחצר, אל תשאירו קערות מים ואוכל של חיות מחמד בחוץ בלילה, וסגרו היטב את פחי האשפה.</p></div>
<div class="a"><h3>סתיו</h3><p>אספו פירות שנפלו מהעצים בחצר, ובדקו שמכסי בורות הביוב שלמים. אם יש עבודות בנייה ליד הבית, זה הזמן לבקש מוועד הבית להציב תיבות האכלה.</p></div>
</div>
<p>בבית קרקע או בבניין ישן כדאי לשקול שסתום אל חוזר באסלה, שמונע מחולדה לעלות מהביוב. מפגע ציבורי, כמו פחים עירוניים שגולשים או בור ביוב פתוח ברחוב, מדווחים למוקד העירוני של עיריית ראשון לציון בטלפון 106. ואם המכרסם כבר בבית, קודם לוכדים אותו, ורק אחר כך סוגרים את הדרך שבה נכנס.</p>
<p>קישורים רלוונטיים: <a href="https://www.rishonlezion.muni.il/" rel="noopener" target="_blank">אתר עיריית ראשון לציון</a>.</p>
'''
css = BASE_NC + r'''
.ph figure img{border-radius:28px 28px 120px 28px;aspect-ratio:4/5;object-fit:cover}
.meter{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0}
.meter .m{background:#fff;border:3px solid var(--ink);border-radius:18px;padding:14px 16px}
.meter h3{font:800 18px Rubik;margin:0 0 10px}.meter p{margin:6px 0 0;font-size:15.5px;line-height:1.6}.meter em{font-style:normal;font-weight:700}
.bar{position:relative;height:30px;border:2px solid var(--ink);border-radius:999px;background:#f3efe6;overflow:hidden}
.bar span{position:absolute;inset-block:0;inset-inline-start:0;background:var(--beam)}.bar b{position:relative;display:block;text-align:center;font:800 15px/26px Rubik}
.season{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:16px 0}
.season>div{border:3px solid var(--ink);border-radius:18px;padding:14px;background:#fff;border-top-width:12px}
.season .w{border-top-color:#5b7fa8}.season .s{border-top-color:#6fa35b}.season .u{border-top-color:var(--beam)}.season .a{border-top-color:var(--act2)}
.season h3{font:800 18px Rubik;margin:0 0 6px}.season p{margin:0;font-size:15.5px;line-height:1.65}
@media(max-width:900px){.season{grid-template-columns:1fr 1fr}}@media(max-width:600px){.meter,.season{grid-template-columns:1fr}}
'''
toc = [('s1', 'למה הם מגיעים'), ('s2', 'מתי להזמין'), ('s4', 'שיטות לכידה'), ('s5', 'לכידה או מלכודות'), ('s6', 'חולדות בבניין'), ('s7', 'גג רעפים'), ('sp', 'איך מונעים')]
hero_html = hero('אזורי שירות', 'לוכד עכברים בראשון לציון', 'לוכד עכברים וחולדות', 'לוכד עכברים בראשון לציון', 'לכידת עכברים וחולדות מהמושבה הוותיקה ועד מערב העיר',
  'בבתים עם חצר, בבניינים ובגגות רעפים – אני מגיע, מוצא מאיפה המכרסם נכנס ולוכד אותו, ומשאיר לכם תוכנית כדי שלא יחזור.',
  'hero.jpg', 'תיבת האכלה למכרסמים בחצר בית בראשון לציון', *sz['hero.jpg'], 'תיבת האכלה סגורה בחצר – רק מכרסמים יכולים להיכנס')
sch = schema('doc/' + SL, 'לוכד עכברים בראשון לציון', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים בראשון לציון', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('השפלה', 'לוכד עכברים בערים ליד ראשון לציון', [('', 'נס ציונה', 'לוכד עכברים בנס ציונה'), ('', 'רחובות', 'לוכד עכברים ברחובות'), ('', 'חולון', 'לוכד עכברים בחולון'), ('', 'בת ים', 'לוכד עכברים בבת ים'), ('', 'באר יעקב', 'לוכד עכברים בבאר יעקב')])
title = head[0].strip() + ' | הלוכד'
n = page(D0 + DIR + '/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js='')
print('ok', n, title); check(D0 + DIR + '/index.html')
