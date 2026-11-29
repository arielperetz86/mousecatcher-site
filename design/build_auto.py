# בונה אוטומטי לערים שנשארו – תוכן ישן + רכיב ייחודי + קטע ייחודי לכל עיר
import sys, re, json
sys.path.insert(0, '/home/claude/mc/design')
from build_nc import *
PAL = [('#1f6f5c', '#f2b705'), ('#3d6fb6', '#e67e22'), ('#8e44ad', '#f2b705'), ('#c0392b', '#1f6f5c'), ('#2c3e50', '#e67e22'), ('#16a085', '#c0392b'), ('#b9770e', '#3d6fb6')]
# גוף ראשון – פעלים נפוצים בעבר ובעתיד
V1 = {'שעשינו': 'שעשיתי', 'עשינו': 'עשיתי', 'ביצענו': 'ביצעתי', 'שביצענו': 'שביצעתי', 'גבינו': 'גביתי', 'שגבינו': 'שגביתי', 'הגענו': 'הגעתי', 'לכדנו': 'לכדתי',
      'תפסנו': 'תפסתי', 'ותפסנו': 'ותפסתי', 'שחררנו': 'שחררתי', 'ושחררנו': 'ושחררתי', 'הצבנו': 'הצבתי', 'פיזרנו': 'פיזרתי', 'קיבלנו': 'קיבלתי', 'היינו': 'הייתי',
      'פתרנו': 'פתרתי', 'מצאנו': 'מצאתי', 'שלחנו': 'שלחתי', 'גרמנו': 'גרמתי', 'שמנו': 'שמתי', 'איתרנו': 'איתרתי', 'והצלחנו': 'והצלחתי', 'הצלחנו': 'הצלחתי',
      'שהכנו': 'שהכנתי', 'ניקינו': 'ניקיתי', 'השארנו': 'השארתי', 'סילקנו': 'סילקתי', 'נתקלנו': 'נתקלתי', 'שנתקלנו': 'שנתקלתי', 'טיפלנו': 'טיפלתי', 'שטיפלנו': 'שטיפלתי',
      'הוזעקנו': 'הוזעקתי', 'הוזמנו': 'הוזמנתי', 'ולכדנו': 'ולכדתי', 'ופינינו': 'ופיניתי', 'פינינו': 'פיניתי', 'אטמנו': 'אטמתי', 'ואטמנו': 'ואטמתי', 'הדברנו': 'הדברתי',
      'שנספק': 'שאספק', 'שנגיע': 'שאגיע', 'נשתמש': 'אשתמש', 'נגיע': 'אגיע', 'ונלכוד': 'ואלכוד', 'נלכוד': 'אלכוד', 'נתפוס': 'אתפוס', 'נציב': 'אציב', 'נבצע': 'אבצע',
      'נדאג': 'אדאג', 'נשחרר': 'אשחרר', 'נחזור': 'אחזור', 'ננסה': 'אנסה', 'נשמח': 'אשמח', 'נמליץ': 'אמליץ', 'נבדוק': 'אבדוק', 'נאתר': 'אאתר', 'נעשה': 'אעשה',
      'אצלנו': 'אצלי', 'אלינו': 'אליי', 'איתנו': 'איתי', 'אותנו': 'אותי', 'מאיתנו': 'ממני', 'שלנו': 'שלי', 'לנו': 'לי', 'בזכותנו': 'בזכותי', 'עבורנו': 'עבורי',
      'הלוכד שלנו': 'הלוכד', 'הלוכדים שלנו': 'הלוכדים שלי', 'אנחנו': 'אני', 'אנו': 'אני', 'עלינו': 'עליי', 'כשאצלנו': 'כשאצלי', 'ונגיע': 'ואגיע'}
APPROVED = [('ב-100%', 'עד הסוף'), ('100% הצלחה', 'הצלחה'), ('תוך 30 דקות', 'בדרך כלל עד 30 דקות'), ('תוך חצי שעה', 'בדרך כלל עד חצי שעה'),
            ('24/6 ביממה', '24/6'), ('כל שעות היממה', 'שישה ימים בשבוע, בכל שעה'), ('בכל שעות היממה', '24/6'), ('ש"ח', '₪'), ('שירות ות', 'שירות'), ('ע בורה', 'עבורה'), ('המסת ור', 'המסתור')]
# פעלי הווה ברבים אחרי "אני" – מתקנים אחרי ההמרה
PRES = {'אני מציעים': 'אני מציע', 'אני עושים': 'אני עושה', 'אני משתמשים': 'אני משתמש', 'אני מגיעים': 'אני מגיע', 'אני יודעים': 'אני יודע', 'אני ממליצים': 'אני ממליץ',
        'אני מעדיפים': 'אני מעדיף', 'אני מספקים': 'אני מספק', 'אני זמינים': 'אני זמין', 'אני מקפידים': 'אני מקפיד', 'אני מבטיחים': 'אני מבטיח', 'אני דואגים': 'אני דואג',
        'אני לוכדים': 'אני לוכד', 'אני מציבים': 'אני מציב', 'אני פועלים': 'אני פועל', 'אני מטפלים': 'אני מטפל', 'אני נותנים': 'אני נותן', 'אני מכירים': 'אני מכיר',
        'אני שולחים': 'אני שולח', 'אני מבצעים': 'אני מבצע', 'אני תמיד מעדיפים': 'אני תמיד מעדיף', 'אני מתחייבים': 'אני מתחייב', 'אני גאים': 'אני גאה', 'אני פה': 'אני פה'}
