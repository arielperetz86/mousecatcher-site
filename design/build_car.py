import sys; sys.path.insert(0, '/home/claude/mc/design')
from pagekit import *
from oldkit import *
U = '/doc/חולדה-ברכב'
S = dict(sections(U))
desc = 'לכידת חולדה ברכב מזמינים רק דרך הלוכד! אנו מציעים לכם לכידת חולדות באוטו במגוון שיטות יעילות ובמחיר זול ומשתלם. כנסו וגלו איך לוכדים חולדה שנכנסה לרכב.'
css = YT_CSS + r'''
.ph figure img{border-radius:50%;aspect-ratio:1;object-fit:cover}
/* הרכב */
.car{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.9fr);gap:18px;align-items:center;border:3px solid var(--ink);border-radius:26px;background:#1b2a33;color:#fff;padding:20px;margin:22px 0}
.car h3{margin:0 0 6px;font:900 23px Rubik;color:var(--beam)}.car .hint{color:#c9d4da;margin:0 0 12px}
.car svg{width:100%;height:auto;display:block}
.car .hs{cursor:pointer}.car .hs circle.r{fill:var(--beam);stroke:#1b2a33;stroke-width:3}
.car .hs circle.p{fill:none;stroke:var(--beam);stroke-width:3;animation:pul 1.6s infinite;transform-box:fill-box;transform-origin:center}
.car .hs.on circle.r{fill:var(--act2)}.car .hs text{font:900 15px Rubik;fill:#1b2a33;pointer-events:none}
@keyframes pul{from{transform:scale(1);opacity:1}to{transform:scale(2.2);opacity:0}}
.car .card{background:#fff;color:var(--ink);border-radius:18px;padding:16px;min-height:150px}
.car .card b{display:block;font:800 20px Rubik;margin-bottom:6px}
.car .list{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.car .list button{border:2px solid var(--beam);background:transparent;color:#fff;border-radius:999px;padding:6px 12px;font:700 14.5px Rubik;cursor:pointer}
.car .list button[aria-pressed=true]{background:var(--beam);color:var(--ink)}
/* שתי דרכים */
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}
.two div{border:3px solid var(--ink);border-radius:20px;background:#fff;padding:16px;position:relative}
.two div i{font-style:normal;font-size:34px;display:block}.two b{font:800 18px Rubik}
.two div::after{content:"✓";position:absolute;top:12px;left:14px;width:30px;height:30px;border-radius:50%;background:#1f8a4c;color:#fff;display:grid;place-items:center;font-weight:900}
.smell{display:grid;grid-template-columns:64px 1fr;gap:14px;align-items:center;border:3px dashed var(--act2);border-radius:20px;padding:14px 18px;margin:16px 0;background:#fff}
.smell i{font-style:normal;font-size:42px;text-align:center}.smell b{font:800 18px Rubik;color:var(--act2)}
@media(max-width:700px){.car,.two{grid-template-columns:minmax(0,1fr)}.car{padding:14px}}
'''
SPOTS = [('engine', 'מנוע', 'דרך המנוע', 'החולדה יכולה להיכנס לרכב דרך תא המנוע, גם כשכל הדלתות סגורות.', 520, 150),
         ('wires', 'כבלים', 'חוטי חשמל וכבלים', 'מבחינת החולדה חוטי חשמל, כבלים וציפויים הם אוכל – ולכן היא מכרסמת אותם.', 470, 95),
         ('seats', 'מושבים', 'גומי ועור', 'בתא הנוסעים היא מוצאת חום, שקט יחסי, וחלקי גומי ועור לכרסם.', 300, 150),
         ('door', 'דלת', 'שנייה של דלת פתוחה', 'מספיקה שנייה אחת שבה הדלת פתוחה כדי שהחולדה תיכנס פנימה.', 300, 238),
         ('trap', 'מלכודת', 'מלכודת על מסלול ההליכה', 'כך אני לוכד: מלכודת עם פיתיון אטרקטיבי במיוחד על מסלול ההליכה שלה – טעים יותר מהכבלים.', 150, 150)]
