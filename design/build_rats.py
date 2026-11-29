import sys; sys.path.insert(0, '/home/claude/mc/design')
from pagekit import *
from oldkit import *
U = '/doc/הדברת-חולדות'
S = dict(sections(U))
def P(sec, i, links=()):
    x = S[sec][i][1]
    for a in links: x = x.replace(a, f'<a href="#">{a}</a>', 1)
    return f'<p>{x}</p>\n'
def fig(src, alt, w, h, cap): return f'<figure><img src="img/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
FAQ = [('איך יודעים שבעיית החולדות נפתרה?', 'כמובן שלא תראו יותר חולדות, וגם לא תראו סימנים כמו גללים, חורים באריזות מזון וכדומה. זה יכול לקחת כמה ימים וזה יכול לקחת גם חודש, אבל אני דואג לפתור לכם את הבעיה עד הסוף.'),
       ('איזה פיתיון צריך לשים במלכודת לחולדות?', 'הכי טוב זה להשתמש בחמאת בוטנים. יש לה הרבה קלוריות וגם ריח חזק, וכל זה מושך את החולדות כמו מגנט.'),
       ('איך למנוע מחולדות להיכנס לעסק שלי?', 'צריך להזמין מדביר חולדות מקצועי שיאתר כל נקודת חדירה אפשרית בדלתות, בחלונות, בצנרת, בקירות, בתעלות אוורור ובגג, וייתן המלצות לאיטום. אפשר גם להזמין ניטור חודשי שכולל הדברה במידת הצורך.'),
       ('האם הרעל שבפיתיון מסוכן לבעלי חיים?', 'לא. הרעל עצמו מסוכן, אבל מאחר ששמים אותו בתוך תיבות האכלה נעולות ומאובטחות, אין סיבה שכלב או חתול יבואו איתו במגע. רק צריך להיזהר שלא ינסו לאכול חולדות מתות במידה ומצאו פגר, כי יהיה רעל בגופן.')]
