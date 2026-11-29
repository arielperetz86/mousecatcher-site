from build_nc import *
SL = 'לוכד-עכברים-בהרצליה'; U = '/doc/' + SL; DIR = 'c-herzliya'
head, S, FAQ = old(SL)
H = [t for t, _ in S]; R = [r for _, r in S]
imgs(DIR, [])
desc = head[2].replace('מזמינים רק דרך הלוכד!', 'מזמינים דרך הלוכד.')
B = f'<h2 id="s0">{H[0]}</h2>\n' + P(R[0][0])
B += f'<h2 id="s1">{H[1]}</h2>\n' + rows(R[1])
B += f'<h2 id="s2">{H[2]}</h2>\n' + P(R[2][0])
# מסלול התנועה – שלבים על ציר
B += f'''<h2 id="s3">{H[3]}</h2>
<p>{R[3][0]}</p>
<ol class="trail"><li><b>מוצאים את המסלול</b><span>לפי גללים, סימני שתן ופסים כהים לאורך הקירות</span></li><li><b>מציבים מלכודות על המסלול</b><span>עם פיתיון שמושך את המכרסם פנימה</span></li><li><b>לוכדים ומפנים</b><span>ומשחררים הרחק מבתי מגורים</span></li></ol>
'''
B += f'<h2 id="s4">{H[4]}</h2>\n' + rows(R[4])
B += form('צריכים לוכד בהרצליה?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים בהרצליה')
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(L(R[5][0], 'גג רעפים'))
B += f'<h2 id="s6">{H[6]}</h2>\n' + rows(R[6])
# קטע ייחודי: בית בחתך – וילות וגגות רעפים
B += '''<h2 id="sh">וילה עם גג רעפים בהרצליה? כך חולדות ועכברים נכנסים לבית פרטי</h2>
<p>בהרצליה, ובעיקר בהרצליה פיתוח ובשכונות הצמודות לה, יש הרבה וילות ובתים פרטיים עם גגות רעפים, גינות גדולות, עצי פרי ובריכות. אלה בדיוק התנאים שמכרסמים אוהבים: מחסה חם מתחת לרעפים, צמחייה צפופה שנוגעת בקירות, ומים זמינים. בבית פרטי כזה החולדה בדרך כלל לא עולה מהביוב אלא מטפסת מבחוץ – על גדר חיה, על עץ או על צנרת – עד הגג. לחצו על כל נקודה בבית כדי לראות מה אני בודק בה:</p>
<div class="house">
<svg viewBox="0 0 640 330" role="img" aria-label="חתך של וילה עם נקודות כניסה של מכרסמים">
<path d="M60 150 L320 40 L580 150 Z" fill="#c0392b" stroke="#111" stroke-width="4"/>
<rect x="95" y="150" width="450" height="150" fill="#fbf8f1" stroke="#111" stroke-width="4"/>
<rect x="0" y="300" width="640" height="30" fill="#6fa35b"/>
<rect x="250" y="210" width="70" height="90" fill="#e9e3d6" stroke="#111" stroke-width="3"/>
<rect x="400" y="185" width="90" height="60" fill="#d8e6f3" stroke="#111" stroke-width="3"/>
<path d="M40 300 C40 230 70 200 60 160" stroke="#3d6b2e" stroke-width="14" fill="none"/>
<circle cx="60" cy="170" r="30" fill="#5b8a5b"/>
<path d="M560 300 V160" stroke="#555" stroke-width="8"/>
</svg>
<button type="button" class="hs" style="right:47%;top:18%" data-k="0">1</button>
<button type="button" class="hs" style="right:82%;top:44%" data-k="1">2</button>
<button type="button" class="hs" style="right:9%;top:52%" data-k="2">3</button>
<button type="button" class="hs" style="right:28%;top:60%" data-k="3">4</button>
<button type="button" class="hs" style="right:55%;top:80%" data-k="4">5</button>
</div>
<div class="hp" aria-live="polite">
<div data-h="0"><h3>1. מתחת לרעפים</h3><p>רעף סדוק או זז מספיק כדי שחולדה תיכנס. אני בודק גללים ושבילי תנועה בחלל שמתחת לגג, ואם יש בו פעילות מציב שם מלכודות.</p></div>
<div data-h="1" hidden><h3>2. עץ וגדר חיה צמודים לבית</h3><p>זה ה"סולם" של החולדה אל הגג. ענפים שנוגעים בגג או בקירות צריך לגזום, כך שיישאר מרווח של לפחות מטר.</p></div>
<div data-h="2" hidden><h3>3. מרזב וצנרת חיצונית</h3><p>חולדות מטפסות בקלות על צינור. מגן מתכת סביב הצינור, בגובה של כמטר מהקרקע, עוצר את הטיפוס.</p></div>
<div data-h="3" hidden><h3>4. חלון שירות ופתחי אוורור</h3><p>פתח בלי רשת הוא כניסה פתוחה. רשת מתכת דקה סוגרת אותו בלי לחסום אוויר.</p></div>
<div data-h="4" hidden><h3>5. הגינה והמחסן</h3><p>פירות שנפלו, אוכל של חיות מחמד וערימות גזם מושכים מכרסמים. במחסן כדאי להרים ציוד מהרצפה ולסגור את הדלת עד הסוף.</p></div>
</div>
<p>גם בבתי העסק – במרינה, במסעדות שליד החוף ובאזור התעשייה – אני מציב לכידה ותיבות האכלה בהתאם לסוג העסק. מפגע ציבורי מדווחים למוקד העירוני של עיריית הרצליה בטלפון 106.</p>
'''
B += f'<h2 id="s7">{H[7]}</h2>\n' + rows(R[7])
B += '<p>קישורים רלוונטיים: <a href="https://www.herzliya.muni.il/" rel="noopener" target="_blank">אתר עיריית הרצליה</a>.</p>\n'
css = BASE_NC + NOIMG_CSS + r'''
.trail{list-style:none;padding:0;margin:16px 0;display:grid;grid-template-columns:repeat(3,1fr);gap:0;counter-reset:t;position:relative}
.trail li{counter-increment:t;position:relative;padding:54px 12px 0;text-align:center}
.trail li::before{content:counter(t);position:absolute;top:0;right:50%;transform:translateX(50%);width:42px;height:42px;border-radius:50%;background:#1f6f5c;color:#fff;display:grid;place-items:center;font:900 18px Rubik;z-index:1}
.trail li::after{content:"";position:absolute;top:19px;right:50%;width:100%;border-top:4px dotted #1f6f5c}.trail li:last-child::after{display:none}
.trail b{display:block;font:800 16.5px Rubik}.trail span{display:block;font-size:15px;color:var(--mute);line-height:1.55;margin-top:4px}
.house{position:relative;border:3px solid var(--ink);border-radius:20px;background:#eaf3fb;margin:16px 0 0;overflow:hidden}.house svg{display:block;width:100%;height:auto}
.hs{position:absolute;width:40px;height:40px;margin:-20px -20px 0 0;border-radius:50%;border:3px solid var(--ink);background:var(--beam);font:900 17px Rubik;cursor:pointer;box-shadow:0 0 0 6px rgba(242,183,5,.35)}
.hs[aria-pressed=true]{background:var(--ink);color:var(--beam)}
.hp>div{border:3px solid var(--ink);border-top:0;border-radius:0 0 20px 20px;background:#fff;padding:14px 18px;margin-bottom:16px}.hp h3{font:800 18px Rubik;margin:0 0 6px}.hp p{margin:0;line-height:1.7}
@media(max-width:600px){.trail{grid-template-columns:1fr}.trail li{padding:0 56px 16px 0;text-align:right}.trail li::before{right:0;transform:none}.trail li::after{top:44px;right:20px;width:0;height:calc(100% - 44px);border-top:0;border-right:4px dotted #1f6f5c}.hs{width:34px;height:34px;margin:-17px -17px 0 0;font-size:15px}}
'''
js = """const hs=document.querySelectorAll('.hs');hs.forEach(b=>b.addEventListener('click',()=>{hs.forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('.hp>div').forEach(d=>d.hidden=d.dataset.h!==b.dataset.k)}));hs[0].setAttribute('aria-pressed','true');"""
toc = [('s1', 'למה הם מגיעים'), ('s2', 'מקום המסתור'), ('s3', 'איך לוכדים'), ('s4', 'לוכד חולדות'), ('s6', 'הדברה או לכידה'), ('sh', 'וילה וגג רעפים'), ('s7', 'בחירת לוכד')]
hero_html = hero_noimg('לוכד עכברים בהרצליה', 'לוכד עכברים וחולדות', 'לוכד עכברים בהרצליה', 'לכידת עכברים וחולדות בבתים פרטיים, בדירות ובעסקים בהרצליה',
  'מווילות עם גג רעפים בהרצליה פיתוח ועד דירות ומשרדים במרכז העיר – אני מגיע, מוצא את המסלול של המכרסם ולוכד אותו.')
sch = schema('doc/' + SL, 'לוכד עכברים בהרצליה', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים בהרצליה', U)], FAQ, '2023-06-01', 'yehuda.jpg')
extra = sib('השרון', 'לוכד עכברים בערים ליד הרצליה', [('', 'רמת השרון', 'לוכד עכברים ברמת השרון'), ('', 'רעננה', 'לוכד עכברים ברעננה'), ('', 'הוד השרון', 'לוכד עכברים בהוד השרון'), ('', 'כפר סבא', 'לוכד עכברים בכפר סבא'), ('', 'תל אביב', 'לוכד עכברים בתל אביב')])
title = head[0].strip() + ' | הלוכד'
n = page(D0 + DIR + '/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js=js)
print('ok', n, title); check(D0 + DIR + '/index.html')
