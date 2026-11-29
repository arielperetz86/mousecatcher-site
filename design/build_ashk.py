from build_nc import *
SL = 'לוכד-עכברים-באשקלון'; U = '/doc/' + SL; DIR = 'c-ashkelon'
X = [('ולא יעזור להרחיק מכרסמים .', 'ולא יעזור להרחיק מכרסמים.'), ('ביעילות .', 'ביעילות.')]
head, S, FAQ = old(SL, X, drop=('לכידת הומנית של חולדה בחצר',))
H = [t for t, _ in S]; R = [r for _, r in S]
sz = imgs(DIR, [('raal-huld.jpg', 'hero.jpg')])
desc = head[2].replace('מזמינים רק דרך הלוכד!', 'מזמינים דרך הלוכד.')
B = f'<h2 id="s0">{H[0]}</h2>\n' + P(R[0][0])
B += f'<h2 id="s1">{H[1]}</h2>\n' + P(R[1][0])
B += f'<h2 id="s2">{H[2]}</h2>\n' + P(R[2][0])
# מד דחיפות
B += '''<div class="urg"><p class="uh">מה ראיתם בבית? בחרו, ותראו כמה זה דחוף</p>
<div class="ub" role="group" aria-label="מה ראיתם"><button type="button" data-l="1">כמה גללים בודדים</button><button type="button" data-l="2">גללים בכמה מקומות</button><button type="button" data-l="2">רעשי ריצה בלילה</button><button type="button" data-l="3">כבל או צינור מכורסם</button><button type="button" data-l="3">חולדה בתוך הבית</button></div>
<div class="um"><span id="umb"></span></div><p class="ut" id="umt" aria-live="polite">בחרו את מה שראיתם</p></div>
'''
B += f'<h2 id="s3">{H[3]}</h2>\n' + P(R[3][0])
B += f'<h2 id="s4">{H[4]}</h2>\n' + P(R[4][0])
B += form('צריכים לוכד באשקלון?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים באשקלון')
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(L(R[5][0], 'מדביר חולדות'))
# קטע ייחודי: השדות שמסביב
B += '''<h2 id="sa">השדות, החולות והגן הלאומי – מאיפה מגיעים המכרסמים באשקלון</h2>
<p>אשקלון שונה מרוב הערים במרכז, כי היא מוקפת שטחים פתוחים: שדות חקלאיים במזרח ובדרום, חולות לאורך החוף, והגן הלאומי בצפון־מערב העיר. בשכונות החדשות, כמו אגמים, ברנע והשכונות שנבנו בשנים האחרונות בקצוות העיר, הבתים צמודים כמעט לשדה. לכן באשקלון אני פוגש יותר עכברי שדה וחולדות שמגיעים מבחוץ, ופחות כאלה שעולים מהביוב. הגורם שהכי משפיע על הקריאות כאן הוא מה שקורה בשטחים הפתוחים.</p>
<p>אלה שלושת הרגעים בשנה שבהם המכרסמים מהשטח נכנסים לבתים באשקלון, ומה כדאי לעשות בכל אחד מהם:</p>
<div class="edge">
<div><h3>אחרי הקציר</h3><p>כשהשדות נחרשים או נקצרים, העכברים מאבדים את המזון והמחסה ועוברים לבתים הקרובים. בבית שגובל בשדה, זה הזמן לבדוק את החצר ואת המחסן ולסגור פתחים בגדר ובקירות.</p></div>
<div><h3>הגשם הראשון</h3><p>המחילות בשדה ובחול מוצפות, והמכרסמים מחפשים מקום יבש. בדקו שאין פתחים סביב צנרת, מזגנים וחלונות שירות, ושהדלתות למחסן נסגרות עד הסוף.</p></div>
<div><h3>עבודות בנייה בשכונה</h3><p>בשכונות שעוד נבנות, החפירות הורסות מחילות ודוחפות חולדות לבתים שכבר מאוכלסים. בקשו מהקבלן ומוועד הבית להציב תיבות האכלה סביב האתר.</p></div>
</div>
<p>מפגע ציבורי, כמו פח עירוני שגולש או בור ביוב פתוח, מדווחים למוקד העירוני של עיריית אשקלון בטלפון 106.</p>
'''
B += f'<h2 id="s6">{H[6]}</h2>\n' + rows(R[6])
B += '<p>קישורים רלוונטיים: <a href="https://www.ashkelon.muni.il/" rel="noopener" target="_blank">אתר עיריית אשקלון</a>.</p>\n'
css = BASE_NC + r'''
.ph figure img{border-radius:28px;aspect-ratio:4/3;object-fit:cover;border-bottom-left-radius:120px}
.urg{border:3px solid var(--ink);border-radius:20px;padding:16px;margin:16px 0;background:#fff}
.uh{margin:0 0 10px;font:800 17px Rubik}.ub{display:flex;flex-wrap:wrap;gap:8px}
.ub button{font:700 15px Rubik;border:2px solid var(--ink);border-radius:12px;padding:9px 14px;background:#f3efe6;cursor:pointer}.ub button[aria-pressed=true]{background:var(--ink);color:#fff}
.um{height:20px;border:2px solid var(--ink);border-radius:999px;margin:14px 0 8px;overflow:hidden;background:linear-gradient(270deg,#5b8a5b 0 33%,#f2b705 33% 66%,#c0392b 66%)}
.um span{display:block;height:100%;width:0;background:transparent;border-inline-end:4px solid var(--ink);transition:width .3s}
.ut{margin:0;font:700 16px Rubik}
.edge{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:16px 0;border:3px solid var(--ink);border-radius:20px;overflow:hidden}
.edge>div{padding:16px;background:#fff;position:relative}.edge>div+div{border-inline-start:3px solid var(--ink)}
.edge>div:nth-child(1){background:#fbf3d9}.edge>div:nth-child(2){background:#e8f0f8}.edge>div:nth-child(3){background:#f6e7e2}
.edge h3{font:800 18px Rubik;margin:0 0 8px}.edge p{margin:0;font-size:15.5px;line-height:1.65}
@media(max-width:760px){.edge{grid-template-columns:1fr}.edge>div+div{border-inline-start:0;border-top:3px solid var(--ink)}}
'''
js = """const T={1:['כנראה עכבר בודד. כדאי לטפל בימים הקרובים, לפני שהוא מתרבה.','33%'],2:['כנראה יש כמה מכרסמים. כדאי להזמין לוכד בהקדם.','66%'],3:['דחוף. חולדה בבית או כרסום של כבלים ושל צנרת הם סכנה – התקשרו עכשיו.','100%']};document.querySelectorAll('.ub button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.ub button').forEach(x=>x.setAttribute('aria-pressed',x===b));const t=T[b.dataset.l];document.getElementById('umt').textContent=t[0];document.getElementById('umb').style.width=t[1]}));"""
toc = [('s1', 'מה עושים'), ('s2', 'זיהוי וסימנים'), ('s3', 'איפה מסתתרים'), ('s4', 'עכבר או חולדה'), ('s5', 'לכידה או הדברה'), ('sa', 'מאיפה הם מגיעים')]
hero_html = hero('אזורי שירות', 'לוכד עכברים באשקלון', 'לוכד עכברים וחולדות', 'לוכד עכברים באשקלון', 'לכידת עכברים וחולדות בכל שכונות אשקלון',
  'מהשכונות הוותיקות ועד הבתים החדשים שצמודים לשדות – אני מגיע, מזהה את המכרסם ולוכד אותו.',
  'hero.jpg', 'פיתיון ייעודי למכרסמים בפתח מחילה בשטח פתוח באשקלון', *sz['hero.jpg'], 'פיתיון ייעודי בפתח מחילה בשטח פתוח')
sch = schema('doc/' + SL, 'לוכד עכברים באשקלון', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים באשקלון', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('הדרום', 'לוכד עכברים ביישובים ליד אשקלון', [('', 'אשדוד', 'לוכד עכברים באשדוד'), ('', 'קריית גת', 'לוכד עכברים בקריית גת'), ('', 'קריית מלאכי', 'לוכד עכברים בקריית מלאכי'), ('', 'גן יבנה', 'לוכד עכברים בגן יבנה'), ('', 'באר שבע', 'לוכד עכברים בבאר שבע')])
title = head[0].strip() + ' | הלוכד'
n = page(D0 + DIR + '/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js=js)
print('ok', n, title); check(D0 + DIR + '/index.html')
