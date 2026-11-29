from build_nc import *
SL = 'לוכד-עכברים-בבני-ברק'; U = '/doc/' + SL; DIR = 'c-bnei-brak'
X = [('אתם שאלתם אותנו - אנחנו עונים לכם!', 'אתם שאלתם – אני עונה'), ('אנחנו משתמשים בשיטות מתקדמות ויעילות ומבטיחים גם זמינות גבוהה מאוד.', 'אני משתמש בשיטות מתקדמות ויעילות, וזמין 24/6.'),
     ('ובהתאם צברנו שורה ארוכה של לקוחות מרוצים - שתמיד שמחים להמליץ עלינו', 'ובהתאם צברתי שורה ארוכה של לקוחות מרוצים, שתמיד שמחים להמליץ עליי'),
     ('הכל , ולכן', 'הכל, ולכן'), ('תיפטרו ממנה מיד, בעזרתנו.', 'תיפטרו ממנה מיד, בעזרתי.'),
     ('נחזור אליכם כדי לקחת את הכלוב ולשחרר', 'אחזור אליכם כדי לקחת את הכלוב ולשחרר'), ('אחרי שתפסנו את החולדה נשחרר אותה', 'אחרי שתפסתי את החולדה אשחרר אותה'),
     ('הניסיון מאפשר לנו למצוא', 'הניסיון מאפשר לי למצוא'), ('אנחנו נגיע אליכם מיד', 'אני אגיע אליכם מיד'), ('אנחנו לא רק מבטיחים אלא גם מקיימים', 'אני לא רק מבטיח אלא גם מקיים'),
     ('אנחנו יכולים לעזור לכם', 'אני יכול לעזור לכם'), ('\n', ' ')]
head, S, FAQ = old(SL, X)
FAQ = [(q, ' '.join(a.split())) for q, a in FAQ]
H = [t for t, _ in S]; R = [r for _, r in S]
imgs(DIR, [])
desc = head[2].replace('ושולחים אליכם לוכד חולדות', 'ואני שולח אליכם לוכד חולדות')
B = f'<h2 id="s0">{H[0]}</h2>\n' + P(R[0][0])
B += f'<h2 id="s1">{H[1]}</h2>\n' + P(R[1][0])
# שאלון: להזמין או להסתדר לבד
r2 = R[2]; pairs = [(r2[i], r2[i + 1]) for i in range(2, len(r2), 2)]
B += f'<h2 id="s2">{H[2]}</h2>\n<p>ענו על שלוש השאלות. כל תשובה מוסיפה לצד אחד של המאזניים, ובסוף תראו מה מתאים למצב שלכם:</p>\n<div class="scale" id="sc">'
for i, (call, self_) in enumerate(pairs):
    B += f'<fieldset><legend>{i + 1}</legend><label><input type="radio" name="q{i}" value="1"><span>{call}</span></label><label><input type="radio" name="q{i}" value="0"><span>{self_}</span></label></fieldset>'
B += '<p class="res" id="scr" aria-live="polite">בחרו תשובה בכל שורה</p></div>\n'
B += f'<h2 id="s3">{H[3]}</h2>\n' + P('אלה הסימנים שהכי כדאי לשים אליהם לב:') + '<div class="sg">' + ''.join(
    f'<div><b>{x[2:].split(" - ")[0]}</b><span>{x[2:].split(" - ", 1)[1]}</span></div>' for x in R[3]) + '</div>\n'
