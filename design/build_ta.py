import sys; sys.path.insert(0, '/home/claude/mc/design')
from build_city import *
U = '/doc/לוכד-עכברים-בתל-אביב'
head, secs, FAQ = city_old(U)

FIXT = [('תיעוד מיקומי התיבות ומעקב אחר צריכת הפיתיונות', 'תיעוד מיקומי התיבות'), ('המחירים כוללים ביקור ראשוני, התקנת אמצעי הדברה וביקורת מעקב,', 'המחירים כוללים את הביקור ואת התקנת אמצעי ההדברה,'), (' + ביקור חוזר', ''), ('אנחנו תמיד נעדיף ללכוד', 'אני תמיד אעדיף ללכוד'), ('שבהם אנחנו יכולים לבצע', 'שבהם אני יכול לבצע'), ('מעבודות שביצענו לאחרונה', 'מעבודות שביצעתי לאחרונה'),
        ('הטיפול שלנו', 'הטיפול שלי'), ('לוכד עכברים בתל אביב מזמינים רק דרכנו!', 'לוכד עכברים בתל אביב – מזמינים ישירות אליי!'), ('למה להזמין לוכד עכברים בתל אביב אצלנו?', 'למה להזמין לוכד עכברים בתל אביב אצלי?'),
        ('ואפילו בשעות הערב ובסופי שבוע.', 'ואפילו בשעות הערב.')]
def fx(x):
    for a, b in FIXT: x = x.replace(a, b)
    return x
secs = [(fx(t), [fx(r) for r in rows]) for t, rows in secs]
FAQ = [(fx(q), fx(a)) for q, a in FAQ]
S = {t: r for t, r in secs}
H = [t for t, _ in secs]
def L(x, a):
    assert a in x, a
    return x.replace(a, f'<a href="#">{a}</a>', 1)
def P(x): return f'<p>{x}</p>\n'
D = city_data('תל אביב')
desc = head[2].replace('שזמין 24 שעות ביממה', 'שזמין 24/6')

# 2. למה יש לכם עכבר
s2 = S[H[1]]
B = f'<h2 id="s1">{H[1]}</h2>\n' + P(s2[0]) + P(s2[1]) + P(s2[2])
B += f'<figure class="one"><img src="img/onsite.jpg" alt="תפיסת עכברים על המקום" width="349" height="411" loading="lazy"><figcaption>{s2[3]}</figcaption></figure>\n'
B += field_card('תל אביב', D, 'הדברה ולכידת חולדות ועכברים בתל אביב – המספרים מדברים')
# 3. מקומות מסתור
s3 = S[H[2]]
B += f'<h2 id="s2">{H[2]}</h2>\n' + P(L(s3[0], 'לזהות גללי קקי של עכבר או חולדה')) + P(L(s3[1], 'לוכד חולדות'))
# 4. למה חשוב
s4 = S[H[3]]
B += f'<h2 id="s3">{H[3]}</h2>\n' + P(s4[0]) + P(L(s4[1], 'מלכודות עכברים'))
# 5. שיטות – טבלה
s5 = S[H[4]]
cells = s5[1:]
B += f'<h2 id="s4">{H[4]}</h2>\n' + P(s5[0])
B += '<div class="tscroll"><table class="cmp"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in cells[:5]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{cell(c)}</td>' for c in cells[i:i + 5]) + '</tr>' for i in range(5, len(cells), 5)) + '</tbody></table></div>\n'
# 6. מתי לכידה על המקום
s6 = S[H[5]]
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(s6[0]) + '<ul class="elist">' + ''.join(f'<li>{L(x, "כשהחולדה לכודה באסלה") if i == 0 else x}</li>' for i, x in enumerate(map(noemo, s6[1:]))) + '</ul>\n'
# 7. איך מדביר מטפל
s7 = S[H[6]]
B += f'<h2 id="s6">{H[6]}</h2>\n' + P(L(s7[0], 'תיבות האכלה ייעודיות במקומות אסטרטגיים')) + '<ol class="steps">' + ''.join(f'<li>{noemo(x)}</li>' for x in s7[1:]) + '</ol>\n'
# 8. מתי לחזור
s8 = S[H[7]]
B += f'<h2 id="s7">{H[7]}</h2>\n' + P(s8[0]) + '<ul class="elist">' + ''.join(f'<li>{L(x, "לאסוף פגרים של מכרסמים") if "פגרים" in x else x}</li>' for x in map(noemo, s8[1:])) + '</ul>\n'
# 9. מחירים – טבלת מקרים
s9 = S[H[8]]
c9 = s9[1:]
for i in range(len(c9)):
    if 'שסתום' in c9[i] and i + 1 < len(c9) and c9[i + 1] == '600 ₪': c9[i + 1] = '1,200–1,500 ₪ + מע״מ'
