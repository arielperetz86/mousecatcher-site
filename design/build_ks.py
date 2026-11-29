from build_nc import *
SL = 'לוכד-עכברים-בכפר-סבא'; U = '/doc/' + SL; DIR = 'c-kfar-saba'
X = [('אחרי הלכידה, הלוכדים שלנו יעזרו לכם', 'אחרי הלכידה אעזור לכם'),
     ('ההעדפה שלנו היא תמיד ללכוד את החולדות, אך לא תמיד זה אפשרי. לעיתים אנחנו נצטרך', 'ההעדפה שלי היא תמיד ללכוד את החולדות, אך לא תמיד זה אפשרי. לעיתים אצטרך'),
     ('אנחנו מציבים את הפיתיונות הרעילים', 'אני מציב את הפיתיונות הרעילים'), ('איך יודעים שיש עכבר בבית ?', 'איך יודעים שיש עכבר בבית?')]
head, S, FAQ = old(SL, X)
H = [t for t, _ in S]; R = [r for _, r in S]
imgs(DIR, [])
desc = head[2].replace('מזמינים רק דרך הלוכד!', 'מזמינים דרך הלוכד.')
B = f'<h2 id="s0">{H[0]}</h2>\n' + P(R[0][0])
# מד סכנה – מחלות
r1 = R[1]
B += f'''<h2 id="s1">{H[1]}</h2>
<p>{r1[0]}</p>
<div class="dng"><div class="dr"><b>עכבר בבית</b><div class="dm"><span style="width:55%"></span></div><small>מחלות דרך גללים, שתן ומזון שנגעו בו</small></div>
<div class="dr"><b>חולדה בבית</b><div class="dm"><span style="width:80%"></span></div><small>מחלות, וגם סכנת נשיכה כשהיא מרגישה מאוימת</small></div>
<div class="dr"><b>כבל חשמל מכורסם</b><div class="dm"><span style="width:95%"></span></div><small>סכנת קצר ושריפה – לא נוגעים ומזמינים לוכד</small></div></div>
<p>{r1[1]}</p>
'''
# לכידה או רעל – מחוון לפי כמות
B += f'<h2 id="s2">{H[2]}</h2>\n' + rows(R[2])
B += '''<div class="dial"><label for="dl">כמה מכרסמים, לפי מה שראיתם?</label><input id="dl" type="range" min="1" max="3" value="1" step="1"><div class="dls"><span>אחד</span><span>כמה</span><span>הרבה, או בביוב</span></div><p id="dlt" aria-live="polite"></p></div>
'''
B += f'<h2 id="s3">{H[3]}</h2>\n' + P(R[3][0]) + '<div class="two">' + ''.join(f'<div><p>{x.lstrip("√ ")}</p></div>' for x in R[3][1:]) + '</div>\n'
B += f'<h2 id="s4">{H[4]}</h2>\n' + rows(R[4])
B += form('צריכים לוכד בכפר סבא?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים בכפר סבא')
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(R[5][0])
B += f'<h2 id="s6">{H[6]}</h2>\n' + P(L(R[6][0], 'איך יודעים שיש עכבר בבית?'))
B += f'<h2 id="s7">{H[7]}</h2>\n' + P(R[7][0])
B += f'<h2 id="s8">{H[8]}</h2>\n' + P(L(R[8][0], 'תיבות האכלה'))
# קטע ייחודי: גינה שגובלת בשטח פתוח
B += '''<h2 id="sk">בית בכפר סבא שגובל בשטח פתוח – ארבעה גבולות שכדאי לסגור</h2>
<p>כפר סבא מוקפת שטחים פתוחים, כמו שכתוב בתחילת העמוד: שדות ופרדסים במזרח העיר, הפארק העירוני הגדול בצפון, ושכונות חדשות כמו הירוקה ו־80 שנבנו בקצוות, צמוד לשטחים האלה. בשכונות הוותיקות יש הרבה בתים פרטיים וקוטג׳ים עם גינה. בבית כזה המכרסמים לא צריכים ביוב כדי להגיע – הם פשוט חוצים את הגדר מהשדה או מהפארק אל החצר, ומשם מחפשים פתח לבית. לכן כאן הכי משתלם לחשוב על הבית כמו על ארבעה גבולות, ולסגור אותם אחד אחרי השני:</p>
<div class="rings">
<div class="g1"><span>גבול 1</span><h3>הגדר</h3><p>רשת מתכת צפופה בתחתית הגדר, שנכנסת כ־20 ס״מ לתוך האדמה, עוצרת חולדות שחופרות מתחתיה.</p></div>
<div class="g2"><span>גבול 2</span><h3>הגינה</h3><p>בלי ערימות גזם, קרשים וקומפוסט פתוח ליד הבית, ובלי פירות שנפלו מהעצים. אלה המחסה והמזון של המכרסם בחצר.</p></div>
<div class="g3"><span>גבול 3</span><h3>הקירות</h3><p>צמחייה גזומה במרחק מהקירות, מגן על צינורות חיצוניים, ובדיקה של פתחים סביב מזגנים וצנרת.</p></div>
<div class="g4"><span>גבול 4</span><h3>הפתחים לבית</h3><p>רשת על חלון השירות ועל פתחי האוורור, ודלת מחסן שנסגרת עד הסוף. מכאן המכרסם נכנס פנימה.</p></div>
</div>
<p>מפגע ציבורי, כמו פח עירוני שגולש או בור ביוב פתוח, מדווחים למוקד העירוני של עיריית כפר סבא בטלפון 106.</p>
<p>קישורים רלוונטיים: <a href="https://www.kfar-saba.muni.il/" rel="noopener" target="_blank">אתר עיריית כפר סבא</a>.</p>
'''
css = BASE_NC + NOIMG_CSS + r'''
.dng{border:3px solid var(--ink);border-radius:18px;background:#fff;padding:14px 16px;margin:14px 0;display:grid;gap:12px}
.dr{display:grid;grid-template-columns:150px 1fr;gap:4px 14px;align-items:center}.dr b{font:800 16px Rubik;grid-row:span 2}
.dm{height:14px;border-radius:8px;background:#eee;border:2px solid var(--ink);overflow:hidden}.dm span{display:block;height:100%;background:linear-gradient(270deg,#f2b705,#c0392b)}
.dr small{font-size:14px;color:var(--mute)}
.dial{border:3px solid var(--ink);border-radius:18px;padding:16px;margin:14px 0;background:#f7f3ea}.dial label{font:800 17px Rubik;display:block;margin-bottom:10px}
.dial input{width:100%;accent-color:#1f6f5c}.dls{display:flex;justify-content:space-between;font:600 14px Assistant;color:var(--mute)}
.dial p{margin:12px 0 0;padding:12px;border-radius:12px;background:#fff;border:2px solid var(--ink);font:700 16px Rubik}
.two{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 0}.two>div{border:2px solid var(--ink);border-radius:16px;padding:12px 16px;background:#fff;border-top:8px solid #8e44ad}.two>div+div{border-top-color:#e67e22}.two p{margin:0;line-height:1.7}
.rings{display:grid;gap:0;margin:16px 0;border:3px solid var(--ink);border-radius:22px;overflow:hidden}
.rings>div{display:grid;grid-template-columns:90px 1fr;gap:2px 14px;padding:14px 16px;border-top:2px solid var(--ink)}.rings>div:first-child{border-top:0}
.rings span{grid-row:span 2;align-self:center;text-align:center;font:800 14px Rubik;color:#fff;border-radius:10px;padding:8px 4px}
.g1{background:#eef4ea}.g1 span{background:#3d6b2e}.g2{background:#f4f8f1}.g2 span{background:#6fa35b}.g3{background:#fbf6e8}.g3 span{background:#c98a00}.g4{background:#fbefeb}.g4 span{background:#c0392b}
.rings h3{margin:0;font:800 18px Rubik}.rings p{margin:0;font-size:15.5px;line-height:1.65}
@media(max-width:600px){.dr{grid-template-columns:1fr}.dr b{grid-row:auto}.two{grid-template-columns:1fr}}
'''
js = """const T=['עכבר אחד או שניים – לכידה. אני מאתר אותו ולוכד על המקום או במלכודת.','כמה מכרסמים – לכידה עם כמה מלכודות במסלולים שלהם, ואם צריך גם תיבות האכלה מחוץ לבית.','הרבה מכרסמים, או חולדות בביוב – זה המקרה שבו רעל בתיבות האכלה נעולות הוא הפתרון הנכון.'];const d=document.getElementById('dl'),t=document.getElementById('dlt');const f=()=>t.textContent=T[d.value-1];d.addEventListener('input',f);f();"""
toc = [('s1', 'למה בהקדם'), ('s2', 'לכידה או הדברה'), ('s3', 'איך לוכדים חולדות'), ('s4', 'סוגי מלכודות'), ('s5', 'איפה מסתתרים'), ('s7', 'מתי רעל'), ('sk', 'בית ליד שטח פתוח')]
hero_html = hero_noimg('לוכד עכברים בכפר סבא', 'לוכד עכברים וחולדות', 'לוכד עכברים בכפר סבא', 'לכידת עכברים וחולדות בבתים, בקוטג׳ים ובעסקים בכפר סבא',
  'מהשכונות הוותיקות ועד הבתים שצמודים לשדות ולפארק – אני מגיע, לוכד את המכרסם ועוזר לכם לסגור את הדרך שבה נכנס.')
sch = schema('doc/' + SL, 'לוכד עכברים בכפר סבא', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים בכפר סבא', U)], FAQ, '2023-06-01', 'yehuda.jpg')
extra = sib('השרון', 'לוכד עכברים בערים ליד כפר סבא', [('', 'רעננה', 'לוכד עכברים ברעננה'), ('', 'הוד השרון', 'לוכד עכברים בהוד השרון'), ('', 'כפר יונה', 'לוכד עכברים בכפר יונה'), ('', 'קדימה צורן', 'לוכד עכברים בקדימה צורן'), ('', 'תל מונד', 'לוכד עכברים בתל מונד')])
title = head[0].strip() + ' | הלוכד'
n = page(D0 + DIR + '/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js=js)
print('ok', n, title); check(D0 + DIR + '/index.html')
