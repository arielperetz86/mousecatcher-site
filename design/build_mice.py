import sys; sys.path.insert(0, '/home/claude/mc/design')
from pagekit import *
from oldkit import *
U = '/doc/הדברת-עכברים'
S = dict(sections(U))
def T(sec): return [x for t, x in S[sec]]
def L(x, a): return x.replace(a, f'<a href="#">{a}</a>', 1)
FAQ = [('איך מתבצעת הדברת עכברים?', 'דרך אחת היא פיזור מלכודות בנקודות אסטרטגיות, ועוד אפשרות היא תיבות האכלה שבתוכן חומר רעיל. חשוב להדגיש שאין ריסוס אפקטיבי נגד עכברים.'),
       ('האם מלכודת דבק היא פתרון יעיל?', 'עכבר שיילכד במלכודת דבק לא יצליח להשתחרר ממנה ברוב המקרים, ולכן ימות מרעב, צמא ותשישות. חשוב להדגיש שהמוות לא מידי, ולכן אתם עלולים להיחשף למראות לא נעימים של עכבר גוסס.'),
       ('האם אפשר להדביר עכברים בלי להרוג אותם?', 'כן – באמצעות מלכודת כלוב. לאחר שהעכבר נכנס למלכודת, המדביר מגיע ולוקח איתו את הכלוב כדי לשחרר את בעל החיים בשטח פתוח רחוק מהעיר.'),
       ('איך יודעים שנגמרה בעיית העכברים?', 'פשוט מאוד – יפסיקו לצוץ עכברים במלכודות. אם נעשה שימוש בפיתיונות רעילים, אתם תראו שאחרי שבועיים לכל היותר תפסיקו לראות גם סימנים להימצאות המכרסמים – שקיות מזון קרועות, גללים וכדומה.')]