B += f'<h2 id="s8">{H[8]}</h2>\n' + P(s9[0])
B += '<table class="cmp cases"><thead><tr>' + ''.join(f'<th>{c}</th>' for c in c9[:3]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{L(c, "התקנת שסתום אל חוזר") if "שסתום" in c else c}</td>' for c in c9[i:i + 3]) + '</tr>' for i in range(3, len(c9), 3)) + '</tbody></table>\n'
B += form('צריכים לוכד בתל אביב?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים בתל אביב')
# 10. בניין משותף
B += f'<h2 id="s9">{H[9]}</h2>\n' + ''.join(P(x) for x in S[H[9]])
# 11. ביובים – בביוב שמים רעל (תיקון שאריאל אישר כעיקרון)
s11 = S[H[10]]
x = s11[1].replace('והשלכת פיתיונות מורעלים אל בור הביוב, כשחשוב להקפיד שהפיתיון מצופה', 'והשלכת רעל אל בור הביוב, כשחשוב להקפיד שהרעל מצופה')
B += f'<h2 id="s10">{H[10]}</h2>\n' + P(s11[0]) + P(L(x, 'הדברת חולדות'))

# מניעה – פסקה חדשה לפי בקשת אריאל (תל אביב: לשוניות לפי סוג נכס)
B += '''<h2 id="sp">איך מונעים חולדות ועכברים בתל אביב – מה אתם התושבים יכולים לעשות</h2>
<p>בתל אביב הבעיה העיקרית היא חולדות, לא עכברים. במערכת העבודות שלי, יותר משלוש מכל ארבע קריאות בעיר הן על חולדה. הסיבה נמצאת ברחוב: צפיפות של מסעדות, בתי קפה ודוכנים, פחים ברחובות שמתמלאים עד הסוף, וביוב ישן בשכונות הוותיקות בדרום העיר, בפלורנטין, בנווה צדק, ביפו ובשכונת התקווה. בצפון, לאורך הירקון ובפארקים, יש לחולדות שטחים פתוחים ומים, ועבודות התשתית והבנייה הרבות בעיר הורסות להן מחילות ודוחפות אותן אל הבניינים הסמוכים.</p>
<p>לכן המניעה בתל אביב מתחילה בשני דברים: לסגור את הדרך מהביוב ומהחצר אל הבית, ולא להשאיר לחולדה אוכל. מה בדיוק לעשות תלוי בסוג הנכס – בחרו את שלכם:</p>
<div class="tabs" id="ptabs"><div class="tbar" role="tablist"><button type="button" role="tab" aria-selected="true">דירה בבניין ישן</button><button type="button" role="tab" aria-selected="false">קומת קרקע וחצר</button><button type="button" role="tab" aria-selected="false">מסעדה ובית עסק</button></div>
<div class="tpan" role="tabpanel"><ul>
<li><b>שסתום אל חוזר באסלה</b> – בבניינים הישנים בדרום העיר הביוב ותיק וסדוק, וחולדה עולה ממנו דרך הצנרת עד האסלה. שסתום סוגר את הדרך הזו לתמיד.</li>
<li><b>פתחים בפיר ובצנרת</b> – בדקו את הפתחים שבהם צנרת המים והביוב נכנסת לדירה, בארון הכיור ומאחורי המכונה, ואטמו אותם בצמר פלדה ומלט.</li>
<li><b>חלונות ומרפסות שירות</b> – חולדות מטפסות על צנרת חיצונית ונכנסות דרך מרפסת שירות או חלון פתוח. רשת על חלון השירות מספיקה ברוב המקרים.</li>
<li><b>חדר אשפה של הבניין</b> – בקשו מוועד הבית מכסים תקינים לפחים, ניקוי קבוע של החדר ודלת שנסגרת עד הסוף.</li>
</ul></div>
<div class="tpan" role="tabpanel" hidden><ul>
<li><b>מחילות בחצר</b> – חור בקרקע ליד קיר או מתחת לריצוף הוא מחילה של חולדה. אחרי הלכידה סותמים אותו באבנים ובמלט, אחרת תגיע חולדה חדשה.</li>
<li><b>צמחייה צמודה לבית</b> – גזמו שיחים, קיסוס ועצים שנוגעים בקיר או בגג. חולדות משתמשות בהם כגשר אל הבית.</li>
<li><b>אוכל בחוץ</b> – אל תשאירו בלילה אוכל של חתולים או כלבים, פירות שנפלו מהעצים או שקיות זבל ליד הדלת.</li>
<li><b>מכסי ביוב בחצר</b> – מכסה סדוק או שבור הוא פתח ישיר מהביוב. החלפה של מכסה עולה מעט, ומונעת הרבה.</li>
</ul></div>
<div class="tpan" role="tabpanel" hidden><ul>
<li><b>פסולת מזון</b> – הוציאו את הפסולת בסוף כל משמרת, אל תשאירו שקיות ליד הדלת האחורית, ושמרו את מכסי הפחים סגורים.</li>
<li><b>מחסן ומלאי</b> – אחסנו שקים וארגזים על משטחים, לפחות 20 ס״מ מעל הרצפה ומעט רחוק מהקיר, כדי שאפשר יהיה לראות סימנים מוקדם.</li>
<li><b>ניקוז ורצפה</b> – שמרו על רשתות תקינות בפתחי הניקוז במטבח. ניקוז פתוח מוביל ישר מהביוב אל המטבח.</li>
<li><b>תיבות האכלה קבועות</b> – במסעדה כדאי להחזיק תיבות האכלה סגורות סביב המבנה עם ביקורת קבועה, כדי לתפוס בעיה לפני שהיא מגיעה לביקורת של משרד הבריאות.</li>
</ul></div></div>
<p>כשהמקור הוא ברחוב – פחים עירוניים שגולשים, בור ביוב ציבורי פתוח או אתר בנייה ליד הבית – פנו למוקד העירוני של עיריית תל אביב-יפו בטלפון 106. ואם כבר יש חולדה בבית, קודם לוכדים אותה, ורק אחר כך סוגרים את הדרך שבה נכנסה.</p>
'''
# 12. למה להזמין
s12 = S[H[11]]
B += f'<h2 id="s11">{H[11]}</h2>\n' + P(s12[0])
B += '<figure class="one"><img src="img/review.jpg" alt="המלצה על לוכד עכברים בתל אביב" width="742" height="762" loading="lazy"><figcaption>המלצה שקיבלנו בוואטסאפ מלקוחה בפלורנטין</figcaption></figure>\n'
B += '<p>קישורים רלוונטיים: <a href="https://www.tel-aviv.gov.il/" rel="noopener" target="_blank">אתר עיריית תל-אביב-יפו</a>.</p>\n'
B += faq(FAQ, 's12', H[12])

css = FIELD_CSS + r'''
.ph figure img{border-radius:28px;aspect-ratio:4/5;object-fit:cover;object-position:center 30%;transform:rotate(2deg)}
.cmp{width:100%;border-collapse:separate;border-spacing:0;border:3px solid var(--ink);border-radius:18px;overflow:hidden;margin:14px 0;background:#fff;font-size:16px}
.cmp th,.cmp td{padding:11px 12px;border-bottom:2px solid var(--line);border-inline-start:2px solid var(--line);text-align:right;vertical-align:top}
.cmp th{background:var(--beam2);font:800 16px Rubik}.cmp tr:last-child td{border-bottom:0}.cmp td:first-child,.cmp th:first-child{border-inline-start:0;font-weight:700}
.cases td:last-child{font:900 20px Rubik;color:var(--act2);white-space:nowrap}
.elist{list-style:none;padding:0;margin:14px 0;display:grid;grid-template-columns:1fr 1fr;gap:10px}
.elist li{background:#fff;border:3px solid var(--ink);border-radius:16px;padding:12px 14px;font-size:16.5px}
.steps{list-style:none;padding:0;margin:16px 0;counter-reset:s;display:grid;gap:8px}
.steps li{counter-increment:s;position:relative;padding:12px 60px 12px 14px;background:#fff;border:2px solid var(--line);border-radius:14px;font-size:16.5px}
.steps li::before{content:counter(s);position:absolute;right:12px;top:50%;transform:translateY(-50%);width:34px;height:34px;border-radius:50%;background:var(--beam);border:3px solid var(--ink);display:grid;place-items:center;font:900 16px Rubik}
.sib a i:empty{display:none}
.tabs{border:3px solid var(--ink);border-radius:20px;overflow:hidden;margin:16px 0;background:#fff}
.tbar{display:flex;background:var(--ink)}.tbar button{flex:1;border:0;background:none;color:#fff;font:700 16px Rubik;padding:14px 8px;cursor:pointer;border-bottom:4px solid transparent}
.tbar button[aria-selected=true]{background:var(--beam);color:var(--ink);border-bottom-color:var(--act2)}
.tpan ul{list-style:none;margin:0;padding:8px 18px}.tpan li{padding:12px 0;border-bottom:2px dashed var(--line);font-size:16.5px;line-height:1.7}.tpan li:last-child{border:0}.tpan b{color:var(--act2)}
@media(max-width:600px){.tbar button{font-size:14px;padding:12px 4px}}
.one{margin:18px 0}.one img{width:100%;max-width:420px;display:block;border-radius:20px;border:3px solid var(--ink)}.one figcaption{font-size:14px;color:var(--mute);margin-top:6px}

.rate{display:inline-flex;gap:3px;vertical-align:middle}.rate i{width:12px;height:12px;border-radius:3px;background:var(--line)}.rate i.on{background:var(--act2)}.rn{font-size:12px;color:var(--mute);margin-inline-start:6px}
.tscroll{overflow-x:auto;margin:14px 0}.tscroll .cmp{margin:0;min-width:520px}
@media(max-width:700px){.elist{grid-template-columns:1fr}.cmp{font-size:14px}.cmp th,.cmp td{padding:8px}}
'''
toc = [('s1', 'למה יש עכבר בבית'), ('field', 'המספרים מדברים'), ('s4', 'שיטות לכידה'), ('s6', 'איך מדבירים'), ('s8', 'מחירים ודוגמאות'), ('s10', 'חולדות בביובים'), ('sp', 'איך מונעים'), ('s12', 'שאלות נפוצות')]
hero_html = hero('אזורי שירות', 'לוכד עכברים בתל אביב', 'לוכד עכברים וחולדות', 'לוכד עכברים בתל אביב', H[0],
  'מהצפון הישן ועד יפו – אני מגיע, מאתר איפה המכרסם מסתתר ולוכד אותו על המקום. ברוב המקרים בלי רעל, ובדרך כלל עד 30 דקות מהשיחה.',
  'hero.jpg', 'לכידת חולדה עם לוכדן בחצר', 600, 585, 'חולדה שנלכדה בחצר בניין', cta_wa='שלחו תמונה בוואטסאפ')
sch = schema('doc/לוכד-עכברים-בתל-אביב', 'לוכד עכברים בתל אביב', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים בתל אביב', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('ערים שכנות', 'לוכד עכברים בערים ליד תל אביב', [('', 'רמת גן', 'לוכד עכברים ברמת גן'), ('', 'גבעתיים', 'לוכד עכברים בגבעתיים'), ('', 'בת ים', 'לוכד עכברים בבת ים'), ('', 'חולון', 'לוכד עכברים בחולון'), ('', 'הרצליה', 'לוכד עכברים בהרצליה'), ('', 'בני ברק', 'לוכד עכברים בבני ברק')])
B = B.replace('<li>ניקוי פגרים בביקורי המעקב.</li>', '')
n = page('/home/claude/mc/design/c-tel-aviv/index.html', title=head[0].strip().replace('24 שעות החל מ-300 ₪', '24/6 החל מ-400 ₪') + ' | הלוכד', desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js=r'''(function(){var t=document.getElementById('ptabs');if(!t)return;var b=t.querySelectorAll('[role=tab]'),p=t.querySelectorAll('[role=tabpanel]');
b.forEach(function(x,i){x.addEventListener('click',function(){b.forEach(function(y,j){y.setAttribute('aria-selected',j===i)});p.forEach(function(y,j){y.hidden=j!==i})})})})();''')
print('ok', n)
