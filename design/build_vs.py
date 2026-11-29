import sys; sys.path.insert(0, '/home/claude/mc/design')
from pagekit import *

FAQ = [
 ('מהו הגודל של עכבר בוגר?', 'עכברים הם בעלי חיים קטנים מאוד – האורך שלהם הוא בין 3 סנטימטר ל-10 סנטימטר.'),
 ('לאיזה גודל יכולה להגיע חולדה?', 'חולדות מגיעות לאורך של עד 40 סנטימטר.'),
 ('איך אפשר להבחין בין חולדה צעירה לבין עכבר?', 'בעיקר לפי כפות הרגליים – אלה של העכברים קטנות ואלה של החולדות, כולל הצעירות, גדולות יותר. הבדל נוסף הוא בצבע – בדרך כלל החולדות כהות והעכברים אפרפרים.'),
 ('מה ההבדל בין גללים של עכבר לגללים של חולדה?', 'גללים של עכבר הם בגודל של גרגרי אורז ואילו גללי חולדה הם בגודל של חרצני זיתים. בנוסף אלה של העכברים מגיעים במקבצים ולפעמים יש להם קצוות משוננים.'),
]
desc = 'מה ההבדל בין עכבר לחולדה והאם יש הבדל בין לכידת עכבר ללכידת חולדה? כנסו וגלו מה ההבדל בין עכברוש לעכבר ואיך להיפטר מהם בבית או בעסק.'