desc = 'הדברת חולדות בביוב, בחצר ובבית, כולל מניעת כניסה של חולדות בזמינות 24/6. כנסו והזמינו מדביר חולדות מנוסה ומומלץ להדברה ללא צורך בריסוס.'
css = YT_CSS + r'''
.ph figure img{border-radius:24px;aspect-ratio:4/5;object-fit:cover;object-position:center 30%;transform:rotate(-2deg)}
/* שני סוגי חולדות */
.sp{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0}
.sp div{border:3px solid var(--ink);border-radius:22px;background:#fff;padding:14px;text-align:center}
.sp svg{width:100%;max-width:240px;height:auto}.sp b{display:block;font:900 20px Rubik}.sp em{font-style:normal;color:var(--mute);font-size:14px}
.cmp{width:100%;border-collapse:separate;border-spacing:0;border:3px solid var(--ink);border-radius:18px;overflow:hidden;margin:12px 0 18px;background:#fff;font-size:16.5px}
.cmp th,.cmp td{padding:11px 14px;border-bottom:2px solid var(--line);border-inline-start:2px solid var(--line);text-align:right}
.cmp th{background:var(--beam2);font:800 16.5px Rubik}.cmp tr:last-child td{border-bottom:0}.cmp td:first-child,.cmp th:first-child{border-inline-start:0;font-weight:700}
/* מסלול טיפול לפי מקום */
.plan{border:3px solid var(--ink);border-radius:26px;background:#1b2a33;color:#fff;padding:18px;margin:22px 0}
.plan h3{margin:0 0 4px;font:900 23px Rubik;color:var(--beam)}.plan>p{margin:0 0 12px;color:#c9d4da}
.plan .tb{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}
.plan .tb button{min-height:44px;border:2px solid var(--beam);background:transparent;color:#fff;border-radius:999px;padding:0 16px;font:800 15.5px Rubik;cursor:pointer}
.plan .tb button[aria-pressed=true]{background:var(--beam);color:var(--ink)}
.plan ol{list-style:none;margin:0;padding:0;display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px;counter-reset:s}
.plan li{background:#fff;color:var(--ink);border-radius:16px;padding:12px;position:relative;counter-increment:s;font-size:15.5px}
.plan li::before{content:counter(s);display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--act2);color:#fff;font:900 16px Rubik;margin-bottom:6px}
.plan li b{display:block;font:800 16.5px Rubik}
.plan .tm{margin-top:12px;font:800 17px Rubik;color:var(--beam)}
/* גלריה */
.gal{margin:18px 0}.gal .row{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}
.gal figure{flex:0 0 calc(50% - 6px);margin:0;scroll-snap-align:start}
.gal img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:18px;border:3px solid var(--ink)}
.gal figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.gal .nav{display:flex;gap:10px;margin-top:10px}.gal .nav button{width:48px;height:48px;border-radius:50%;border:3px solid var(--ink);background:#fff;font-size:20px;cursor:pointer}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0}.pair img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:18px;border:3px solid var(--ink)}.pair figure{margin:0}.pair figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.one{margin:16px 0}.one img{width:100%;max-width:520px;display:block;border-radius:18px;border:3px solid var(--ink)}.one figcaption{font-size:14px;color:var(--mute);margin-top:6px}
/* בורר מחיר */
.pr{border:3px solid var(--ink);border-radius:22px;background:#fff;padding:18px;margin:18px 0;box-shadow:8px 8px 0 var(--beam)}
.pr h3{margin:0 0 10px;font:900 21px Rubik}
.pr .pl{display:flex;flex-wrap:wrap;gap:8px}
.pr .pl button{border:2px solid var(--ink);background:#fff;border-radius:12px;padding:8px 12px;font:700 15px Rubik;cursor:pointer}
.pr .pl button[aria-pressed=true]{background:var(--ink);color:var(--beam)}
.pr .res[hidden]{display:none}.pr .res{margin-top:14px;display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:center;background:var(--beam2);border-radius:16px;padding:14px}
.pr .res b{font:900 28px Rubik;color:var(--act2);white-space:nowrap}
.nospray{display:grid;grid-template-columns:90px 1fr;gap:14px;align-items:center;border:3px solid var(--act2);border-radius:20px;background:#fde4da;padding:14px 18px;margin:14px 0}
.nospray i{font-style:normal;font-size:50px;text-align:center;position:relative}.nospray i::after{content:"";position:absolute;inset:8px 18px;border-top:5px solid var(--act2);transform:rotate(-35deg) translateY(22px)}
.nospray b{font:900 19px Rubik;color:var(--act2)}
@media(max-width:700px){.plan ol{grid-auto-flow:row}.sp,.pair{grid-template-columns:1fr 1fr}.gal figure{flex-basis:80%}.pr .res{grid-template-columns:1fr}}
'''
RAT = lambda slim: f'''<svg viewBox="0 0 240 120" aria-hidden="true"><g fill="{'#7a5a3e' if slim else '#2b2522'}"><ellipse cx="120" cy="72" rx="{58 if slim else 66}" ry="{24 if slim else 34}"/>
<path d="{'M66 62L28 70L66 80Z' if slim else 'M62 56Q30 66 40 80Q54 90 66 82Z'}"/><circle cx="{74 if slim else 70}" cy="{50 if slim else 44}" r="{8 if slim else 15}"/>
<path d="M176 76q40 10 60-16" stroke="{'#7a5a3e' if slim else '#2b2522'}" stroke-width="5" fill="none" stroke-linecap="round"/></g><circle cx="{50 if slim else 52}" cy="66" r="3" fill="#fff"/></svg>'''
SP = f'''<div class="sp"><div>{RAT(True)}<b>חולדת החוף</b><em>(Rattus norvegicus)</em></div><div>{RAT(False)}<b>חולדת העליות</b><em>(Rattus rattus)</em></div></div>
<table class="cmp"><thead><tr><th>מאפיינים</th><th>חולדת החוף</th><th>חולדת העליות</th></tr></thead><tbody>
<tr><td>צבע</td><td>חום</td><td>שחור</td></tr><tr><td>מבנה גוף</td><td>רזה</td><td>שמנמן</td></tr><tr><td>חוטם</td><td>חד</td><td>קהה</td></tr>
<tr><td>אוזניים</td><td>קטנות יחסית</td><td>גדולות יחסית</td></tr><tr><td>אורך (כולל הזנב)</td><td>31-48 ס"מ</td><td>27-40 ס"מ</td></tr></tbody></table>
<p>ניתן למצוא מידע מעניין <a href="#">על ההבדלים בין סוגי החולדות במאמר שלנו כאן</a>.</p>
<figure class="one">{fig('dead.jpg', 'הדברה נגד חולדות בבית', 550, 629, 'ככה נראית חולדה מצויה (חולדת העליות)')[8:-9]}</figure>'''
PLANS = {'בבית': [('איתור המחילה', 'בעליית הגג, במרתף, מאחורי רהיטים ומכשירי חשמל או בתעלות אוורור'), ('לכידה על המקום', 'כבר בשלב הזה ייתכן שאלכוד חולדה או שתיים'), ('מלכודות עם פיתיון', 'לכל החולדות שנותרו')],
         'בחצר': [('איתור המחילה', 'הדבר הראשון שאני עושה'), ('רעל לתוך המחילה', 'בחוץ לא משתמשים במלכודות'), ('תיבות האכלה נעולות', 'מסביב למבנה – הן נראות כמו מחילה'), ('צמצום מקורות מים', 'כדי שיתרחקו מהבית')],
         'בביוב': [('רעל מצופה פרפין', 'לא נהרס במגע עם מים'), ('תלוי על חוט ברזל', 'ישירות מתחת לפתח הביוב'), ('החולדות ניזונות ממנו', 'מתות ונשטפות')],
         'במסעדה': [('לכידה על המקום', 'בתעשיית המזון עדיף להימנע מרעלים'), ('מלכודות קפיץ', 'בודקים ומחליפים באופן קבוע'), ('פיתיון בלי הפעלה', 'כמה ימים – כדי שיתרגלו'), ('מפעילים את המלכודת', 'בלי שיהיו מוכנים')]}