desc = 'הדברת עכברים בבית, בגינה, במשרד ובעסק מזמינים רק דרך הלוכד! כנסו עכשיו והזמינו מדביר עכברים מוסמך שזמין 24/6 לביצוע הדברה ללא ריסוס נגד עכברים.'
css = r'''
.ph figure img{border-radius:50% 50% 24px 24px;aspect-ratio:4/5;object-fit:cover}
.cmp{width:100%;border-collapse:separate;border-spacing:0;border:3px solid var(--ink);border-radius:18px;overflow:hidden;margin:14px 0;background:#fff;font-size:16.5px}
.cmp th,.cmp td{padding:11px 14px;border-bottom:2px solid var(--line);border-inline-start:2px solid var(--line);text-align:right;vertical-align:top}
.cmp th{background:var(--beam2);font:800 16.5px Rubik}.cmp tr:last-child td{border-bottom:0}.cmp td:first-child,.cmp th:first-child{border-inline-start:0;font-weight:700}
/* עונות */
.sea{display:grid;grid-template-columns:220px minmax(0,1fr);gap:18px;align-items:center;border:3px solid var(--ink);border-radius:26px;background:#fff;padding:18px;margin:20px 0}
.sea .wh{position:relative;width:220px;height:220px}
.sea .wh button{position:absolute;width:104px;height:104px;border:3px solid var(--ink);font:800 17px Rubik;cursor:pointer;background:#fff}
.sea .wh button:nth-child(1){top:0;right:0;border-radius:0 100% 0 0}.sea .wh button:nth-child(2){bottom:0;right:0;border-radius:0 0 100% 0}
.sea .wh button:nth-child(3){bottom:0;left:0;border-radius:0 0 0 100%}.sea .wh button:nth-child(4){top:0;left:0;border-radius:100% 0 0 0}
.sea .wh button[aria-pressed=true]{background:var(--ink);color:var(--beam)}
.sea .wh i{position:absolute;inset:0;margin:auto;width:66px;height:66px;border-radius:50%;background:var(--beam);border:3px solid var(--ink);display:grid;place-items:center;font-style:normal;font-size:30px;pointer-events:none}
.sea .meter{height:16px;border-radius:8px;background:var(--line);overflow:hidden;margin:6px 0 12px}.sea .meter span{display:block;height:100%;background:var(--act2);transition:width .5s}
.sea .lbl{font:800 15px Rubik;color:var(--mute)}.sea p{margin:0;font-size:17px}
/* סימנים */
.signs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:16px 0}


.signs>div{border:3px solid var(--ink);border-radius:18px;background:#fff;padding:14px}.signs h3{margin:0 0 6px;font:800 18px Rubik}.signs p{margin:0;font-size:15.5px}


/* יומן עבודות */
.log{list-style:none;margin:16px 0;padding:0;border-inline-start:4px solid var(--ink);display:grid;gap:14px}
.log li{position:relative;padding-inline-start:22px}
.log li::before{content:"";position:absolute;right:-11px;top:6px;width:18px;height:18px;border-radius:50%;background:var(--beam);border:3px solid var(--ink)}
.log .c{border:2px solid var(--line);border-radius:16px;background:#fff;padding:12px 14px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 14px}
.log b{font:800 16.5px Rubik}.log p{margin:0;font-size:15.5px;color:var(--mute);grid-column:1}.log .pr{grid-row:1/3;grid-column:2;align-self:center;font:900 24px Rubik;color:var(--act2)}
/* משך */
.dur{border:3px solid var(--ink);border-radius:22px;background:#fff;padding:16px;margin:16px 0;display:grid;gap:12px}
.dur div{display:grid;grid-template-columns:minmax(0,1fr);gap:4px}
.dur b{font:800 16px Rubik}.dur .bar{height:22px;border-radius:11px;background:linear-gradient(90deg,var(--beam),var(--act2));width:0;transition:width 1s;display:flex;align-items:center;padding:0 10px;font:800 13px Rubik;color:var(--ink);white-space:nowrap;min-width:max-content}
.fig{margin:16px 0}.fig img{width:100%;max-width:440px;display:block;border-radius:20px;border:3px solid var(--ink)}.fig figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.infos{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0}.infos img{width:100%;height:auto;border-radius:16px;border:2px solid var(--line)}
@media(max-width:700px){.sea{grid-template-columns:minmax(0,1fr);justify-items:center}.signs{grid-template-columns:minmax(0,1fr)}}
'''
t = T('איך מבדילים בין עכברים וחולדות ולמה זה חשוב?')
TAB = f'<table class="cmp"><thead><tr><th>{t[0]}</th><th>{t[1]}</th><th>{t[2]}</th></tr></thead><tbody>' + ''.join(f'<tr><td>{t[i]}</td><td>{t[i+1]}</td><td>{t[i+2]}</td></tr>' for i in range(3, 18, 3)) + '</tbody></table>\n'
s = T('מתי עכברים נכנסים לבית – בקיץ או בחורף?')
SEAS = [('סתיו', '🍂', 70, s[1]), ('חורף', '🌧️', 100, s[2]), ('אביב', '🌱', 80, s[3]), ('קיץ', '☀️', 35, s[4])]
SEA = (f'<p>{s[0]}</p>\n<div class="sea"><div class="wh">' + ''.join(f'<button type="button" data-i="{i}" aria-pressed="{"true" if i==0 else "false"}">{n}</button>' for i, (n, e, v, x) in enumerate(SEAS))
       + '<i id="sei">🍂</i></div><div><span class="lbl">פעילות עכברים בתוך הבית</span><div class="meter"><span id="sem"></span></div>'
       + ''.join(f'<p data-i="{i}"{"" if i==0 else " hidden"}>{x}</p>' for i, (n, e, v, x) in enumerate(SEAS)) + '</div></div>\n'
       + f'<figure class="fig"><img src="img/glue1.jpg" alt="הדברה נגד עכברים" width="400" height="420" loading="lazy"><figcaption>{s[5]}</figcaption></figure>\n')
g = T('איך יודעים שצריך להזמין מדביר עכברים?')
SIG = (f'<p>{L(g[0], "איך יודעים שיש עכבר בבית")}</p>\n<div class="signs">' + ''.join(f'<div><h3>{g[i]}</h3><p>{L(g[i+1], "פגר של עכבר בבית או בחצר") if i == 11 else g[i+1]}</p></div>' for i in range(1, 13, 2))
       + '</div>\n')
c = T('מחירון – כמה עולה להדביר עכברים?')
c[8] = L(c[8], 'ורעל עכברים')
LOG = f'<p>{c[0]}</p>\n<p><b>{c[1]}</b></p>\n<ol class="log">' + ''.join(f'<li><div class="c"><b>{c[i]}</b><p>{c[i+1]}</p><span class="pr">{c[i+2]}</span></div></li>' for i in range(4, 19, 3)) + '</ol>\n'
d = T('כמה זמן לוקחת הדברה נגד עכברים?')
W = [8, 25, 55, 100]
DUR = f'<p>{d[0]}</p>\n<div class="dur" id="dur">' + ''.join(f'<div><b>{d[i]}</b><span class="bar" data-w="{w}">{d[i+1]}</span></div>' for i, w in zip(range(3, 11, 2), W)) + '</div>\n'
G = T('הדברת עכברים בטוחה – בלי נזק לבני הבית ולחיות המחמד')[0]
G = L(G, 'להשתמש במלכודות עכברים מסוגים שונים')
ids = {k: f's{i}' for i, (k, _) in enumerate(sections(U))}
body = render(U, ids,
  replace={'איך מבדילים בין עכברים וחולדות ולמה זה חשוב?': TAB, 'מתי עכברים נכנסים לבית – בקיץ או בחורף?': SEA, 'איך יודעים שצריך להזמין מדביר עכברים?': SIG,
           'הדברת עכברים בטוחה – בלי נזק לבני הבית ולחיות המחמד': f'<p>{G}</p>\n',
           'מחירון – כמה עולה להדביר עכברים?': LOG, 'כמה זמן לוקחת הדברה נגד עכברים?': DUR},
  after={'הלוכד זמין בשבילכם 24/6 להדברת עכברים': form('צריכים מדביר עכברים?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת מדביר עכברים'),
         'האם הדברת עכברים עלולה להיות מסוכנת?': '<figure class="fig"><img src="img/store.jpg" alt="הדברת עכברים במחסן" width="600" height="505" loading="lazy"><figcaption>הדברת עכברים במחסן</figcaption></figure>\n'},
  linkmap={'בדקו פה מה עוד עכברים אוכלים': 1, 'וכדי למנוע את חזרתם של העכברים בעתיד': 1})