FEAT = [
 ('size', '📏', 'גודל', 'גוף קטן – 3–10 ס״מ.', 'גוף עבה יותר – 16–40 ס״מ.'),
 ('tail', '〰️', 'זנב', 'זנב גדול ביחס לגוף.', 'זנב עבה יותר וללא שערות.'),
 ('head', '👂', 'אוזניים', 'אוזניים גדולות ביחס לגוף.', 'אוזניים קטנות יותר ביחס לגוף.'),
 ('feet', '🐾', 'כפות רגליים', 'קטנות ביחס לגוף.', 'גדולות יותר – גם אצל חולדה צעירה.'),
 ('color', '🎨', 'צבע', 'אפור או חום, בטן בהירה.', 'לרוב כהה יותר.'),
 ('drop', '💩', 'גללים', 'קטנים, בגודל גרגר אורז, 3–6 מ״מ.', 'בגודל חרצן זית, 12–18 מ״מ.'),
 ('home', '🏠', 'איפה חי', 'מחילות באדמה או בקירות, מאחורי המקרר ורהיטים.', 'מתחפרת באדמה, בביוב או מחוץ לבית, מטפסת עד עליית הגג.'),
]
css = r'''
.ph figure img{transform:rotate(-2deg);border-radius:50%;aspect-ratio:1;object-fit:cover}
/* השוואה לפי תכונה */
.vs{border:3px solid var(--ink);border-radius:24px;background:#fff;padding:18px;margin:20px 0;box-shadow:6px 6px 0 var(--ink)}
.vs-tabs{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}
.vs-tabs button{border:2px solid var(--ink);background:#fff;border-radius:999px;padding:8px 14px;font:700 16px Rubik;cursor:pointer}
.vs-tabs button[aria-selected=true]{background:var(--ink);color:#fff}
.vs-cols{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.vs-col{border:3px solid var(--line);border-radius:18px;padding:14px;text-align:center}
.vs-col.r{border-color:var(--act2)}
.vs-col h3{margin:4px 0 8px;font:900 22px Rubik}
.vs-col p{margin:0;font-size:17px;min-height:3em}
.vs-col svg{width:100%;height:120px;display:block;margin:0 auto 6px}
.vs-col .bar{height:14px;border-radius:7px;background:var(--beam);margin:10px auto 0;transition:width .5s}
.vs-col.r .bar{background:var(--act2)}
/* חידון */
.quiz{border:3px dashed var(--ink);border-radius:24px;padding:20px;margin:22px 0;background:var(--beam2)}
.quiz h3{margin:0 0 6px;font:900 24px Rubik}
.q{margin:14px 0}.q b{display:block;font:800 18px Rubik;margin-bottom:8px}
.q label{display:inline-flex;align-items:center;gap:6px;border:2px solid var(--ink);background:#fff;border-radius:12px;padding:8px 14px;margin:0 0 6px 8px;cursor:pointer;font-weight:700}
.q input{accent-color:var(--ink)}
.q label:has(input:checked){background:var(--ink);color:#fff}
.wa-in{display:inline-flex;margin-top:10px;font-size:16px}.qres{display:none;border:3px solid var(--ink);border-radius:18px;background:#fff;padding:14px 18px;font-size:18px;margin-top:10px}
.qres.on{display:block}.qres b{font:900 22px Rubik}
.chk{list-style:none;padding:0;margin:14px 0;display:grid;gap:8px}.chk li{position:relative;padding:10px 46px 10px 14px;border:2px solid var(--ink);border-radius:14px;background:#fff;font-size:17px}.chk li::before{content:'✓';position:absolute;right:12px;top:9px;width:26px;height:26px;border-radius:50%;background:var(--beam);display:grid;place-items:center;font-weight:900}
.pics{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}
.pics img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:18px;border:3px solid var(--ink)}
.pics figure{margin:0}.pics figcaption{font-size:14px;color:var(--mute);margin-top:6px}
@media(max-width:700px){.vs{padding:12px}.vs-cols{gap:8px}.vs-col{padding:10px}.vs-col h3{font-size:19px}.vs-col p{font-size:15px}.vs-tabs button{font-size:14px;padding:7px 11px}}
'''
tabs = ''.join(f'<button type="button" role="tab" data-k="{k}" aria-selected="{"true" if i==0 else "false"}">{e} {t}</button>' for i,(k,e,t,m,r) in enumerate(FEAT))
MOUSE_SVG = '<svg viewBox="0 0 200 120" aria-hidden="true"><g fill="#8a8178"><ellipse cx="110" cy="80" rx="34" ry="20"/><circle cx="78" cy="70" r="14"/><circle cx="72" cy="54" r="10" fill="#b8aea4"/><path d="M144 84q30 6 46-14" stroke="#8a8178" stroke-width="3" fill="none"/></g><circle cx="70" cy="68" r="2.4" fill="#222"/></svg>'
RAT_SVG = '<svg viewBox="0 0 200 120" aria-hidden="true"><g fill="#4a3f38"><ellipse cx="108" cy="74" rx="62" ry="32"/><ellipse cx="44" cy="68" rx="24" ry="17"/><circle cx="52" cy="48" r="7" fill="#6b5e55"/><path d="M168 82q20 4 30-10" stroke="#6b5e55" stroke-width="6" fill="none" stroke-linecap="round"/></g><circle cx="34" cy="64" r="2.8" fill="#000"/></svg>'
VS = f'''<div class="vs" id="s1"><div class="vs-tabs" role="tablist" aria-label="בחרו תכונה להשוואה">{tabs}</div>
<div class="vs-cols"><div class="vs-col">{MOUSE_SVG}<h3>עכבר</h3>{''.join(f'<p data-k="{k}"{"" if i==0 else " hidden"}>{m}</p>' for i,(k,e,t,m,r) in enumerate(FEAT))}<div class="bar" id="bm" style="width:30%"></div></div>
<div class="vs-col r">{RAT_SVG}<h3>חולדה</h3>{''.join(f'<p data-k="{k}"{"" if i==0 else " hidden"}>{r}</p>' for i,(k,e,t,m,r) in enumerate(FEAT))}<div class="bar" id="br" style="width:90%"></div></div></div></div>'''
QUIZ = '''<div class="quiz" id="s3"><h3>מי מסתובב אצלכם? 4 שאלות</h3><p>סמנו מה ראיתם או מצאתם, ותקבלו תשובה מיד.</p>
<div class="q"><b>1. כמה גדול הוא היה?</b><label><input type="radio" name="q1" value="0">בערך כמו אגודל</label><label><input type="radio" name="q1" value="2">בערך כמו כף יד</label><label><input type="radio" name="q1" value="1">לא ראיתי אותו</label></div>
<div class="q"><b>2. איך נראו הגללים?</b><label><input type="radio" name="q2" value="0">כמו גרגרי אורז</label><label><input type="radio" name="q2" value="2">כמו גרעיני תמר</label><label><input type="radio" name="q2" value="1">לא מצאתי</label></div>
<div class="q"><b>3. איפה מצאתם סימנים?</b><label><input type="radio" name="q3" value="0">במגירות ובארונות</label><label><input type="radio" name="q3" value="2">בחצר, בביוב או בגג</label><label><input type="radio" name="q3" value="1">בכמה מקומות</label></div>
<div class="q"><b>4. מה קרה עם מלכודת שהנחתם?</b><label><input type="radio" name="q4" value="0">נתפס כבר בלילה הראשון</label><label><input type="radio" name="q4" value="2">האוכל נעלם, המלכודת לא נסגרה</label><label><input type="radio" name="q4" value="1">עוד לא הנחתי</label></div>
<div class="qres" id="qres" role="status"><div data-r="rat" hidden><b>כנראה חולדה 🐀</b><br>הסימנים מתאימים לחולדה. כדאי לא לחכות – חולדה לומדת להיזהר ממלכודות. <a href="#lead">השאירו פרטים</a> ואני אגיע.</div><div data-r="mouse" hidden><b>כנראה עכבר 🐭</b><br>הסימנים מתאימים לעכבר. אפשר לנסות מלכודת אחת, ואם תוך שלושה לילות לא נתפס – <a href="#lead">השאירו פרטים</a>.</div><div data-r="unk" hidden><b>קשה לדעת בלי לראות 🤔</b><br>שלחו תמונה של גלל או של סימן כרסום בוואטסאפ, ואגיד לכם מיד מי זה.<br><a class="btn w wa-in" href="https://wa.me/972559378507?text=%D7%94%D7%99%D7%99%2C%20%D7%9C%D7%90%20%D7%91%D7%98%D7%95%D7%97%20%D7%90%D7%9D%20%D7%96%D7%94%20%D7%A2%D7%9B%D7%91%D7%A8%20%D7%90%D7%95%20%D7%97%D7%95%D7%9C%D7%93%D7%94%2C%20%D7%9E%D7%A6%D7%A8%D7%A3%20%D7%AA%D7%9E%D7%95%D7%A0%D7%94" target="_blank" rel="noopener">📷 שלחו תמונה בוואטסאפ</a></div></div></div>'''
body = f'''<h2 id="s0">מה ההבדל בין עכבר לחולדה ולמה צריך להבדיל ביניהם?</h2>
<p>איך נראה עכבר, איך נראית חולדה, מה ההבדל בין עכבר לחולדה מבחינת אזור המחיה המועדף על כל מכרסם, כיצד להבדיל ביניהם בעזרת סימנים שהם משאירים אחריהם והאם יש הבדל בין עכבר לעכברוש? המשיכו לקרוא וגלו את כל התשובות.</p>
<p>עכברים וחולדות הם מכרסמים שדומים מאוד אחד לשני, כשההבדל העיקרי והבולט ביותר ביניהם הוא הגודל שלהם. באופן כללי החולדות גדולות הרבה יותר מהעכברים, אך גם בקבוצות העכברים והחולדות יש חלוקה למינים שנבדלים אחד מהשני – גם בגודל. לכולם יש מאפיינים מסוימים דומים, כמו שיניים קדמיות עליונות ארוכות, רגליים קצרות וזנב ארוך, אך מבט נוסף בכל אחד מהמאפיינים האלה יכול להוביל לזיהוי נכון של סוג המכרסם. אז כדי להבין מה ההבדל בין עכבר לחולדה, החלטתי לפרט בנוגע לכל מה שדומה ושונה בין המכרסמים, ולבסוף מובטח שתדעו כיצד לזהות כל מזיק.</p>
{VS}
<h2 id="s2">איך נראה עכבר?</h2>
<p>קל מאוד לזהות עכברים מכיוון שגופם הוא קטן – 3-10 ס"מ, זאת בהשוואה לגופה של החולדה. עם זאת, אתם בהחלט יכולים לטעות ולחשוב שחולדה צעירה היא למעשה עכבר. אז איך אני, כלוכד עכברים מקצועי, מוודא שאכן מדובר בעכבר ולא בחולדה צעירה? שימו לב לסימנים הבאים:</p>
<ul class="chk"><li>עכבר בוגר הוא בעל אוזניים וזנב גדולים יותר ביחס לגופו מאשר אלו שקיימים אצל חולדה צעירה.</li>
<li>לעכבר בוגר יש כפות רגליים קטנות יותר ביחס לגופו מאשר אלו שקיימים אצל חולדה צעירה.</li>
<li>לעכברים יש לרוב צבע אפור או חום ובטן בהירה, בעוד שהחולדות הצעירות כהות יותר.</li></ul>
<h2 id="s2b">איך נראית חולדה?</h2>
<p>החולדות גדולות הרבה יותר מהעכברים, כשגופן עבה יותר ואורך גופן נע בין 16-40 ס"מ. צבע גופן הוא לרוב כהה יותר, ובניגוד לעכברים, אין שיערות על הזנב שלהן, שהוא בעצמו עבה יותר מזה של עכברים. חולדות מרתיעות במיוחד מכיוון שגודלן עלול להיות עצום, בעוד שעכברים לא יצליחו להפחיד באותה רמה מאחר שהם קטנטנים. אם אתם רואים מכרסם שנראה לכם כמו "מפלצת" על השיש במטבח, סביר להניח שזו חולדה ולא עכבר.</p>
<div class="pics"><figure><img src="img/mouse.jpg" alt="עכבר שנלכד – כך נראה עכבר" width="600" height="468" loading="lazy"><figcaption>עכבר</figcaption></figure>
<figure><img src="img/rat.jpg" alt="חולדה" width="650" height="538" loading="lazy"><figcaption>חולדה</figcaption></figure></div>
<h2 id="s4">סימני זיהוי נוספים של עכברים וחולדות</h2>
<p>למדתם כעת מה ההבדל בין עכבר לחולדה, אך כיצד תזהו באיזה מכרסם מדובר אם אינכם מוצאים אותו ורואים רק סימנים להימצאותו, כמו למשל <a href="#">גללים של עכבר או חולדה</a>? ובכן, אפשר להבדיל בין המכרסמים גם בעזרת סימנים שכאלה, כשהגללים של העכבר הם קטנים, בעלי קצוות משוננים ובאורך של 3-6 מ"מ, בעוד שהגללים של החולדה הם בצורת בננה ובגודל של 12-18 מ"מ.</p>
{QUIZ}
<h2 id="s5">איפה מוצאים עכברים וחולדות?</h2>
<p>קיים הבדל גם בין אזורי המחייה המועדפים על שני המכרסמים. חולדות יעדיפו להתחפר באדמה, לחיות במערכת הביוב או פשוט מחוץ לבית, והן יכולות לטפס על קירות ועצים, כך שביכולתן אפילו להגיע לעליית הגג של הבית ולהתמקם שם. עכברים לעומת זאת חיים לעיתים במחילות באדמה או בקירות הבית, אך יעדיפו להסתתר במקומות שחולדות אינן יכולות להסתתר בהם היטב, כמו למשל מאחורי המקרר או כל רהיט אחר שאינכם מזיזים ממקומו בבית.</p>
<h2 id="s6">מה ההבדל בין עכבר לעכברוש?</h2>
<p>רבים חושבים שעכברוש הוא עוד סוג של מכרסם שגדול יותר מחולדה, אך זוהי מחשבה שגויה. למעשה העכברוש זה שם עממי שניתן לחולדה, ועל כן כדי לענות על השאלה מה ההבדל בין עכברוש לעכבר צריך פשוט להסתכל על ההבדל שבין עכבר לבין חולדה.</p>
{form('ראיתם עכבר או חולדה?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים או חולדות')}
{faq(FAQ, 's8', 'שאלות ותשובות להבדל בין עכברים וחולדות')}'''
toc = [('s1', 'השוואה לפי תכונה'), ('s2', 'איך נראה עכבר'), ('s2b', 'איך נראית חולדה'), ('s3', 'חידון: מי אצלכם?'), ('s5', 'איפה הם חיים'), ('s6', 'עכבר או עכברוש'), ('s8', 'שאלות נפוצות')]
hero_html = hero('בלוג', 'מה ההבדל בין עכבר לחולדה', 'עכבר או חולדה?', 'מה ההבדל בין עכבר לחולדה', 'השוו תכונה אחר תכונה, ענו על 4 שאלות וגלו מי מסתובב אצלכם',
  'ראיתם משהו רץ לאורך הקיר ואתם לא בטוחים אם זה עכבר קטן או חולדה? הגודל, הזנב, הראש והגללים מספרים את כל הסיפור. בעמוד הזה תמצאו השוואה ברורה, חידון קצר, ואת ההסבר למה ההבדל קובע איך לוכדים.',
  'rat-hand.jpg', 'לוכד מחזיק חולדה שנלכדה – להשוואת גודל', 350, 466, 'חולדה בוגרת ביד של הלוכד', cta_wa='📷 שלחו תמונה ואגיד לכם מי זה')