B += f'<h2 id="s4">{H[4]}</h2>\n' + rows(R[4])
B += form('צריכים לוכד בבני ברק?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים בבני ברק')
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(R[5][0]) + f'<div class="note"><b>שימו לב</b><p>{R[5][1].replace("שימו לב: ", "")}</p></div>\n'
# שלבי עבודה – שני מסלולים
r6 = R[6]; k = r6.index('חולדות:')
st = lambda L: '<ol>' + ''.join(f'<li>{re.sub(r"^שלב \d+: ", "", x)}</li>' for x in L) + '</ol>'
B += f'<h2 id="s6">{H[6]}</h2>\n<div class="tracks"><div><h3>עכברים</h3>{st(r6[:k])}</div><div><h3>חולדות</h3>{st(r6[k + 1:])}</div></div>\n'
B += f'<h2 id="s7">{H[7]}</h2>\n<div class="why">' + ''.join(f'<div><b>{x.lstrip("√ ").split(" - ")[0]}</b><p>{x.lstrip("√ ").split(" - ", 1)[1]}</p></div>' for x in R[7]) + '</div>\n'
# קטע ייחודי: מדריך לוועד הבית
B += '''<h2 id="sv">חולדות בבניין בבני ברק – מדריך קצר לוועד הבית</h2>
<p>בני ברק היא אחת הערים הצפופות בישראל. רוב התושבים גרים בבנייני מגורים משותפים, הרבה מהם ותיקים, עם חדר אשפה בקומת הקרקע, מחסנים משותפים וצנרת ישנה. משפחות גדולות, מטבחים שעובדים כל היום, ובתי כנסת, מוסדות ומאפיות ברחובות הסמוכים – כל אלה מספקים למכרסמים מזון בשפע. בבניין צפוף, חולדה שנכנסת לחדר האשפה או לבור הביוב מגיעה מהר לכמה דירות, ולכן כאן הטיפול האמיתי מתחיל בוועד הבית ולא בדירה אחת.</p>
<p>אלה חמשת הדברים שאני ממליץ לכל ועד בית בעיר לעשות, לפי הסדר:</p>
<div class="vaad">
<div><span>01</span><h3>מינוי אחראי אחד</h3><p>דייר אחד שאליו מדווחים על כל סימן – גללים, רעש או חולדה שנראתה. כך רואים מהר אם מדובר בבעיה של הבניין כולו.</p></div>
<div><span>02</span><h3>חדר האשפה</h3><p>פחים עם מכסה, פינוי קבוע, ושטיפה של הרצפה. שקית אחת שנשארת על הרצפה בלילה מספיקה כדי למשוך חולדה.</p></div>
<div><span>03</span><h3>בורות הביוב בחצר</h3><p>מכסים שלמים ואטומים. בור עם מכסה סדוק הוא הכניסה הנפוצה ביותר שאני רואה בבניינים ותיקים.</p></div>
<div><span>04</span><h3>הדיירים בקומת הקרקע</h3><p>להציע להם שסתום אל חוזר באסלה. אצלם החולדה מהביוב מופיעה ראשונה.</p></div>
<div><span>05</span><h3>טיפול משותף</h3><p>כשיש חולדה בבניין, להזמין טיפול אחד לכל הבניין – בור הביוב, חדר האשפה והמחסנים – ולא כל דייר לבד.</p></div>
</div>
<p>מפגע ברחוב, כמו פח עירוני שגולש או בור ביוב פתוח, מדווחים למוקד העירוני של עיריית בני ברק בטלפון 106.</p>
'''
B += faq(FAQ, 's8', H[8])
B += '<p>קישורים רלוונטיים: <a href="https://www.bnei-brak.muni.il/" rel="noopener" target="_blank">אתר עיריית בני ברק</a>.</p>\n'
css = BASE_NC + NOIMG_CSS + r'''
.scale{border:3px solid var(--ink);border-radius:20px;background:#fff;padding:14px;margin:16px 0}
.scale fieldset{border:0;margin:0 0 10px;padding:0;display:grid;grid-template-columns:34px 1fr 1fr;gap:8px;align-items:stretch}
.scale legend{float:right;width:34px;height:34px;border-radius:10px;background:var(--ink);color:#fff;display:grid;place-items:center;font:800 15px Rubik;margin-top:6px}
.scale label{display:flex;align-items:center;border:2px solid var(--ink);border-radius:12px;padding:10px 12px;cursor:pointer;font-size:15.5px;line-height:1.5;background:#faf7f0}
.scale label:first-of-type{border-inline-start:8px solid var(--act2)}.scale label:last-of-type{border-inline-start:8px solid #5b8a5b}
.scale input{position:absolute;opacity:0}.scale label:has(input:checked){background:var(--beam);font-weight:700}
.scale .res{margin:8px 0 0;padding:12px;border-radius:12px;background:#f3efe6;font:700 16.5px Rubik;text-align:center}
.sg{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin:14px 0}.sg>div{border:2px solid var(--ink);border-radius:14px;padding:12px;background:#fff;border-top:8px solid var(--act2)}
.sg>div:nth-child(even){border-top-color:var(--beam)}.sg b{display:block;font:800 16px Rubik;margin-bottom:6px}.sg span{font-size:14.5px;line-height:1.55}
.note{display:flex;gap:12px;align-items:flex-start;border:3px dashed var(--act2);border-radius:16px;padding:14px;margin:14px 0;background:#fff7f3}.note b{flex:none;background:var(--act2);color:#fff;border-radius:999px;padding:4px 12px;font:800 14px Rubik}.note p{margin:0}
.tracks{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:14px 0}.tracks>div{border:3px solid var(--ink);border-radius:18px;overflow:hidden;background:#fff}
.tracks h3{margin:0;padding:10px 16px;font:800 18px Rubik;background:var(--ink);color:#fff}.tracks>div+div h3{background:var(--act2)}
.tracks ol{margin:0;padding:12px 16px 12px 16px;padding-inline-start:34px}.tracks li{margin:8px 0;line-height:1.65}
.why{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 0}.why>div{border:2px solid var(--ink);border-radius:16px;padding:12px 16px;background:linear-gradient(90deg,#fff 0 85%,#fff6d6)}.why b{font:800 17px Rubik}.why p{margin:6px 0 0;font-size:15.5px;line-height:1.6}
.vaad{display:grid;gap:10px;margin:16px 0}.vaad>div{display:grid;grid-template-columns:64px 1fr;gap:2px 14px;border:3px solid var(--ink);border-radius:18px;padding:14px;background:#fff}
.vaad span{grid-row:span 2;font:900 30px Rubik;color:var(--act2);align-self:center;text-align:center}.vaad h3{margin:0;font:800 18px Rubik}.vaad p{margin:0;font-size:15.5px;line-height:1.65}
@media(max-width:900px){.sg{grid-template-columns:1fr 1fr}}@media(max-width:620px){.scale fieldset{grid-template-columns:34px 1fr}.scale label:last-of-type{grid-column:2}.tracks,.why{grid-template-columns:1fr}.sg{grid-template-columns:1fr}}
'''
js = """const sc=document.getElementById('sc'),r=document.getElementById('scr');sc.addEventListener('change',()=>{const v=[...sc.querySelectorAll('input:checked')].map(x=>+x.value);if(v.length<3){r.textContent='עניתם על '+v.length+' מתוך 3 שאלות';return}const c=v.reduce((a,b)=>a+b,0);r.textContent=c>=2?'לפי התשובות שלכם, עדיף שלוכד מקצועי יטפל בזה. ייתכן שיש בבית יותר ממכרסם אחד, ובלי לדעת איפה הוא מסתתר קשה מאוד ללכוד אותו לבד.':'לפי התשובות שלכם, אפשר לנסות ללכוד לבד: הציבו מלכודת אחת בדיוק במקום שבו ראיתם את העכבר. אם הוא לא נלכד תוך יום או יומיים, הזמינו לוכד.'});"""
toc = [('s1', 'המלצות'), ('s2', 'להזמין או לבד'), ('s3', 'סימנים בבית'), ('s4', 'איפה הם מסתתרים'), ('s6', 'שלבי העבודה'), ('sv', 'מדריך לוועד הבית'), ('s8', 'שאלות ותשובות')]
hero_html = hero_noimg('לוכד עכברים בבני ברק', 'לוכד עכברים וחולדות', 'לוכד עכברים בבני ברק', 'לכידת עכברים וחולדות בדירות, בבניינים ובמוסדות בבני ברק',
  'בבניינים צפופים, במחסנים ובעליות גג – אני מגיע, מוצא את המכרסם ולוכד אותו, ועוזר לוועד הבית לסגור את הדרך.')
sch = schema('doc/' + SL, 'לוכד עכברים בבני ברק', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים בבני ברק', U)], FAQ, '2023-06-01', 'yehuda.jpg')
extra = sib('מרכז גוש דן', 'לוכד עכברים בערים שגובלות בבני ברק', [('', 'רמת גן', 'לוכד עכברים ברמת גן'), ('', 'גבעת שמואל', 'לוכד עכברים בגבעת שמואל'), ('', 'פתח תקווה', 'לוכד עכברים בפתח תקווה'), ('', 'גבעתיים', 'לוכד עכברים בגבעתיים'), ('', 'רמת השרון', 'לוכד עכברים ברמת השרון')])
title = head[0].strip() + ' | הלוכד'
n = page(D0 + DIR + '/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js=js)
print('ok', n, title); check(D0 + DIR + '/index.html')
