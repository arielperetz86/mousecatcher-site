import sys; sys.path.insert(0, '/home/claude/mc/design')
from pagekit import *
from oldkit import *
U = '/doc/חולדה-באסלה'
desc = 'מצאתם חולדה באסלה מה עושים? מזמינים לוכד חולדות דרך הלוכד! כנסו וגלו איך תופסים חולדה בשירותים ואיך אפשר להיפטר מחולדות שלא יגיעו לאסלה.'
css = YT_CSS + r'''
.ph figure img{transform:rotate(2deg);border-radius:28px;aspect-ratio:1}
/* מסלול החולדה */
.route{border:3px solid var(--ink);border-radius:26px;background:#fff;padding:18px;margin:22px 0;box-shadow:8px 8px 0 var(--beam)}
.route h3{margin:0 0 4px;font:900 23px Rubik}.route>p{margin:0 0 12px;color:var(--mute)}
.route .steps{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.route .steps button{min-height:44px;border:2px solid var(--ink);background:#fff;border-radius:999px;padding:0 14px;font:700 15.5px Rubik;cursor:pointer}
.route .steps button[aria-pressed=true]{background:var(--ink);color:var(--beam)}
.route .steps button.fix{border-color:#1f8a4c;color:#1f8a4c}.route .steps button.fix[aria-pressed=true]{background:#1f8a4c;color:#fff}
.route svg{width:100%;height:auto;display:block;background:#f4efe6;border-radius:18px}
#rr{transition:transform .8s cubic-bezier(.5,0,.3,1)}
.route .fixes{opacity:0;transition:opacity .5s}.route.st-4 .fixes{opacity:1}
.route.st-4 #rr{opacity:.25}
.route .say{margin-top:12px;background:var(--beam2);border:2px solid var(--ink);border-radius:16px;padding:12px 16px;font-size:17px;min-height:3.4em}
.route .say p{margin:0}.route .say b{font:800 18px Rubik;display:block}
/* לוח מקרים */
.cases{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;margin:18px 0}
.cases article{border:3px solid var(--ink);border-radius:18px;background:#fff;padding:14px;display:flex;flex-direction:column;gap:6px}
.cases .pin{font:800 16px Rubik}.cases .pin::before{content:"📍 "}
.cases p{margin:0;font-size:15.5px;color:var(--mute);flex:1}
.cases .pr{font:900 26px Rubik;color:var(--act2)}.cases .pr small{font:700 14px Rubik}
.cases .tg{align-self:flex-start;background:var(--sand);border-radius:999px;padding:2px 10px;font-size:13px;font-weight:700}
.fig{margin:18px 0}.fig img{width:100%;max-width:440px;display:block;border-radius:20px;border:3px solid var(--ink)}.fig figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.no{display:grid;grid-template-columns:70px 1fr;gap:14px;align-items:center;background:#fde4da;border:3px solid var(--act2);border-radius:20px;padding:14px 18px;margin:14px 0}
.no i{font-style:normal;font-size:44px;text-align:center}.no b{font:800 18px Rubik;color:var(--act2)}
@media(max-width:700px){.route{padding:12px}.route .steps button{font-size:14px;padding:0 11px}}
'''
ROUTE = '''<div class="route st-0" id="route"><h3>כך חולדה מגיעה מהביוב לאסלה – ואיך עוצרים אותה</h3><p>לחצו על כל שלב במסלול.</p>
<div class="steps"><button type="button" data-s="0" aria-pressed="true">1. בביוב</button><button type="button" data-s="1" aria-pressed="false">2. צוללת</button><button type="button" data-s="2" aria-pressed="false">3. מטפסת</button><button type="button" data-s="3" aria-pressed="false">4. יוצאת מהאסלה</button><button type="button" class="fix" data-s="4" aria-pressed="false">✔ איך עוצרים</button></div>
<svg viewBox="0 0 640 340" role="img" aria-label="שרטוט: ביוב, צינור אנכי ואסלה">
<rect x="0" y="236" width="640" height="104" fill="#d9cdb8"/><text x="40" y="330" font-size="15" text-anchor="middle" fill="#6b5e4c" font-family="Rubik">אדמה</text>
<rect x="0" y="0" width="640" height="236" fill="#f4efe6"/><text x="40" y="30" font-size="15" text-anchor="middle" fill="#6b5e4c" font-family="Rubik">הבית</text>
<rect x="40" y="270" width="560" height="44" rx="22" fill="#7d8f98" stroke="#1b2a33" stroke-width="4"/>
<path d="M60 292h520" stroke="#4f7fa0" stroke-width="10" stroke-dasharray="14 10" opacity=".6"/>
<rect x="472" y="118" width="40" height="166" fill="#7d8f98" stroke="#1b2a33" stroke-width="4"/>
<path d="M440 118h120q14 0 10 16l-12 56q-6 22-30 22h-56q-24 0-30-22l-12-56q-4-16 10-16z" fill="#fff" stroke="#1b2a33" stroke-width="4"/>
<rect x="520" y="44" width="56" height="74" rx="8" fill="#fff" stroke="#1b2a33" stroke-width="4"/>
<text x="490" y="236" font-size="15" text-anchor="middle" fill="#1b2a33" font-family="Rubik" font-weight="700">צינור אנכי</text>
<text x="200" y="262" font-size="15" text-anchor="middle" fill="#1b2a33" font-family="Rubik" font-weight="700">צינור הביוב</text>
<g class="fixes"><rect x="466" y="200" width="52" height="16" rx="4" fill="#1f8a4c"/><text x="440" y="196" font-size="14" text-anchor="end" fill="#1f8a4c" font-family="Rubik" font-weight="800">שסתום אל חוזר</text>
<g transform="translate(120 250)"><line x1="0" y1="-14" x2="0" y2="22" stroke="#1b2a33" stroke-width="3"/><rect x="-10" y="22" width="20" height="16" rx="3" fill="#1f8a4c"/></g><text x="150" y="246" font-size="14" fill="#1f8a4c" font-family="Rubik" font-weight="800">רעל בביוב</text></g>
<g id="rr" transform="translate(110 292)"><ellipse cx="0" cy="0" rx="26" ry="13" fill="#4a3f38"/><circle cx="-24" cy="-4" r="10" fill="#4a3f38"/><circle cx="-30" cy="-6" r="2.2" fill="#fff"/><path d="M24 2q22 4 34-10" stroke="#4a3f38" stroke-width="4" fill="none" stroke-linecap="round"/></g>
</svg>
<div class="say" id="rsay" aria-live="polite"><p data-s="0"><b>בביוב</b>החולדה חיה בביוב, ונכנסת לצנרת הביתית דרך צינורות פגומים.</p><p data-s="1" hidden><b>צוללת</b>חולדה שוחה ממש טוב ועוצרת את הנשימה עד 3 דקות – כך היא עוברת קטעים מלאים במים.</p><p data-s="2" hidden><b>מטפסת</b>בעזרת הציפורניים היא מטפסת במעלה הצינור האנכי.</p><p data-s="3" hidden><b>יוצאת מהאסלה</b>פתח האסלה גדול, והיא יוצאת ממנו – גם אם מורידים עליה את המים.</p><p data-s="4" hidden><b>איך עוצרים</b>בתוך הצנרת אי אפשר ללכוד חולדה – לוכדים אותה רק כשהיא יוצאת. בביוב מדבירים עם רעלים, ומתקינים שסתום אל חוזר שחוסם את הדרך למעלה.</p></div></div>'''
CASES = '''<div class="cases">
<article><span class="pin">תל אביב, רמת אביב</span><span class="tg">בית פרטי</span><p>לכידה מהירה ביום חול, ללא תוספות</p><span class="pr">450 ₪</span></article>
<article><span class="pin">פתח תקווה, קריית מטלון</span><span class="tg">פינוי פגר</span><p>פינוי פגר של חולדה מהאסלה בשעות הערב</p><span class="pr">400 ₪</span></article>
<article><span class="pin">חיפה, שכונת הדר</span><span class="tg">בית</span><p>לכידה + הדברה עם רעלים בביוב</p><span class="pr">500 ₪</span></article>
<article><span class="pin">ירושלים, שכונת גילה</span><span class="tg">חולדה שברחה לדירה</span><p>איתור החולדה ולכידה + הדברה בביוב לחולדות</p><span class="pr">550 ₪</span></article>
<article><span class="pin">נתניה, קריית השרון</span><span class="tg">מכרסם שעלה מהאסלה</span><p>לכידה + התקנת שסתום אל חוזר</p><span class="pr">1,200–1,500 ₪ <small>+ מע״מ</small></span></article>
</div>'''
NO = '<div class="no"><i>🚫</i><div><b>לא שופכים אקונומיקה על חולדה באסלה</b><br>החולדה עלולה למות ולהיתקע בצנרת – וזה נגמר בסתימה ובהצפה.</div></div>'
ids = {'לכידת חולדה באסלה - תשאירו את המשימה למקצוענים': 's0', 'האם חולדה יכולה לצאת מהאסלה שבבית?': 's1', 'איך חולדה מגיעה מהביוב לאסלה ולמה משם?': 's2',
       'מצאתי חולדה בשירותים – האם אפשר לשפוך עליה אקונומיקה?': 's3', 'לכידת חולדה שנמצאת באסלה - איך עושים את זה?': 's4',
       'כמה עולה להדביר חולדה שהגיעה מהאסלה': 's6', 'איך דואגים שלא תהיה עוד חולדה באסלה?': 's7', 'דוגמאות ללכידת חולדות באסלה שביצעתי לאורך השנים': 's8'}