sch = schema('doc/מה-ההבדל-בין-עכבר-לחולדה', 'מה ההבדל בין עכבר לחולדה', desc, [('דף הבית', '/'), ('בלוג', '/בלוג'), ('מה ההבדל בין עכבר לחולדה', '/doc/מה-ההבדל-בין-עכבר-לחולדה')], FAQ, '2023-06-01', 'rat-hand.jpg')
extra = sib('עוד מדריכים', 'להמשיך לקרוא', [('🚽', 'חולדה באסלה', 'מה עושים עכשיו'), ('🧀', 'מה עכברים אוכלים', 'מה מושך אותם למטבח'), ('🌙', 'רעש של חולדה בלילה', 'איך מזהים לפי הקול'), ('🔒', 'שסתום אל חוזר', 'חוסם חולדות בצנרת')])
import json
FD = {k: [m, r] for k, e, t, m, r in FEAT}
BARS = {'size': [25, 100], 'tail': [60, 90], 'head': [70, 45], 'feet': [30, 80], 'color': [40, 85], 'drop': [30, 85], 'home': [45, 85]}
JS = 'const BR=' + json.dumps(BARS) + r''';
document.querySelectorAll('.vs-tabs button').forEach(b=>b.onclick=()=>{document.querySelectorAll('.vs-tabs button').forEach(x=>x.setAttribute('aria-selected',x===b));const k=b.dataset.k;document.querySelectorAll('.vs-col p[data-k]').forEach(p=>p.hidden=p.dataset.k!==k);bm.style.width=BR[k][0]+'%';br.style.width=BR[k][1]+'%'});
const qr=document.getElementById('qres');document.querySelectorAll('.quiz input').forEach(i=>i.onchange=()=>{const a=[...document.querySelectorAll('.quiz input:checked')];if(a.length<4)return;const s=a.reduce((t,x)=>t+(+x.value),0);qr.className='qres on';const r=s>=6?'rat':s<=2?'mouse':'unk';qr.querySelectorAll('[data-r]').forEach(d=>d.hidden=d.dataset.r!==r)});'''
n = page('/home/claude/mc/design/p-vs/index.html', title='מה ההבדל בין עכבר לחולדה - המדריך המלא✔️ | הלוכד', desc=desc, css=css, schema_tag=sch, hero=hero_html, body=body, toc=toc, extra_sections=extra, js=JS)
h=open('/home/claude/mc/design/p-vs/index.html',encoding='utf-8').read().replace('<div class="inform">','<div class="inform" id="lead">',1)
open('/home/claude/mc/design/p-vs/index.html','w',encoding='utf-8').write(h)
print('ok', n)