TIMES = {'בבית': '⏱ כל החולדות שנותרו נתפסות תוך 24–48 שעות', 'בחצר': '⏱ תוך 4–6 ימים', 'בביוב': '⏱ טיפול שמונע מהן לעלות לבית', 'במסעדה': '⏱ עד שכל החולדות נתפסות'}
PLAN = '''<div class="plan" id="s3x"><h3>כך נראית ההדברה בפועל – לפי המקום</h3><p>בחרו איפה החולדות אצלכם.</p>
<div class="tb">''' + ''.join(f'<button type="button" data-p="{k}" aria-pressed="{"true" if i==0 else "false"}">{k}</button>' for i, k in enumerate(PLANS)) + '</div>' + ''.join(f'<div class="pp" data-p="{k}"{"" if i==0 else " hidden"}><ol>' + ''.join(f'<li><b>{t}</b>{d}</li>' for t, d in v) + f'</ol><p class="tm">{TIMES[k]}</p></div>' for i, (k, v) in enumerate(PLANS.items())) + '</div>'
SEC = 'איך מדבירים חולדות – בבית, בחצר, בביוב ובמסעדה?'
HOW = (P(SEC, 0) + P(SEC, 1, ['שאלכוד חולדה או שתיים']) + PLAN + yt('Moxa5v51EAg', S[SEC][2][1]) + P(SEC, 4) + yt('DW3D5shXzHc', S[SEC][3][1])
  + '<div class="gal"><div class="row" id="gr">' + fig('yard.jpg', 'הדברת חולדה בחצר', 500, 492, S[SEC][5][1]) + fig('collect.jpg', 'הדברת חולדות בביוב', 550, 577, S[SEC][6][1])
  + fig('building-yard.jpg', 'חולדה בגינה של בניין', 600, 560, S[SEC][7][1]) + fig('box.jpg', 'תיבת האכלה לחולדות', 400, 302, S[SEC][8][1])
  + '</div><div class="nav"><button type="button" aria-label="הקודם" data-d="1">→</button><button type="button" aria-label="הבא" data-d="-1">←</button></div></div>'
  + yt('vWiqTy9mVb8', S[SEC][9][1]) + P(SEC, 10, ['והאסלה']) + '<figure class="one">' + fig('sewer.jpg', 'הדברת חולדות בביוב', 550, 605, 'הדברת חולדות בביוב')[8:-9] + '</figure>'
  + f'<h3>{S[SEC][11][1]}</h3>\n' + P(SEC, 12) + P(SEC, 13))