hs = ''.join(f'<g class="hs" data-k="{k}" tabindex="0" role="button" aria-label="{t}"><circle class="p" cx="{x}" cy="{y}" r="16"/><circle class="r" cx="{x}" cy="{y}" r="16"/><text x="{x}" y="{y+5}" text-anchor="middle">{i+1}</text></g>' for i, (k, n, t, d, x, y) in enumerate(SPOTS))
CAR = f'''<div class="car" id="s1"><div><h3>איפה חולדה מתחבאת ברכב?</h3><p class="hint">לחצו על הנקודות בשרטוט.</p>
<svg viewBox="0 0 640 300" role="img" aria-label="שרטוט רכב מלמעלה">
<rect x="60" y="40" width="540" height="220" rx="90" fill="#e8eef1" stroke="#fff" stroke-width="5"/>
<rect x="420" y="62" width="150" height="176" rx="60" fill="#c7d3d9"/><text x="495" y="225" text-anchor="middle" font-family="Rubik" font-size="13" fill="#1b2a33">תא מנוע</text>
<path d="M420 70v160M210 70v160" stroke="#1b2a33" stroke-width="4"/>
<rect x="240" y="90" width="60" height="50" rx="10" fill="#9fb3bd"/><rect x="240" y="160" width="60" height="50" rx="10" fill="#9fb3bd"/><rect x="330" y="90" width="60" height="50" rx="10" fill="#9fb3bd"/><rect x="330" y="160" width="60" height="50" rx="10" fill="#9fb3bd"/>
<path d="M440 95q30 20 60 0t60 0" stroke="#e8a33c" stroke-width="4" fill="none"/>
<text x="135" y="225" text-anchor="middle" font-family="Rubik" font-size="13" fill="#1b2a33">תא מטען</text>
{hs}</svg>
<div class="list">{''.join(f'<button type="button" data-k="{k}" aria-pressed="false">{i+1}. {n}</button>' for i, (k, n, t, d, x, y) in enumerate(SPOTS))}</div></div>
<div class="card" id="cc" aria-live="polite">{''.join(f'<div data-k="{k}"{"" if i==0 else " hidden"}><b>{t}</b>{d}</div>' for i, (k, n, t, d, x, y) in enumerate(SPOTS))}</div></div>'''
r = S['איך לוכדים חולדה שנמצאת בתוך הרכב?']
TWO = f'''<p>{r[0][1]}</p>
<div class="two"><div><i>🪤</i><b>הצבת מלכודות בתוך הרכב עצמו</b></div><div><i>🔦</i><b>גילוי המחבוא של החולדה ולכידה שלה בצורה מקצועית</b></div></div>
<p>{r[3][1]}</p>
{yt('i0zIoYwYqkw', 'סרטון איך לוכדים חולדה שנכנסה לרכב')}'''
SMELL = '<div class="smell"><i>👃</i><div><b>למה לא רעל ברכב?</b><br>חולדה מתה ברכב קשה מאוד למצוא, והריח נשאר הרבה זמן.</div></div>'
ids = {'לכידת חולדה ברכב – איך עושים את זה נכון?': 's0', 'איך חולדה מגיעה לרכב ומה לעשות?': 's2', 'איך לוכדים חולדה שנמצאת בתוך הרכב?': 's3', 'למה לא מומלץ להדביר חולדות באוטו?': 's4'}
body = render(U, ids, skip={'חולדה ענקית ברכב'},
  after={'לכידת חולדה ברכב – איך עושים את זה נכון?': CAR,
         'איך חולדה מגיעה לרכב ומה לעשות?': form('יש חולדה ברכב?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד לחולדה ברכב'),
         'למה לא מומלץ להדביר חולדות באוטו?': SMELL},
  replace={'איך לוכדים חולדה שנמצאת בתוך הרכב?': TWO},
  linkmap={'לקרוא ללוכד חולדות מנוסה': 1, 'מדביר חולדות עם ניסיון': 1})
toc = [('s1', 'איפה היא מתחבאת'), ('s2', 'איך היא מגיעה לרכב'), ('s3', 'איך לוכדים'), ('s4', 'למה לא רעל')]
hero_html = hero('לוכד חולדות', 'חולדה ברכב', 'לכידה ברכב', 'חולדה ברכב', 'לוכדים את החולדה בתוך הרכב – בלי רעל ובלי ריח',
  'שמעתם רחש מתחת למכסה המנוע, מצאתם כבלים מכורסמים או ראיתם חולדה בתא הנוסעים? אני מגיע אליכם, מאתר את המחבוא שלה ברכב ולוכד אותה.',
  'car.jpg', 'חולדה ענקית ברכב', 500, 494, 'חולדה ענקית ברכב', cta_wa='📷 שלחו תמונה מהרכב')
sch = schema('doc/חולדה-ברכב', 'חולדה ברכב', desc, [('דף הבית', '/'), ('לוכד חולדות', '/לוכד-חולדות'), ('חולדה ברכב', '/doc/חולדה-ברכב')], [], '2023-06-01', 'car.jpg')
extra = sib('ממשיכים מכאן', 'עוד מקומות שחולדות מגיעות אליהם', [('🚽', 'חולדה באסלה', 'מה עושים ברגע הראשון'), ('🏠', 'חולדה בתקרה', 'רעשים מעל הראש'), ('🌳', 'חולדות בחצר', 'מחילות וצמחייה'), ('🛡️', 'הרחקת חולדות', 'שלא יחזרו')])
JS = YT_JS + r'''
const cc=document.getElementById('cc'),car=document.querySelector('.car');
const sh=k=>{cc.querySelectorAll('[data-k]').forEach(x=>x.hidden=x.dataset.k!==k);car.querySelectorAll('svg [data-k],.list [data-k]').forEach(e=>{const on=e.dataset.k===k;e.classList.toggle('on',on);if(e.tagName==='BUTTON')e.setAttribute('aria-pressed',on)})};
car.querySelectorAll('svg [data-k],.list [data-k]').forEach(e=>{e.onclick=()=>sh(e.dataset.k);e.onkeydown=v=>{if(v.key==='Enter'||v.key===' '){v.preventDefault();sh(e.dataset.k)}}});sh('engine');'''
n = page('/home/claude/mc/design/p-car/index.html', title='חולדה ברכב - לכידת חולדות באוטו בשיטות יעילות✔️ | הלוכד', desc=desc, css=css, schema_tag=sch, hero=hero_html, body=body, toc=toc, extra_sections=extra, js=JS)
print('ok', n)