body = render(U, ids, skip={'חולדה שהוצאה מהאסלה ושחרור בטבע'},
  after={'איך חולדה מגיעה מהביוב לאסלה ולמה משם?': ROUTE + '<figure class="fig"><img src="img/rat-cage.jpg" alt="חולדה שהוצאה מהאסלה" width="550" height="388" loading="lazy"><figcaption>חולדה שהוצאה מהאסלה ושחרור בטבע</figcaption></figure>\n',
         'מצאתי חולדה בשירותים – האם אפשר לשפוך עליה אקונומיקה?': NO,
         'מה האמצעים ללכידת חולדה שנכנסה לבית דרך האסלה?': '<figure class="fig"><img src="img/trap.jpg" alt="לכידת חולדה בשירותים עם מלכודת קפיץ" width="600" height="583" loading="lazy"><figcaption>לכידת חולדה בשירותים עם מלכודת קפיץ</figcaption></figure>\n',
         'איך דואגים שלא תהיה עוד חולדה באסלה?': form('חולדה באסלה עכשיו?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד לחולדה באסלה')},
  replace={'דוגמאות ללכידת חולדות באסלה שביצעתי לאורך השנים': CASES},
  linkmap={'הן מגיעות לצנרת הביתית': 1, 'ללוכד חולדות': 1, 'השסתום הזה': 1})