SEC2 = 'שימו לב: אין כזה דבר ריסוס נגד חולדות'
NOSPRAY = ('<div class="nospray"><i>🧴</i><div><b>אין ריסוס נגד חולדות</b><br>רק לכידה, או רעל שהחולדה אוכלת בתוך תיבת האכלה נעולה.</div></div>' + P(SEC2, 0) + yt('4PEscfulWQU', S[SEC2][1][1])
  + '<div class="pair">' + fig('kitchen-box.jpg', 'הדברה נגד חולדות בבית באמצעות תיבת האכלה', 530, 609, S[SEC2][2][1]) + fig('snap.jpg', 'הדברת של חולדות באמצעות מלכודת קפיץ', 450, 408, S[SEC2][3][1]) + '</div>')
PRICES = [('בגינה', 'הדברת חולדות בגינה', 'איתור המחילה, החדרת רעל לתוכה והצבת תיבות האכלה מאובטחות בהיקף החצר.', '400-600 ₪ + מע״מ'),
          ('בביוב', 'הדברה נגד חולדות בביוב', 'מציבים בתוך הביוב רעלים מצופים בפרפין כדי להגן עליהם מפני רטיבות.', '500 ₪'),
          ('בבית', 'טיפול בחולדות בבית', 'אם זו רק חולדה אחת, סביר להניח שאפשר יהיה ללכוד אותה על המקום בעזרת לוכדן.', '400-800 ₪'),
          ('במטבח', 'הדברת עכברושים במטבח', 'משתמשים במלכודות – אפשר להשאיר מלכודת מאחורי המקרר, וגם באזורים חשודים אחרים בבית.', '400-650 ₪'),
          ('בגג רעפים', 'הדברת חולדות בגג רעפים', 'עדיף לנסות ללכוד אותן. בדרך כלל זה אומר שיש עוד הרבה חולדות בחצר, לכן יתכן שיהיה צריך להדביר גם שם.', '400-1,000 ₪'),
          ('במשרד', 'הדברה נגד חולדות במשרד', 'בדרך כלל <a href="#">הן נמצאות מעל תקרות אקוסטיות</a>. אני יכול להשאיר להן שם מלכודות.', '400-650 ₪'),
          ('במפעל', 'טיפול בחולדות במפעל', 'במקרים כאלה הנגיעות היא לרוב גבוהה מאוד, ורק תיבות האכלה יכולות לעזור.', 'החל מ-500 ₪'),
          ('במחסן', 'הרחקת חולדות ממחסן', 'אפשר להציב מלכודות עם פיתיון – זה יעבוד טוב במחסן קטן. במחסנים גדולים כדאי להעדיף תיבות האכלה.', '400-650 ₪'),
          ('בעסק', 'הדברת עכברושים בעסק', 'השיטה משתנה לפי סוג העסק. במסעדות זה יהיה בעיקר מלכודות, אבל בעסקים שלא קשורים למזון אפשר לפעמים להשתמש גם ברעלים.', '400-850 ₪'),
          ('בבניין', 'הדברת חולדות בבניין', 'הדברה היקפית בעזרת פיתיונות ורעל בתוך תיבות האכלה, כולל הדברה בביוב עם רעלים.', 'החל מ-400 ₪')]
PR = '<div class="pr"><h3>איפה מדבירים חולדות? בחרו וקבלו מחיר</h3><div class="pl">' + ''.join(f'<button type="button" data-i="{i}" aria-pressed="{"true" if i==0 else "false"}">{k}</button>' for i, (k, t, d, p) in enumerate(PRICES)) + '</div><div id="prr" aria-live="polite">' + ''.join(f'<div class="res" data-i="{i}"{"" if i==0 else " hidden"}><b>{p}</b><div><strong>{t}</strong><br>{d}</div></div>' for i, (k, t, d, p) in enumerate(PRICES)) + '</div></div>'
ids = {'הדברת חולדות בזמינות מיידית – שירות בפריסה ארצית רחבה': 's0', 'להכיר את האויב – חולדת החוף והחולדה המצויה': 's1', SEC: 's2', SEC2: 's3',
       'כמה עולה הדברת חולדות?': 's4', 'מה עושים נגד חולדות כך שלא יחזרו?': 's5', 'הזמינו עכשיו מדביר חולדות מורשה – הגעה בדרך כלל עד 30 דקות': 's6'}