PAST = 'קראנו עבדנו הגענו זיהינו חזרנו גילינו איתרנו הצבנו אספנו המלצנו הוצאנו מצאנו השתמשנו חיכינו הבטחנו טיפלנו פתחנו בדקנו פעלנו החזרנו חשדנו סייענו פרסנו יכולנו הוזעקנו סיפקנו קיבלנו עקבנו הגענו העברנו הדרכנו הסברנו הדברנו לקחנו נכשלנו הנחנו הבאנו הצמדנו באנו וידאנו שמנו ביצענו לכדנו תפסנו שחררנו פיזרנו פתרנו שלחנו גרמנו הכנו ניקינו השארנו סילקנו נתקלנו עשינו גבינו אטמנו פינינו הצלחנו היינו הוזמנו'.split()
POSS = {'מטעמנו': 'מטעמי', 'דרכנו': 'דרכי', 'אמינותנו': 'אמינותי', 'עצמנו': 'עצמי', 'בידינו': 'בידיי', 'עבודתנו': 'עבודתי', 'ברשותנו': 'ברשותי', 'יכולתנו': 'יכולתי', 'הבנו': 'הבנתי', 'ניסיוננו': 'הניסיון שלי'}
PART = {'צריכים': 'צריך', 'אוהבים': 'אוהב', 'יודעים': 'יודע', 'זמינים': 'זמין', 'עושים': 'עושה', 'רוצים': 'רוצה', 'גאים': 'גאה', 'שמחים': 'שמח', 'יכולים': 'יכול', 'נותנים': 'נותן', 'עונים': 'עונה'}
GX2 = [(' 100% הצלחה✔️', ''), (' 100% הצלחה✔', ''), (' וללא הפסקה – גם בסופי שבוע ובחגים, כך שאצלנו', ', כך שאצלי'), ('כשנגיע אליכם', 'כשאגיע אליכם'), ('ונכיר אותן גם לכם ואף נזהה', 'ואכיר לכם אותן, ואף אזהה'), ('ומתכננים את אסטרט', 'ומתכנן את אסטרט'), (' – רק אני יכול', ''), ('את המחיר הזול ביותר', 'מחיר הוגן'), ('ל-100% הצלחה', 'להצלחה'), ('עם 100% הצלחה', 'בהצלחה'), (' - 100% הצלחה!', ''), (' 100%]', ']'), ('הצלחה מובטחת', 'טיפול עד הסוף'), ('בשבת בערב קיבלתי', 'במוצאי שבת קיבלתי'), ('שיחת טלפון שקיבלתי ביום שבת בבוקר', 'שיחת טלפון שקיבלתי בבוקר'), (' ובסופי שבוע', ''), (' או בסופי שבוע', ''), ('וגם סופי שבוע ובחגים', 'וגם בחגים'), ('במרחק 5 דקות מכם', 'קרוב אליכם'), ('הצלחה מובטחת!', 'מטפל עד הסוף'), ('במחיר הזול ביותר בעיר', 'במחיר הוגן'), ('רק אצלי – ', 'אצלי – '), (' – החברה מס\' 1 בלכידת עכברים בכל העיר!', '.'), ('24/6 7 ימים ביממה', '24/6'), ('ואני בחברת הלוכד נשלח', 'ואני אשלח'), ('שאני בחברת הלוכד ביצעתי', 'שביצעתי'), ('ואני נתאים', 'ואני אתאים'), ('ונשמח לענות', 'ואשמח לענות'), ('נשמח', 'אשמח'), ('שתפסנו', 'שתפסתי'), (' , ', ', '), (' .', '.'), ('  ', ' ')]
def first_person(x):
    x = re.sub(r'(?<![\u05d0-\u05ea])(ו|ש|וש|כש|ה)?(' + '|'.join(PAST) + r')(?![\u05d0-\u05ea])', lambda m: (m.group(1) or '') + m.group(2)[:-2] + 'תי', x)
    for a, b in POSS.items(): x = re.sub(r'(?<![\u05d0-\u05ea])(ו|ש|כש|ה)?' + a + r'(?![\u05d0-\u05ea])', lambda m: (m.group(1) or '') + b, x)
    x = re.sub(r'(?<![\u05d0-\u05ea])(ו|ש|וש|כש)?(אנחנו|אנו)(?![\u05d0-\u05ea])', lambda m: (m.group(1) or '') + 'אני', x)
    for a, b in sorted(V1.items(), key=lambda t: -len(t[0])):
        x = re.sub(r'(?<![א-ת])' + re.escape(a) + r'(?![א-ת])', b, x)
    for a, b in PRES.items(): x = x.replace(a, b)
    x = re.sub(r'(אני (?:תמיד |גם |לא |כבר |רק )?)(מ[\u05d0-\u05ea]{2,})ים(?![\u05d0-\u05ea])', lambda m: m.group(1) + m.group(2)[:-1] + {'כ':'ך','מ':'ם','נ':'ן','פ':'ף','צ':'ץ'}.get(m.group(2)[-1], m.group(2)[-1]), x)
    x = re.sub(r'(אני (?:תמיד |גם |לא |כבר |רק )?)(' + '|'.join(PART) + r')(?![\u05d0-\u05ea])', lambda m: m.group(1) + PART[m.group(2)], x)
    return x
