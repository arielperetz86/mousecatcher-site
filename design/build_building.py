import sys; sys.path.insert(0, '/home/claude/mc/design')
from pagekit import *
from oldkit import *
U = '/doc/חולדות-בבניין'
desc = 'יש לכם חולדות בבניין? אנו מציעים לכם הדברת עכברים וחולדות בבניין מגורים משותף כולל ביצוע טיפול במכת חולדות באמצעות רעלים בביוב ותיבות האכלה.'
css = r'''
.ph figure img{border-radius:28px 28px 50% 50%;aspect-ratio:4/5;object-fit:cover}
/* חתך הבניין */
.bld{border:3px solid var(--ink);border-radius:26px;background:#fff;padding:18px;margin:22px 0;box-shadow:-8px 8px 0 var(--beam)}
.bld h3{margin:0 0 4px;font:900 23px Rubik}.bld>p{margin:0 0 12px;color:var(--mute)}
.bld .rt{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:12px}
.bld .rt button{min-height:44px;border:3px solid var(--ink);background:#fff;border-radius:14px;padding:0 14px;font:800 15.5px Rubik;cursor:pointer}
.bld .rt button[aria-pressed=true]{background:var(--act2);border-color:var(--act2);color:#fff}
.bld svg{width:100%;height:auto;display:block}
.bld .path{fill:none;stroke:var(--act2);stroke-width:6;stroke-linecap:round;stroke-dasharray:12 12;opacity:0;transition:opacity .4s}
.bld .path.on{opacity:1;animation:dash 1.2s linear infinite}
@keyframes dash{to{stroke-dashoffset:-48}}
.bld .say{margin-top:10px;border-inline-start:6px solid var(--act2);padding:6px 14px;font-size:17px;min-height:2.8em}
/* שלוש שיטות */
.meth{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:16px 0}
.meth div{border:3px solid var(--ink);border-radius:20px;background:#fff;padding:16px;position:relative}
.meth div:nth-child(2){background:#fff4ec}.meth div:nth-child(3){background:#eaf6ee}
.meth i{font-style:normal;font-size:36px;display:block}.meth b{font:800 18px Rubik;display:block;margin:4px 0}
.meth small{display:inline-block;border-radius:999px;padding:2px 10px;font-weight:800;font-size:13px;background:var(--sand)}
/* מחשבון גורמים */
.fac{border:3px solid var(--ink);border-radius:22px;background:var(--beam2);padding:18px;margin:18px 0}
.fac h3{margin:0 0 10px;font:900 21px Rubik}
.fac label{display:block;font-weight:800;margin:12px 0 4px}
.fac input[type=range]{width:100%;accent-color:var(--act2)}
.fac .sc{display:flex;justify-content:space-between;font-size:13.5px;color:var(--mute)}
.fac .out{margin-top:14px;background:#fff;border:3px solid var(--ink);border-radius:16px;padding:12px 16px;font-size:17px}
.fac .out b{font:900 26px Rubik;color:var(--act2)}
.fig{margin:18px 0}.fig img{width:100%;max-width:420px;display:block;border-radius:20px;border:3px solid var(--ink)}.fig figcaption{font-size:14px;color:var(--mute);margin-top:6px}
@media(max-width:700px){.meth{grid-template-columns:minmax(0,1fr)}.bld{padding:12px}}
'''
BLD = '''<div class="bld" id="s3x"><h3>מאיפה החולדה נכנסת לבניין?</h3><p>בחרו דרך, וראו את המסלול שלה.</p>
<div class="rt"><button type="button" data-r="sewer" aria-pressed="true">🕳️ צנרת הביוב</button><button type="button" data-r="gutter" aria-pressed="false">🌧️ טיפוס על מרזבים</button><button type="button" data-r="garden" aria-pressed="false">🌿 דרך הגינה</button></div>
<svg viewBox="0 0 640 380" role="img" aria-label="חתך של בניין מגורים עם דרכי הכניסה של חולדות">
<rect x="0" y="300" width="640" height="80" fill="#d9cdb8"/>
<rect x="190" y="40" width="300" height="260" fill="#f4efe6" stroke="#1b2a33" stroke-width="4"/>
<path d="M190 105h300M190 170h300M190 235h300" stroke="#1b2a33" stroke-width="3"/>
<g fill="#bcd3df" stroke="#1b2a33" stroke-width="2"><rect x="215" y="58" width="44" height="32"/><rect x="420" y="58" width="44" height="32"/><rect x="215" y="123" width="44" height="32"/><rect x="420" y="123" width="44" height="32"/><rect x="215" y="188" width="44" height="32"/><rect x="420" y="188" width="44" height="32"/></g>
<rect x="318" y="250" width="44" height="50" fill="#8a6a4a" stroke="#1b2a33" stroke-width="3"/>
<rect x="500" y="40" width="10" height="262" fill="#7d8f98" stroke="#1b2a33" stroke-width="2"/>
<rect x="380" y="300" width="18" height="60" fill="#7d8f98"/><rect x="60" y="342" width="560" height="22" rx="11" fill="#7d8f98" stroke="#1b2a33" stroke-width="3"/>
<g fill="#5c8a4a"><ellipse cx="90" cy="290" rx="60" ry="22"/><ellipse cx="140" cy="280" rx="34" ry="26"/></g>
<text x="80" y="335" font-family="Rubik" font-size="13" fill="#1b2a33">ביוב</text><text x="525" y="60" font-family="Rubik" font-size="13" fill="#1b2a33">מרזב</text><text x="70" y="260" font-family="Rubik" font-size="13" fill="#1b2a33">גינה</text>
<path class="path on" data-r="sewer" d="M80 353H389V250"/>
<path class="path" data-r="gutter" d="M560 300H505V180H462"/>
<path class="path" data-r="garden" d="M60 300Q120 300 160 296T318 280"/>
</svg>
<div class="say" id="bsay" aria-live="polite"><span data-r="sewer">צנרת הביוב – הדרך האפשרית ביותר. החולדה עולה מהביוב לצנרת של הבניין.</span><span data-r="gutter" hidden>טיפוס על מרזבים – חולדות מטפסות במרזב ומגיעות לחלונות ולמרפסות.</span><span data-r="garden" hidden>דרך הגינה – מהצמחייה בחצר הבניין ישר אל הכניסה.</span></div></div>'''
METH = '''<div class="meth">
<div><i>🪤</i><b>לכידה והרחקה</b><small>השיטה הראשונה</small></div>
<div><i>🧪</i><b>פיתיונות מורעלים</b><small>רק אם אין ברירה</small></div>
<div><i>🧱</i><b>חסימת דרכי הגישה</b><small>תמיד רצויה, כצעד מונע</small></div>
</div>'''
FAC = '''<div class="fac" id="fac"><h3>מה משפיע על המחיר אצלכם?</h3>
<label for="f1">חומרת הבעיה</label><input id="f1" type="range" min="0" max="2" value="0"><div class="sc"><span>חולדה אחת</span><span>כמה חולדות</span><span>מכה בבניין</span></div>
<label for="f2">מורכבות הלכידה</label><input id="f2" type="range" min="0" max="2" value="0"><div class="sc"><span>משרד או דירה</span><span>מקלט או מחסן</span><span>חדר אשפה</span></div>
<label for="f3">מספר ביקורים</label><input id="f3" type="range" min="0" max="2" value="0"><div class="sc"><span>ביקור אחד</span><span>שניים</span><span>שלושה ומעלה</span></div>
<div class="out" id="fout" aria-live="polite">טווח משוער: <b id="fon">400–450 ₪</b><br><small>המחירים נעים בין 400 ל-600 ₪, לפי חומרת הבעיה, מורכבות העבודה ומספר הביקורים.</small></div></div>'''
ids = {'חולדה בבניין המגורים – איך היא מגיעה לשם ומה אפשר לעשות': 's0', 'למה מתחילה מכת חולדות בבניין?': 's1', 'יש לכם חולדה בבניין? מה הבעיות שחולדות יכולות לגרום': 's2',
       'הדברת חולדות בבניין ואיך החולדות נכנסות אליו': 's3', 'איך מטפלים כאשר מוצאים חולדה בבניין': 's4', 'כמה עולה להדביר חולדות בבניין משותף?': 's5'}