first_species = S['להכיר את האויב – חולדת החוף והחולדה המצויה'][0][1].replace('חצרות', '<a href="#">חצרות</a>', 1)
body = render(U, ids, replace={'להכיר את האויב – חולדת החוף והחולדה המצויה': f'<p>{first_species}</p>\n' + SP, SEC: HOW, SEC2: NOSPRAY, 'כמה עולה הדברת חולדות?': PR},
  after={SEC2: form('חולדות אצלכם?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת מדביר חולדות')},
  linkmap={'התקנת שסתום אל-חוזר': 1, 'איך להיפטר מהחולדות': 1})
body += faq(FAQ, 's7', 'שאלות ותשובות לפני הדברה נגד חולדות')
toc = [('s1', 'שני סוגי חולדות'), ('s2', 'איך מדבירים'), ('s3', 'אין ריסוס נגד חולדות'), ('s4', 'מחירון לפי מקום'), ('s5', 'איך מונעים חזרה'), ('s7', 'שאלות נפוצות')]
hero_html = hero('לוכד חולדות', 'הדברת חולדות', 'הדברה בלי ריסוס', 'הדברת חולדות', 'בבית, בחצר, בביוב ובעסק – מחיר מ-400 ₪',
  'חולדות בבית, בחצר או בעסק? אני מאתר את המחילה, בוחר בין לכידה לבין תיבות האכלה נעולות לפי המקום, ודואג שהן לא יחזרו.',
  'cage.jpg', 'חולדה שנלכדה במלכודת כלוב', 470, 700, 'חולדה שנלכדה במלכודת כלוב', cta_wa='📷 שלחו תמונה ואגיד מה לעשות')
sch = schema('doc/הדברת-חולדות', 'הדברת חולדות', desc, [('דף הבית', '/'), ('לוכד חולדות', '/לוכד-חולדות'), ('הדברת חולדות', '/doc/הדברת-חולדות')], FAQ, '2023-06-01', 'cage.jpg')
extra = sib('ממשיכים מכאן', 'עוד על חולדות', [('🌳', 'חולדות בחצר', 'שיטות שבאמת עובדות'), ('🏠', 'חולדות בגג רעפים', 'רעשים בגג'), ('🍽️', 'חולדות בעסק', 'מסעדות, מחסנים ומפעלים'), ('🛡️', 'הרחקת חולדות', 'איטום ומניעה')])
JS = YT_JS + r'''
const sp=k=>{document.querySelectorAll('.plan .pp').forEach(x=>x.hidden=x.dataset.p!==k);document.querySelectorAll('.plan .tb button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.p===k))};
document.querySelectorAll('.plan .tb button').forEach(b=>b.onclick=()=>sp(b.dataset.p));
const pp=i=>{document.querySelectorAll('#prr .res').forEach(r=>r.hidden=r.dataset.i!=i);document.querySelectorAll('.pr .pl button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.i==i))};
document.querySelectorAll('.pr .pl button').forEach(b=>b.onclick=()=>pp(+b.dataset.i));pp(0);
const gr=document.getElementById('gr');document.querySelectorAll('.gal .nav button').forEach(b=>b.onclick=()=>gr.scrollBy({left:(+b.dataset.d)*gr.firstElementChild.getBoundingClientRect().width,behavior:'smooth'}));'''
n = page('/home/claude/mc/design/p-rats/index.html', title='הדברת חולדות בביוב, בבית ובחצר מחיר מ-400 ₪✔️ | הלוכד', desc=desc, css=css, schema_tag=sch, hero=hero_html, body=body, toc=toc, extra_sections=extra, js=JS)
print('ok', n)