def price_fix(c):
    t = re.sub(r'<[^>]+>', '', c).replace('&quot;', '"').replace('\u05f4', '"').replace('\xa0', ' ').replace(',', '')
    t = re.sub(r'ש"\s*ח', 'ש"ח', t)
    if not re.search(r'\d{2,}\s*(₪|ש"ח|שח|שקל)', t): return c
    n = [int(x) for x in re.findall(r'\d{2,}', t)]
    if len(n) >= 2 and re.search(r'\d\s*[-–]\s*\d', t):
        lo = max(n[0], 400); hi = max(n[1], lo + 100); return f'{lo:,}–{hi:,}\u00a0₪'
    return f'החל\u00a0מ-{max(n[0], 400):,}\u00a0₪'
def short(x): return len(x) < 48 and not x.rstrip().endswith(('.', '!', ':'))
def find_table(r):
    for j in range(len(r) - 5):
        if short(r[j]) and short(r[j + 1]) and short(r[j + 2]):
            return j
    return None
CASE_CSS = {
 'ticket': '.cs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0}.cs article{position:relative;background:#fff;border:3px solid var(--ink);border-radius:18px;padding:16px 18px 16px 110px}.cs article::after{content:"";position:absolute;left:92px;top:12px;bottom:12px;border-left:3px dashed var(--line)}.cs h3{font:800 17px Rubik;margin:0 0 6px}.cs p{margin:4px 0;font-size:15px;line-height:1.6}.cs .pr{position:absolute;left:12px;top:50%;transform:translateY(-50%);width:72px;text-align:center;font:900 19px Rubik;color:var(--c1)}@media(max-width:640px){.cs{grid-template-columns:1fr}.cs article{padding:16px 16px 56px}.cs article::after{display:none}.cs .pr{top:auto;bottom:12px;transform:none;left:16px;width:auto;font-size:17px}}',
 'tline': '.cs{border-inline-start:4px solid var(--c1);margin:16px 0;padding-inline-start:22px}.cs article{position:relative;margin:0 0 16px;background:#fff;border:2px solid var(--ink);border-radius:16px;padding:14px 16px}.cs article::before{content:"";position:absolute;right:-33px;top:18px;width:18px;height:18px;border-radius:50%;background:var(--c2);border:3px solid var(--ink)}.cs h3{font:800 17px Rubik;margin:0 0 6px}.cs p{margin:4px 0;font-size:15px;line-height:1.6}.cs .pr{display:inline-block;margin-top:6px;font:800 15px Rubik;background:var(--c2);border:2px solid var(--ink);border-radius:999px;padding:2px 12px}',
 'grid': '.cs{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:16px 0}.cs article{background:#fff;border:2px solid var(--ink);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}.cs h3{margin:0;padding:10px 14px;font:800 16px Rubik;background:var(--c1);color:#fff}.cs p{margin:0;padding:8px 14px;font-size:15px;line-height:1.6}.cs .pr{margin-top:auto;padding:10px 14px;border-top:2px dashed var(--line);font:900 20px Rubik;color:var(--c1)}',
 'acc': '.cs{margin:16px 0;display:grid;gap:8px}.cs details{border:3px solid var(--ink);border-radius:14px;background:#fff}.cs summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:10px;align-items:center;padding:12px 16px;font:800 16.5px Rubik}.cs summary::-webkit-details-marker{display:none}.cs summary b{flex:none;background:var(--c2);border:2px solid var(--ink);border-radius:10px;padding:2px 10px;font:900 15px Rubik}.cs summary::after{content:"פרטים +";flex:none;font:700 13px Rubik;color:var(--c1)}.cs details[open] summary::after{content:"סגירה −"}.cs p{margin:0;padding:0 16px 12px;font-size:15px;line-height:1.65}',
 'table': '.tw{overflow-x:auto;margin:16px 0}.ct{width:100%;min-width:560px;border-collapse:separate;border-spacing:0;border:3px solid var(--ink);border-radius:16px;overflow:hidden;background:#fff;font-size:15px}.ct th{background:var(--c1);color:#fff;font:700 15px Rubik;padding:10px;text-align:right}.ct td{padding:10px;border-top:1px solid var(--line);border-inline-start:1px solid var(--line);vertical-align:top;line-height:1.6}.ct td:last-child{font:800 16px Rubik;white-space:nowrap}.ct tr:nth-child(even) td{background:#faf7f0}'}
PRICE = re.compile(r'^\s*(ס"ה מחיר\s*|מחיר\s*)?[\d,]+\s*₪')
def ncols(cells):
    idx = [i for i, c in enumerate(cells) if PRICE.match(c)]
    if len(idx) >= 2:
        d = idx[1] - idx[0]
        if d in (3, 4) and all(b - a == d for a, b in zip(idx, idx[1:])): return d
    return 3
def cases(cells, design, hdr):
    nc = ncols(cells)
    rows_ = [cells[i:i + nc] for i in range(0, len(cells) - len(cells) % nc, nc)]
    rows_ = [[r[0], ' '.join(f'<span class="cl">{y}</span>' if nc == 4 else y for y in r[1:-1]), price_fix(r[-1])] for r in rows_]
    if nc == 4: hdr = ['המקרה', ' / '.join(hdr[:2]), hdr[2]]
    if not any(PRICE.match(r[-1]) for r in rows_):
        return f'<div class="tw"><table class="ct ct2"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in hdr) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows_) + '</tbody></table></div>\n'
    if design == 'table':
        return f'<div class="tw"><table class="ct"><thead><tr>' + ''.join(f'<th>{h}</th>' for h in hdr) + '</tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows_) + '</tbody></table></div>\n'
    if design == 'acc':
        return '<div class="cs">' + ''.join(f'<details><summary>{a}<b>{c}</b></summary><p>{b}</p></details>' for a, b, c in rows_) + '</div>\n'
    return '<div class="cs">' + ''.join(f'<article><h3>{a}</h3><p>{b}</p><p class="pr">{c}</p></article>' for a, b, c in rows_) + '</div>\n'