body = render(U, ids, skip={'תפיסת חולדות בבניין מגורים'},
  after={'למה מתחילה מכת חולדות בבניין?': '<figure class="fig"><img src="img/glue.jpg" alt="חולדות בבניין במלכודת דבק" width="350" height="262" loading="lazy"><figcaption>תפיסת חולדות בבניין מגורים</figcaption></figure>\n',
         'הדברת חולדות בבניין ואיך החולדות נכנסות אליו': BLD,
         'איך מטפלים כאשר מוצאים חולדה בבניין': METH + form('חולדות בבניין שלכם?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת הדברת חולדות בבניין'),
         'כמה עולה להדביר חולדות בבניין משותף?': FAC},
  linkmap={'הדברה נגד חולדות': 1, 'לכידת חולדות': 1, 'הרחקת חולדות': 1})
toc = [('s1', 'למה מתחילה מכת חולדות'), ('s2', 'הבעיות שחולדות גורמות'), ('s3', 'איך הן נכנסות לבניין'), ('s4', 'איך מטפלים'), ('s5', 'כמה זה עולה')]
hero_html = hero('לוכד חולדות', 'חולדה בבניין', 'בניין משותף', 'חולדה בבניין', 'מאתרים את דרך הכניסה, מטפלים בחולדות וסוגרים את הבניין בפניהן',
  'ראיתם חולדה בחדר המדרגות, במקלט או ליד חדר האשפה? חולדה בבניין היא בעיה של כל הדיירים. אני מגיע, מוצא מאיפה היא נכנסת ומטפל בבניין כולו – לא רק בדירה אחת.',
  'stairs.jpg', 'חולדה ענקית בבניין', 605, 561, 'חולדה בכניסה לבניין', cta_wa='📷 שלחו תמונה מהבניין')