body += faq(FAQ, 's99', 'שאלות ותשובות לפני טיפול במכת עכברים')
toc = [(ids['מתי עכברים נכנסים לבית – בקיץ או בחורף?'], 'מתי עכברים נכנסים'), (ids['איך יודעים שצריך להזמין מדביר עכברים?'], 'הסימנים בבית'), (ids['מחירון – כמה עולה להדביר עכברים?'], 'מחירון ועבודות'),
       (ids['כמה זמן לוקחת הדברה נגד עכברים?'], 'כמה זמן זה לוקח'), (ids['מה עושים אחרי הדברה לעכברים כדי למנוע את חזרתם?'], 'אחרי ההדברה'), ('s99', 'שאלות נפוצות')]
hero_html = hero('לוכד עכברים', 'הדברת עכברים', 'הדברה בלי ריסוס', 'הדברת עכברים', 'מלכודות או תיבות האכלה – לפי כמות העכברים, מחיר מ-400 ₪',
  'מצאתם גללים במגירה, שמעתם שריטות בתקרה או ראיתם עכבר רץ? אני מגיע, מוצא איפה הוא מסתתר, ובוחר את השיטה שמתאימה לבית שלכם ולכמות העכברים.',
  'snap.jpg', 'הדברת עכברים באמצעות מלכודת קפיץ', 600, 602, 'עכבר שנלכד במלכודת קפיץ', cta_wa='📷 שלחו תמונה של הסימנים')
sch = schema('doc/הדברת-עכברים', 'הדברת עכברים', desc, [('דף הבית', '/'), ('לוכד עכברים', '/'), ('הדברת עכברים', '/doc/הדברת-עכברים')], FAQ, '2023-06-01', 'snap.jpg')
extra = sib('ממשיכים מכאן', 'עוד על עכברים', [('🪤', 'מלכודת עכברים', 'כלוב, דבק או קפיץ'), ('🧀', 'מה אוכל עכבר', 'מה מושך אותו לבית'), ('🔁', 'האם עכברים חוזרים', 'ואיך מונעים'), ('💀', 'פינוי עכבר מת', 'כשיש ריח בבית')])
JS = r'''const SV=''' + json.dumps([[e, v] for n, e, v, x in SEAS]) + r''',sei=document.getElementById('sei'),sem=document.getElementById('sem');
const ss=i=>{document.querySelectorAll('.sea .wh button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.i==i));document.querySelectorAll('.sea p[data-i]').forEach(p=>p.hidden=p.dataset.i!=i);sei.textContent=SV[i][0];sem.style.width=SV[i][1]+'%'};
document.querySelectorAll('.sea .wh button').forEach(b=>b.onclick=()=>ss(+b.dataset.i));ss(0);
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.querySelectorAll('.bar').forEach(b=>b.style.width=b.dataset.w+'%');io.disconnect()}}));io.observe(document.getElementById('dur'));'''
for _a, _b in [('>350 ₪<','>400 ₪<')]: body = body.replace(_a, _b)
n = page('/home/claude/mc/design/p-mice/index.html', title='הדברת עכברים מחיר מ-400 ₪ - הזמינו מדביר עכברים✔️ | הלוכד', desc=desc, css=css, schema_tag=sch, hero=hero_html, body=body, toc=toc, extra_sections=extra, js=JS)
h = open('/home/claude/mc/design/p-mice/index.html', encoding='utf-8').read().replace('<div class="inform">', '<div class="inform" id="lead">', 1)
open('/home/claude/mc/design/p-mice/index.html', 'w', encoding='utf-8').write(h)
print('ok', n)