# רכיבים לקטע הייחודי
def comp(kind, items, k):
    if kind == 'cards':
        return '<div class="k-cards">' + ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in items) + '</div>', '.k-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px;margin:16px 0}.k-cards>div{background:#fff;border:2px solid var(--ink);border-radius:16px;padding:14px 16px;border-inline-start:10px solid var(--c1)}.k-cards>div:nth-child(even){border-inline-start-color:var(--c2)}.k-cards h3{font:800 17px Rubik;margin:0 0 6px}.k-cards p{margin:0;font-size:15.5px;line-height:1.65}', ''
    if kind == 'steps':
        return '<div class="k-steps">' + ''.join(f'<div><span>{i + 1:02d}</span><h3>{t}</h3><p>{p}</p></div>' for i, (t, p) in enumerate(items)) + '</div>', '.k-steps{display:grid;gap:10px;margin:16px 0}.k-steps>div{display:grid;grid-template-columns:60px 1fr;gap:2px 14px;border:3px solid var(--ink);border-radius:18px;padding:14px;background:#fff}.k-steps span{grid-row:span 2;font:900 28px Rubik;color:var(--c1);align-self:center;text-align:center}.k-steps h3{margin:0;font:800 17.5px Rubik}.k-steps p{margin:0;font-size:15.5px;line-height:1.65}', ''
    if kind == 'tline':
        return '<ol class="k-tl">' + ''.join(f'<li><b>{t}</b><span>{p}</span></li>' for t, p in items) + '</ol>', '.k-tl{list-style:none;margin:16px 0;padding:0;display:grid;grid-template-columns:repeat(' + str(len(items)) + ',1fr);gap:0;counter-reset:t}.k-tl li{counter-increment:t;position:relative;padding:52px 10px 0;text-align:center}.k-tl li::before{content:counter(t);position:absolute;top:0;right:50%;transform:translateX(50%);width:40px;height:40px;border-radius:12px;background:var(--c1);color:#fff;display:grid;place-items:center;font:900 17px Rubik;z-index:1}.k-tl li::after{content:"";position:absolute;top:18px;right:50%;width:100%;border-top:4px solid var(--c2)}.k-tl li:last-child::after{display:none}.k-tl b{display:block;font:800 16px Rubik}.k-tl span{display:block;font-size:14.5px;line-height:1.55;color:var(--mute);margin-top:4px}@media(max-width:700px){.k-tl{grid-template-columns:1fr}.k-tl li{padding:0 54px 14px 0;text-align:right}.k-tl li::before{right:0;transform:none}.k-tl li::after{top:42px;right:18px;width:0;height:calc(100% - 42px);border-top:0;border-right:4px solid var(--c2)}}', ''
    if kind == 'tabs':
        b = ''.join(f'<button type="button" role="tab" aria-selected="{str(i == 0).lower()}" data-x="{k}{i}">{t}</button>' for i, (t, p) in enumerate(items))
        pnl = ''.join(f'<div class="k-tp" data-p="{k}{i}"{"" if i == 0 else " hidden"}><p>{p}</p></div>' for i, (t, p) in enumerate(items))
        return f'<div class="k-tabs" role="tablist">{b}</div>{pnl}', '.k-tabs{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0}.k-tabs button{font:700 15.5px Rubik;border:2px solid var(--ink);border-radius:12px;padding:10px 14px;background:#fff;cursor:pointer}.k-tabs button[aria-selected=true]{background:var(--c1);color:#fff}.k-tp{border:3px solid var(--ink);border-radius:16px;padding:14px 16px;margin:10px 0 16px;background:#fff;border-top:10px solid var(--c2)}.k-tp p{margin:0;line-height:1.75}', "document.querySelectorAll('.k-tabs button').forEach(b=>b.addEventListener('click',()=>{const g=b.parentNode;g.querySelectorAll('button').forEach(x=>x.setAttribute('aria-selected',x===b));document.querySelectorAll('.k-tp').forEach(p=>p.hidden=p.dataset.p!==b.dataset.x)}));"
    if kind == 'acc':
        return '<p class="k-hint">לחצו על כל שאלה כדי לפתוח את התשובה:</p><div class="k-acc">' + ''.join(f'<details><summary>{t}</summary><p>{p}</p></details>' for t, p in items) + '</div>', '.k-hint{font:700 15px Rubik;color:var(--c1);margin:8px 0 0}.k-acc{display:grid;gap:8px;margin:10px 0 16px}.k-acc details{border:2px solid var(--ink);border-radius:14px;background:#fff}.k-acc summary{cursor:pointer;list-style:none;padding:12px 16px;font:800 16.5px Rubik;display:flex;justify-content:space-between;gap:10px}.k-acc summary::-webkit-details-marker{display:none}.k-acc summary::after{content:"+";flex:none;width:28px;height:28px;border-radius:50%;background:var(--c2);border:2px solid var(--ink);display:grid;place-items:center;font:900 16px Rubik}.k-acc details[open] summary::after{content:"−"}.k-acc p{margin:0;padding:0 16px 14px;line-height:1.7}', ''
    if kind == 'compare':
        (ta, la), (tb, lb) = items
        col = lambda t, L: f'<div><h3>{t}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in L) + '</ul></div>'
        return f'<div class="k-cmp">{col(ta, la)}{col(tb, lb)}</div>', '.k-cmp{display:grid;grid-template-columns:1fr 1fr;gap:0;margin:16px 0;border:3px solid var(--ink);border-radius:18px;overflow:hidden;background:#fff}.k-cmp>div{padding:14px 18px}.k-cmp>div+div{border-inline-start:3px solid var(--ink);background:#faf7f0}.k-cmp h3{margin:0 0 8px;font:800 18px Rubik;color:var(--c1)}.k-cmp>div+div h3{color:var(--c2)}.k-cmp ul{margin:0;padding-inline-start:20px}.k-cmp li{margin:7px 0;line-height:1.6}@media(max-width:620px){.k-cmp{grid-template-columns:1fr}.k-cmp>div+div{border-inline-start:0;border-top:3px solid var(--ink)}}', ''
    if kind == 'quiz':
        import illus
        qs, yes, no = items
        th = max(1, len(qs) // 2)
        return illus.scan(qs, [[0, 'כנראה שאין מכרסם כרגע', no], [th, 'כנראה שיש מכרסם בבית', yes]]), '', ''
    if kind == 'meter':
        return '<div class="k-met">' + ''.join(f'<div><b>{t}</b><div class="m"><span style="width:{w}%"></span></div><small>{p}</small></div>' for t, w, p in items) + '</div>', '.k-met{border:3px solid var(--ink);border-radius:18px;background:#fff;padding:14px 16px;margin:16px 0;display:grid;gap:12px}.k-met>div{display:grid;grid-template-columns:170px 1fr;gap:4px 14px;align-items:center}.k-met b{grid-row:span 2;font:800 16px Rubik}.k-met .m{height:16px;border:2px solid var(--ink);border-radius:999px;overflow:hidden;background:#eee}.k-met .m span{display:block;height:100%;background:var(--c1)}.k-met small{font-size:14px;color:var(--mute)}@media(max-width:560px){.k-met>div{grid-template-columns:1fr}.k-met b{grid-row:auto}}', ''
    if kind == 'pick':
        b = ''.join(f'<button type="button" aria-pressed="{str(i == 0).lower()}" data-x="{k}{i}">{t}</button>' for i, (t, h3, p) in enumerate(items))
        pn = ''.join(f'<div class="k-pa" data-p="{k}{i}"{"" if i == 0 else " hidden"}><h3>{h3}</h3><p>{p}</p></div>' for i, (t, h3, p) in enumerate(items))
        return f'<div class="k-pick">{b}</div>{pn}', '.k-pick{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin:16px 0 0}.k-pick button{font:700 15px Rubik;border:2px solid var(--ink);border-radius:14px;padding:12px 10px;background:#fff;cursor:pointer;line-height:1.4}.k-pick button[aria-pressed=true]{background:var(--c2)}.k-pa{border:3px solid var(--ink);border-radius:16px;padding:14px 16px;margin:10px 0 16px;background:#fff;box-shadow:5px 5px 0 var(--c1)}.k-pa h3{margin:0 0 6px;font:800 18px Rubik}.k-pa p{margin:0;line-height:1.7}', "document.querySelectorAll('.k-pick button').forEach(b=>b.addEventListener('click',()=>{b.parentNode.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('.k-pa').forEach(p=>p.hidden=p.dataset.p!==b.dataset.x)}));"
    if kind == 'months':
        return '<div class="k-mo">' + ''.join(f'<div><h3>{t}</h3><p>{p}</p></div>' for t, p in items) + '</div>', '.k-mo{display:grid;grid-template-columns:repeat(' + str(len(items)) + ',1fr);gap:0;margin:16px 0;border:3px solid var(--ink);border-radius:18px;overflow:hidden;background:#fff}.k-mo>div{padding:14px}.k-mo>div+div{border-inline-start:2px solid var(--ink)}.k-mo h3{margin:-14px -14px 10px;padding:8px 14px;background:var(--c1);color:#fff;font:800 16px Rubik}.k-mo>div:nth-child(even) h3{background:var(--c2);color:var(--ink)}.k-mo p{margin:0;font-size:15px;line-height:1.6}@media(max-width:760px){.k-mo{grid-template-columns:1fr}.k-mo>div+div{border-inline-start:0;border-top:2px solid var(--ink)}}', ''
    if kind == 'slider':
        lab, opts = items
        h = f'<div class="k-sl"><label for="ks">{lab}</label><input id="ks" dir="rtl" type="range" min="0" max="{len(opts) - 1}" value="0"><div class="ls">' + ''.join(f'<span>{o[0]}</span>' for o in opts) + '</div><p id="kst" aria-live="polite"></p></div>'
        js = f"const T={json.dumps([o[1] for o in opts], ensure_ascii=False)};const s=document.getElementById('ks'),t=document.getElementById('kst');const f=()=>t.textContent=T[s.value];s.addEventListener('input',f);f();"
        return h, '.k-sl{border:3px solid var(--ink);border-radius:18px;padding:16px;margin:16px 0;background:#f7f3ea}.k-sl label{display:block;font:800 17px Rubik;margin-bottom:10px}.k-sl input{width:100%;accent-color:var(--c1)}.k-sl .ls{display:flex;justify-content:space-between;font:600 14px Assistant;color:var(--mute);gap:6px}.k-sl p{margin:12px 0 0;padding:12px;border-radius:12px;background:#fff;border:2px solid var(--ink);font:700 16px Rubik}', js
    raise ValueError(kind)
LINKS = ['תיבות האכלה', 'גג רעפים', 'מלכודת כלוב', 'שסתום אל חוזר', 'מדביר חולדות', 'הדברת עכברים', 'מלכודת דבק', 'גללים', 'לוכדן', 'הדברת חולדות', 'מלכודות קפיץ']
HEROS = ['', '.ph{background:linear-gradient(160deg,var(--ink) 0 70%,var(--c1) 70%)}', '.ph h1{border-bottom:6px solid var(--c2);display:inline-block;padding-bottom:4px}', '.ph .kicker{background:var(--c2);color:var(--ink);padding:3px 12px;border-radius:999px}']
STOP = {'עד', 'של', 'את', 'על', 'עם', 'מה', 'כדי', 'אם', 'או', 'כמה', 'גם', 'ולא', 'לא', 'כאשר', 'כי', 'ואיך', 'איך', 'ומה', 'למה', 'זה', 'הם', 'אותם', 'שלהם', 'מכם', 'לכם', 'אצלכם', 'בעיר', 'ב', 'ו', 'ל', 'מ'}
def tlabel(t, city):
    x = re.sub(r'[?!:]', '', t)
    x = re.sub(r'(לוכד|לכידת|הדברת|מדביר)\s+(עכברים|חולדות|מכרסמים)(\s+וחולדות|\s+ועכברים)?\s*ב' + re.escape(city.replace('קריית', 'קרית')) + '|' + r'(לוכד|לכידת|הדברת|מדביר)\s+(עכברים|חולדות|מכרסמים)(\s+וחולדות|\s+ועכברים)?\s*ב' + re.escape(city), ' ', x)
    parts = [p.strip() for p in re.split(r'\s[–-]\s', x) if p.strip()]
    x = max(parts, key=lambda p: len(p.split())) if parts else t
    w = [y for y in x.split() if y not in ('ב' + city,)][:4]
    while w and (w[-1] in STOP or len(w[-1]) < 2): w.pop()
    while w and w[0] in STOP: w.pop(0)
    return ' '.join(w) or ' '.join(t.split()[:3])
TOPIC = [(r'באילו מקרים|מתי מזמינים|מתי להזמין|מתי כדאי', 'מתי להזמין'), (r'שאלות|תשובות', 'שאלות ותשובות'), (r'מחיר|עולה|עלות|יעלה', 'כמה זה עולה'), (r'דוגמאות|מקרים|שביצעתי|טיפלתי|שבוצעו', 'מקרים מהשטח'), (r'מקרר', 'עכבר מאחורי המקרר'),
         (r'צואת|קקי|גללים', 'גללים וסימנים'), (r'מקלט', 'חולדות במקלט'), (r'גג רעפים', 'מכרסמים בגג רעפים'), (r'ביוב', 'חולדות מהביוב'), (r'רב קומות|בבניין', 'מכרסמים בבניין'),
         (r'מסעדה', 'חולדה במסעדה'), (r'בחצר', 'עכבר בחצר'), (r'ריסוס', 'ריסוס – כן או לא'), (r'מלכודות', 'סוגי מלכודות'), (r'מסתתרים|מתחבאים|מסתור|להתחבא|נמצאים|יחפש|תמצאו', 'איפה הם מסתתרים'),
         (r'סימנים|יודעים|לזהות|לדעת|תדעו|זהה', 'איך מזהים'), (r'מכת', 'מכת מכרסמים'), (r'למנוע|מניעת', 'איך מונעים'), (r'עדיף|או ללכוד|או הדברה|לכידה מול|הדברת או', 'לכידה או הדברה'),
         (r'רעל|פיתיון מורעל', 'הדברה ברעל'), (r'בוחרים|לבחור|בחירת|דגש|המלצות', 'איך בוחרים לוכד'), (r'מתי|באילו מקרים|בהקדם', 'מתי להזמין'), (r'לילה|24/6|זמינ|בכל שעה|בשעות', 'זמינות 24/6'),
         (r'מושך|מגיעים|נכנסים|סיבות|לשהות', 'למה הם מגיעים'), (r'שלבי|תהליך|שיטות|מתבצע|תופס|לוכדים|יפתור|מבצע|פועל|לפעול|עושה', 'איך אני עובד'), (r'לבד|מקצוען|ולא לבצע', 'למה לא לבד'),
         (r'הבדל|ההבדל', 'עכבר או חולדה'), (r'כולל השירות', 'מה כולל השירות')]
def tlabel(t, city, seen=None):
    for p, lab in TOPIC:
        if re.search(r'(?<![\u05d0-\u05ea])[והשכבלמ]?(?:' + p + r')(?![\u05d0-\u05ea])', t) and (seen is None or lab not in seen): return lab
    x = re.sub(r'[?!:–-]', ' ', t)
    for v in (city, city.replace('קריית', 'קרית')): x = x.replace('ב' + v, ' ')
    w = [y for y in x.split() if y not in ('לוכד', 'לכידת', 'הדברת', 'מדביר', 'עכברים', 'חולדות', 'מכרסמים', 'וחולדות', 'ועכברים')]
    while w and w[-1] in STOP: w.pop()
    return ' '.join(w[:4]) or 'פרטים נוספים'
def build(n, cfg):
    slug = 'לוכד-עכברים-ב' + cfg['slug']; U = '/doc/' + slug; city = cfg['city']; DIR = 'c-' + cfg['dir']
    c1, c2 = PAL[n % len(PAL)]
    head, S, FAQ = old(slug, APPROVED + list(cfg.get('x', [])), drop=tuple(cfg.get('drop', ())))
    S = [(first_person(t), [first_person(x) for x in r if x.strip()]) for t, r in S]
    FAQ = [(first_person(q), re.sub(r'(?<![\d,.])([1-3]\d\d)(\s?₪)', r'400\2', first_person(' '.join(a.split())))) for q, a in FAQ]
    for a, b in GX2 + list(cfg.get('x2', [])):
        S = [(t.replace(a, b), [x.replace(a, b) for x in r]) for t, r in S]
    imgs(DIR, [])
    used = set(); B = ''; toc = []; css = BASE_NC + NOIMG_CSS + f':root{{--c1:{c1};--c2:{c2}}}\n' + HEROS[n % len(HEROS)] + '\n'; js = ''
    design = ['ticket', 'tline', 'grid', 'acc', 'table'][n % 5]
    spec_at = cfg.get('at', max(1, len(S) // 2)); form_at = cfg.get('form', 2 if len(S) > 3 else 1)
    faq_h = None
    for i, (t, r) in enumerate(S):
        if i == len(S) - 1 and FAQ and ('שאלות' in t or 'תשובות' in t):
            faq_h = t; continue
        B += f'<h2 id="s{i}">{t}</h2>\n'
        j = find_table(r) if cfg.get('tbl', True) else None
        if j is not None and len(r) - j >= 6:
            hdr = r[j:j + 3]; cells = r[j + 3:]; tail = []
            while cells and len(cells) % 3 and len(cells[-1]) > 60: tail.insert(0, cells.pop())
            nc = ncols(cells)
            while cells and len(cells) % nc and len(cells[-1]) > 60: tail.insert(0, cells.pop())
            B += rows(r[:j]) + cases(cells, design, hdr) + rows(tail); css += CASE_CSS[design] + CASE_CSS['table'] + '.cl{display:block;margin-top:4px}.ct2 td:last-child{font:inherit;white-space:normal}\n'
        else:
            body = rows(r)
            if i > 0:
                for ln in LINKS:
                    if ln not in used and ln in body and len(used) < 3 and f'>{ln}<' not in body:
                        body = re.sub(r'(<p>[^<]*?)(?<![א-ת])' + re.escape(ln) + r'(?![א-ת])', lambda m: m.group(1) + f'<a href="#">{ln}</a>', body, count=1)
                        if f'<a href="#">{ln}</a>' in body: used.add(ln)
            B += body
        if i > 0: toc.append((f's{i}', tlabel(t, city, {l for _, l in toc})))
        if i == form_at: B += form(f'צריכים לוכד ב{city}?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', f'הזמנת לוכד עכברים ב{city}')
        if i == spec_at:
            sp = cfg['sp']; h, c, j2 = comp(sp['kind'], sp['items'], 'z')
            B += f'<h2 id="sx">{sp["h"]}</h2>\n' + ''.join(P(p) for p in sp['p']) + h + '\n' + (P(sp['after']) if sp.get('after') else '')
            css += c + '\n'; js += j2; toc.append(('sx', sp['toc']))
    if FAQ: B += faq(FAQ, 'sq', faq_h or f'שאלות ותשובות על לוכד עכברים ב{city}'); toc.append(('sq', 'שאלות ותשובות'))
    B += f'<p>מפגע ציבורי, כמו פח עירוני שגולש או בור ביוב פתוח, מדווחים למוקד העירוני של {cfg.get("muni", "העירייה")} בטלפון 106.</p>\n' if cfg.get('muni') else ''
    if cfg.get('url'): B += f'<p>קישורים רלוונטיים: <a href="{cfg["url"]}" rel="noopener" target="_blank">אתר {cfg.get("muni_name", "העירייה")}</a>.</p>\n'
    B = re.sub(r'(?<![\d,.])([1-3]\d\d)(\s?₪)', r'400\2', B)
    desc = first_person(head[2]).replace('מזמינים רק דרך הלוכד!', 'מזמינים דרך הלוכד.')
    hero_html = hero_noimg(f'לוכד עכברים ב{city}', 'לוכד עכברים וחולדות', f'לוכד עכברים ב{city}', cfg['sub'], cfg['lead'])
    sch = schema('doc/' + slug, f'לוכד עכברים ב{city}', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), (f'לוכד עכברים ב{city}', U)], FAQ, '2023-06-01', 'yehuda.jpg')
    extra = sib(cfg['region'], f'לוכד עכברים ביישובים ליד {city}', [('', x, f'לוכד עכברים ב{x}') for x in cfg['near']])
    title = re.sub(r'מ-([1-3]\d\d) ₪', 'מ-400 ₪', first_person(head[0].strip())) + ' | הלוכד'
    page(D0 + DIR + '/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc[:9], extra_sections=extra, js=js)
    return D0 + DIR + '/index.html'

# ===== עמודי נושא (לא ערים) =====
from oldx import extract as _extract
def old_url(url, extra=(), drop=()):
    o, f = _extract(url)
    head = o[0].split(' | ')[1:]
    secs = []; cur = None
    for ln in o[1:]:
        m = re.match(r'(h1|h2|h3|p): (.*)', ln)
        if not m: continue
        t, x = m.groups(); x = fx(x, list(APPROVED) + list(extra))
        if t == 'h1': continue
        if t == 'h2': cur = [x, []]; secs.append(cur)
        elif cur is not None and not any(d_ in x for d_ in drop): cur[1].append(x)
    faqs = [(fx(q, extra), fx(a, extra)) for q, a in (l.split('|')[2:4] for l in f)]
    return [fx(h, extra) for h in head], secs, faqs
def build_topic(n, cfg):
    url = cfg['url']; DIR = 'p-' + cfg['dir']; c1, c2 = PAL[(n + 3) % len(PAL)]
    head, S, FAQ = old_url(url, cfg.get('x', []), cfg.get('drop', ()))
    S = [(first_person(t), [first_person(x) for x in r if x.strip()]) for t, r in S]
    FAQ = [(first_person(q), re.sub(r'(?<![\d,.])([1-3]\d\d)(\s?₪)', r'400\2', first_person(' '.join(a.split())))) for q, a in FAQ]
    for a, b in GX2 + list(cfg.get('x2', [])):
        S = [(t.replace(a, b), [x.replace(a, b) for x in r]) for t, r in S]
    imgs(DIR, [])
    used = set(); B = ''; toc = []; js = ''
    css = BASE_NC + NOIMG_CSS + f':root{{--c1:{c1};--c2:{c2}}}\n' + HEROS[(n + 1) % len(HEROS)] + '\n'
    design = ['grid', 'acc', 'table', 'ticket', 'tline'][n % 5]
    spec_at = cfg.get('at', max(1, len(S) // 2)); form_at = cfg.get('form', 2 if len(S) > 3 else 1); faq_h = None
    for i, (t, r) in enumerate(S):
        if i == len(S) - 1 and FAQ and ('שאלות' in t or 'תשובות' in t): faq_h = t; continue
        B += f'<h2 id="s{i}">{t}</h2>\n'
        j = find_table(r) if cfg.get('tbl', True) else None
        if j is not None and len(r) - j >= 6:
            hdr = r[j:j + 3]; cells = r[j + 3:]; tail = []; nc = ncols(cells)
            while cells and len(cells) % nc and len(cells[-1]) > 60: tail.insert(0, cells.pop())
            B += rows(r[:j]) + cases(cells, design, hdr) + rows(tail); css += CASE_CSS[design] + CASE_CSS['table'] + '.cl{display:block;margin-top:4px}.ct2 td:last-child{font:inherit;white-space:normal}\n'
        else:
            body = rows(r)
            if i > 0:
                for ln in LINKS:
                    if ln not in used and ln in body and len(used) < 3 and ln not in cfg.get('nolink', ()):
                        nb = re.sub(r'(<p>[^<]*?)(?<![א-ת])' + re.escape(ln) + r'(?![א-ת])', lambda m: m.group(1) + f'<a href="#">{ln}</a>', body, count=1)
                        if nb != body: body = nb; used.add(ln)
            B += body
        if i > 0: toc.append((f's{i}', tlabel(t, '___', {l for _, l in toc})))
        if i == form_at: B += form(cfg.get('form_t', 'צריכים לוכד?'), 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד')
        if i == spec_at and cfg.get('sp'):
            sp = cfg['sp']; h, c, j2 = comp(sp['kind'], sp['items'], 'z')
            B += f'<h2 id="sx">{sp["h"]}</h2>\n' + ''.join(P(p) for p in sp['p']) + h + '\n' + (P(sp['after']) if sp.get('after') else '')
            css += c + '\n'; js += j2; toc.append(('sx', sp['toc']))
    if FAQ: B += faq(FAQ, 'sq', faq_h or 'שאלות ותשובות'); toc.append(('sq', 'שאלות ותשובות'))
    B = re.sub(r'(?<![\d,.])([1-3]\d\d)(\s?₪)', r'400\2', B)
    desc = first_person(head[2]).replace('מזמינים רק דרך הלוכד!', 'מזמינים דרך הלוכד.')
    for a, b in GX2: desc = desc.replace(a, b); head[0] = head[0].replace(a, b)
    h1 = cfg['h1']
    hero_html = hero_noimg(h1, cfg.get('kicker', 'לוכד עכברים וחולדות'), h1, cfg['sub'], cfg['lead']).replace('<a href="#">אזורי שירות</a>', f'<a href="#">{cfg.get("crumb", "שירותים")}</a>')
    slug = url.lstrip('/')
    sch = schema(slug, h1, desc, [('דף הבית', '/'), (cfg.get('crumb', 'שירותים'), '/' + cfg.get('crumb', 'שירותים')), (h1, url)], FAQ, '2023-06-01', 'yehuda.jpg')
    extra = sib(cfg.get('rk', 'ממשיכים מכאן'), cfg.get('rt', 'עוד עמודים שיעזרו לכם'), [('', a, b) for a, b in cfg['rel']])
    title = re.sub(r'מ-([1-3]\d\d) ₪', 'מ-350 ₪', first_person(head[0].strip())) + ' | הלוכד'
    page(D0 + DIR + '/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc[:9], extra_sections=extra, js=js)
    return D0 + DIR + '/index.html'