sch = schema('doc/חולדות-בבניין', 'חולדה בבניין', desc, [('דף הבית', '/'), ('לוכד חולדות', '/לוכד-חולדות'), ('חולדה בבניין', '/doc/חולדות-בבניין')], [], '2023-06-01', 'stairs.jpg')
extra = sib('ממשיכים מכאן', 'עוד לוועד הבית', [('🔒', 'שסתום אל חוזר', 'חוסם חולדות מהביוב'), ('🗑️', 'חולדות בחדר אשפה', 'הטיפול המורכב ביותר'), ('🚗', 'חולדה ברכב', 'בחניון של הבניין'), ('📅', 'ניטור קבוע', 'לבניינים ולעסקים')])
JS = r'''const B=document.querySelector('.bld'),bs=document.getElementById('bsay');

const go=r=>{B.querySelectorAll('[data-r]').forEach(e=>{const on=e.dataset.r===r;if(e.tagName==='BUTTON')e.setAttribute('aria-pressed',on);else if(e.tagName==='SPAN')e.hidden=!on;else e.classList.toggle('on',on)})};
B.querySelectorAll('button[data-r]').forEach(b=>b.onclick=()=>go(b.dataset.r));go('sewer');
const f=[f1,f2,f3],fo=document.getElementById('fout');
const calc=()=>{const s=f.reduce((t,x)=>t+(+x.value),0);const lo=400+Math.round(s*150/6/10)*10,hi=lo+50;fon.textContent=lo+'–'+hi+' ₪'};
f.forEach(x=>x.oninput=calc);calc();'''
for _a, _b in [('בטווח שבין 300 ₪ לבין 500 ₪','בטווח שבין 400 ₪ לבין 600 ₪')]: body = body.replace(_a, _b)
n = page('/home/claude/mc/design/p-building/index.html', title='חולדה בבניין? הדברת עכברים וחולדות בבניין משותף☑️ | הלוכד', desc=desc, css=css, schema_tag=sch, hero=hero_html, body=body, toc=toc, extra_sections=extra, js=JS)
print('ok', n)