toc = [('s1', 'האם חולדה יוצאת מהאסלה'), ('s2', 'המסלול מהביוב לאסלה'), ('s3', 'אקונומיקה – כן או לא'), ('s4', 'איך לוכדים'), ('s6', 'כמה זה עולה'), ('s7', 'איך מונעים'), ('s8', 'מקרים ומחירים')]
hero_html = hero('לוכד חולדות', 'חולדה באסלה', 'מצב חירום בשירותים', 'חולדה באסלה', 'לכידה מהירה, טיפול בביוב וסגירת הדרך – שלא תחזור',
  'מצאתם חולדה בתוך האסלה? אל תורידו מים ואל תנסו לטפל בה לבד. סגרו את המכסה ואת דלת השירותים והתקשרו – אני מגיע, לוכד אותה ומראה לכם מאיפה היא הגיעה.',
  'toilet.jpg', 'חולדה בתוך האסלה', 550, 530, 'חולדה בתוך אסלה בבית', cta_wa='📷 שלחו תמונה מהשירותים')
sch = schema('doc/חולדה-באסלה', 'חולדה באסלה', desc, [('דף הבית', '/'), ('לוכד חולדות', '/לוכד-חולדות'), ('חולדה באסלה', '/doc/חולדה-באסלה')], [], '2023-06-01', 'toilet.jpg')
extra = sib('ממשיכים מכאן', 'עוד על חולדות מהביוב', [('🔒', 'שסתום אל חוזר', 'חוסם את הדרך מהביוב'), ('🔧', 'חולדה בצנרת', 'רעשים בתוך הקירות'), ('🏢', 'חולדה בבניין', 'כשהבעיה של כל הבניין'), ('🧪', 'הדברת חולדות', 'בביוב, בבית ובחצר')])
JS = r'''const R=document.getElementById('route'),rr=document.getElementById('rr'),say=document.getElementById('rsay');
const P=[[110,292,0],[330,292,0],[492,196,-90],[492,128,-90],[492,196,-90]];

const go=i=>{R.className='route st-'+i;const [x,y,a]=P[i];rr.style.transform='translate('+x+'px,'+y+'px) rotate('+a+'deg)';say.querySelectorAll('p').forEach(p=>p.hidden=p.dataset.s!=i);R.querySelectorAll('.steps button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.s==i))};
R.querySelectorAll('.steps button').forEach(b=>b.onclick=()=>go(+b.dataset.s));go(0);'''
n = page('/home/claude/mc/design/p-toilet/index.html', title='חולדה באסלה - לכידת חולדות בשירותים מחיר הוגן☑️ | הלוכד', desc=desc, css=css, schema_tag=sch, hero=hero_html, body=body, toc=toc, extra_sections=extra, js=JS)
print('ok', n)
