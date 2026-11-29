# העמודים הכלליים של הלוכד: אודות, מחירון, המלצות, צור קשר, בלוג, אזורי שירות, פרופיל ועמודים משפטיים
import re, json, os, html as H, sys
import build_auto as A
from build_auto import P, comp, hero_noimg, BASE_NC, NOIMG_CSS, HEROS, PAL, imgs, D0, schema, sib, form, faq, page
from topics_cfg import T
sys.path.insert(0, '/home/claude/scr'); from oldx import extract

def H2(i, t): return f'<h2 id="{i}">{t}</h2>\n'
def css_for(n): c1, c2 = PAL[n % len(PAL)]; return BASE_NC + NOIMG_CSS + f':root{{--c1:{c1};--c2:{c2}}}\n' + HEROS[n % len(HEROS)] + '\n'
def hero(crumb, kicker, h1, sub, lead):
    return hero_noimg(crumb, kicker, h1, sub, lead).replace('<a href="#">אזורי שירות</a> › ', '')
def sch(slug, h1, desc, faqs=(), typ=None):
    s = schema(slug, h1, desc, [('דף הבית', '/'), (h1, '/' + slug)], list(faqs), '2023-06-01', 'yehuda.jpg')
    if typ: s = s.replace('"@type": "Article"', f'"@type": "{typ}"', 1)
    return s
def out(d, **k):
    imgs('g-' + d, []); page(D0 + 'g-' + d + '/index.html', **k); return 'g-' + d
CITY_REG = {
 'תל אביב וגוש דן': 'tel-aviv ramat-gan givatayim bnei-brak givat-shmuel kiryat-ono holon bat-yam petah-tikva or-yehuda yehud ganei-tikva elad rosh-haayin',
 'השרון': 'herzliya ramat-hasharon raanana kfar-saba hod-hasharon even-yehuda kadima-tzoran kfar-yona tel-mond netanya hadera',
 'השפלה ומודיעין': 'rishon ness-ziona rehovot beer-yaakov yavne gan-yavne gedera lod ramla modiin shoham kiryat-malachi',
 'הדרום': 'ashdod ashkelon kiryat-gat beer-sheva dimona',
 'ירושלים והסביבה': 'jerusalem beit-shemesh ariel',
 'חיפה והצפון': 'haifa krayot kiryat-ata zichron-yaakov afula'}
def city_name(d):
    h = re.search(r'<h1[^>]*>(.*?)</h1>', open(D0 + 'c-' + d + '/index.html').read(), re.S).group(1)
    return re.sub('<[^>]+>', '', h).replace('לוכד עכברים ב', '').replace('הקריות', 'קריות').strip()
built = []

# ---------- אודות ----------
B = (H2('s0', 'מי אני ומה אני עושה') +
 P('הלוכד הוא שירות לכידה והדברה של מכרסמים: עכברים, חולדות, עכברושים, חולדים וחפרפרות. אני ולוכדי הצוות שלי מגיעים לבתים, לבנייני מגורים, למשרדים, למסעדות ולמחסנים בכל הארץ, ומטפלים בבעיה עד הסוף – מהרגע שבו מישהו שומע רעש בתקרה ועד שהמכרסם נלכד. אני עובד ברישיון מדביר בתוקף מטעם המשרד להגנת הסביבה, ואחרי יותר מ-10 שנים בשטח אין כמעט מקום שבו לא תפסתי מכרסם: מאחורי מקרר, בתוך קיר גבס, במנוע של מזגן, בגג רעפים ואפילו באסלה.') +
 P('הגישה שלי פשוטה: קודם כול לוכדים את המכרסם שכבר נמצא אצלכם, ורק אחר כך מטפלים בדרך שבה הוא נכנס. בתוך הבית אני עובד כמעט תמיד בלכידה ולא ברעל, כדי שמכרסם לא ימות בתוך קיר ויסריח שבועות. מחוץ לבית, בחצר ובבורות הביוב, אני משתמש בתיבות האכלה נעולות ובחומרים מאושרים, כך שילדים וחיות מחמד לא יכולים להגיע אליהם.') +
 H2('s1', 'למה לבחור בי?'))
B += comp('cards', [('ניסיון שרואים בשטח', 'בזכות הידע שצברתי לאורך השנים אני יודע לסרוק, לאתר ולפתור את הבעיה מהשורש בכל תנאי שטח, ולא עוזב עד שהבעיה נפתרת.'),
 ('זמינות 24/6', 'אי אפשר לחכות עם עכבר בבית. אני עובד בפריסה ארצית, גם בלילה, ומגיע בדרך כלל עד 30 דקות ללכידה על המקום.'),
 ('בטיחות ורישיון', 'אני פועל ברישיון רשמי של המשרד להגנת הסביבה. החומרים והשיטות ממוקדים במכרסמים בלבד, בלי לסכן ילדים, חיות מחמד או את הסביבה.'),
 ('מחיר הוגן ושקוף', 'אני נותן הצעת מחיר ברורה בטלפון, בלי התחייבות, כדי שתדעו מראש כמה זה יעלה.')], 'a')[0]
B += (H2('s2', 'איך נראה טיפול אצלי') + P('כל טיפול עובר את אותם ארבעה שלבים, גם כשמדובר בעכבר אחד וגם כשמדובר בבניין שלם:'))
B += comp('steps', [('שיחה ותמונה', 'אתם מתקשרים או שולחים תמונה בוואטסאפ, ואני מבין במה מדובר עוד לפני שאני מגיע.'),
 ('הגעה וסריקה', 'אני מגיע, סורק את הבית ומוצא את המסלול של המכרסם ואת המקום שבו הוא מסתתר.'),
 ('לכידה', 'לוכד את המכרסם על המקום, ביד, בכלוב או במלכודת שמתאימה למצב.'),
 ('מאיפה הוא נכנס', 'מראה לכם איך הוא נכנס. בחלק מהמקרים אפשר גם לאטום את הפתחים, בתוספת תשלום.')], 'b')[0]
B += (H2('s3', 'אל תישארו עם הבעיה לבד') + P('מכרסם בבית לא נעלם מעצמו, ובדרך כלל הבעיה רק מחמירה: עכברים מתרבים מהר, וחולדה לומדת להיזהר ממלכודות. אם שמעתם רעש, מצאתם גללים או ראיתם משהו רץ לאורך הקיר – תתקשרו או תשלחו תמונה. הלוכד הוא התשובה הכי טובה למכרסמים.'))
built.append(out('about', title='אודות הלוכד – לוכד עכברים וחולדות ברישיון | הלוכד', desc='מי אני: לוכד עכברים וחולדות ברישיון המשרד להגנת הסביבה, מעל 10 שנים בשטח, זמין 24/6 בפריסה ארצית ומגיע בדרך כלל עד 30 דקות.',
    css=css_for(1) + A.comp('cards', [('a', 'b')], 'a')[1] + A.comp('steps', [('a', 'b')], 'b')[1], schema_tag=sch('doc/אודות', 'אודות', 'אודות הלוכד', typ='AboutPage'),
    hero=hero('אודות', 'מי עומד מאחורי הלוכד', 'אודות', 'לוכד עכברים וחולדות ברישיון, עם יותר מ-10 שנים בשטח', 'אני מגיע, מוצא את המכרסם ולוכד אותו – בלי ריסוס בתוך הבית ובלי הבטחות ריקות.'),
    body=B, toc=[('s1', 'למה לבחור בי'), ('s2', 'איך נראה טיפול'), ('s3', 'יצירת קשר')]))

# ---------- מחירון ----------
out_, _ = extract('/מחירון')
L = [x for x in out_[1:]]
secs, cur = [], None
for x in L:
    if x.startswith('h2: '): cur = [x[4:], [], []]; secs.append(cur)
    elif cur is not None and x.startswith('p: '): cur[1].append(x[3:])
def rng(t):
    m = re.match(r'\s*([\d,]+)\s*[–-]\s*([\d,]+)\s*₪', t)
    if not m: return None
    a, b = sorted(int(v.replace(',', '')) for v in m.groups()); lo = max(a, 400); hi = max(b, lo + 100); return f'{lo:,}–{hi:,} ₪'
FIX = [('אנחנו היחידים בארץ שלוכדים עכברים בידיים, ללא שום אמצעים שמצריכים תוספת מחיר.', 'אני לוכד עכברים גם בידיים, בלי אמצעים שמצריכים תוספת מחיר.'),
       ('תוך 48 ימותו', 'תוך 48 שעות ימותו'), ('כשנגיע אליכם נבחר', 'כשאגיע אליכם אבחר'), ('הגעתנו', 'הגעתי'), ('נעדיף נלכוד', 'אעדיף ללכוד'), ('כשנעדיף', 'כשאעדיף'), ('שנדע', 'שאדע'), ('נעדיף', 'אעדיף'), ('נצטרך', 'אצטרך'), ('נוכל', 'אוכל'), ('נדע', 'אדע'), ('מפרזים', 'מפזרים'), ('להגיע לתוצאות מובטחות', 'לטפל בבעיה עד הסוף')]
def fx(t):
    for a, b in FIX: t = t.replace(a, b)
    return A.first_person(t)
B = ''; toc = []; tabs = []
for i, (h, ps, _) in enumerate(secs):
    if i == 0:
        B += H2('s0', 'מחירון לכידה והדברת מכרסמים – מחיר הוגן ושקוף')
        B += P('הדברה ולכידה של מכרסמים לא חייבת להיות יקרה. אני נותן מחיר הוגן ושקוף ללכידה או להדברה של מכרסמים מכל הסוגים, ומסביר מראש מה כלול בו. אני מגיע בדרך כלל עד 30 דקות, ועובד בפריסה ארצית 24/6. כאן תוכלו לראות כמה עולה לכידה או הדברה של עכברים, חולדות וחפרפרות, לפי סוג המקום והבעיה. כל המחירים מתחילים מ-400 ₪, והמחיר הסופי נקבע אחרי שאני רואה את המקום.')
        continue
    intro = fx(ps[0]); rows_ = []; j = 1
    while j < len(ps):
        if j + 2 < len(ps) and rng(ps[j + 2]) and not rng(ps[j]) and not rng(ps[j + 1]):
            rows_.append((ps[j], fx(ps[j + 1]), rng(ps[j + 2]))); j += 3
        else: j += 1
    hid = f's{i}'; B += H2(hid, h) + P(intro)
    B += '<div class="tw"><table class="ct"><thead><tr><th>המקרה</th><th>איך אני מטפל</th><th>המחיר</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows_) + '</tbody></table></div>\n'
    toc.append((hid, h.replace('מחירון ', ''))); lo = min(int(re.match(r'[\d,]+', c).group().replace(',', '')) for _, _, c in rows_); hi = max(int(re.search(r'–([\d,]+)', c).group(1).replace(',', '')) for _, _, c in rows_)
    tabs.append((h.replace('מחירון ', ''), f'בדרך כלל {lo:,}–{hi:,} ₪. {len(rows_)} מקרים נפוצים מפורטים בטבלה למטה, והמחיר המדויק נקבע לפי המקום, הגישה וכמות המכרסמים.'))
th, tc, tj = comp('tabs', tabs, 'pt')
B = B.replace(H2('s1', secs[1][0]), H2('sx', 'כמה זה יעלה לכם? בחרו את סוג המכרסם') + P('לחצו על הסוג, ותראו את טווח המחירים הנפוץ:') + th + '\n' + H2('s1', secs[1][0]), 1)
B += H2('s9', 'מה משפיע על המחיר') + P('המחיר תלוי בכמה דברים: סוג המכרסם, כמה מכרסמים יש, כמה קל להגיע למקום שבו הם מסתתרים, והאם צריך גם אטימה של פתחים או תיבות האכלה בחוץ. לכן אני תמיד מבקש לשמוע מה קורה, ואם אפשר גם לקבל תמונה בוואטסאפ – כך אוכל לתת לכם הערכה מדויקת יותר עוד לפני שאני מגיע.')
built.append(out('price', title='מחירון לוכד חולדות ועכברים – לכידה והדברה החל מ-400 ₪ | הלוכד', desc='כמה עולה לוכד חולדות או לכידת עכבר בבית? מחירון לכידה והדברה של עכברים, חולדות וחפרפרות – החל מ-400 ₪, מחיר הוגן ושקוף.',
    css=css_for(2) + tc + A.CASE_CSS['table'], schema_tag=sch('מחירון', 'מחירון', 'מחירון לכידה והדברת מכרסמים'),
    hero=hero('מחירון', 'מחירים שקופים', 'מחירון', 'כמה עולה לכידה והדברה של עכברים, חולדות וחפרפרות', 'כל המחירים מתחילים מ-400 ₪. כאן תמצאו את הטווח לכל מקרה נפוץ.'),
    body=B, toc=[('sx', 'בחירה לפי מכרסם')] + toc + [('s9', 'מה משפיע על המחיר')], js=tj))

# ---------- המלצות ----------
R = json.load(open('/home/claude/mc/gen/reviews.json'))
cards = ''.join(f'<figure class="rv"><div class="st" aria-label="5 כוכבים">★★★★★</div><blockquote>{H.escape(t)}</blockquote><figcaption><b>{H.escape(n)}</b><span>{d}</span></figcaption></figure>' for n, d, t in R)
B = (H2('s0', 'מה הלקוחות שלי כותבים') + P('אלה המלצות שלקוחות השאירו אחרי שהזמינו לכידה או הדברה של מכרסמים. השארתי אותן כמו שנכתבו, בלי לערוך. אם הזמנתם ממני לכידה ותרצו לשתף איך היה, אשמח לשמוע בוואטסאפ.') +
     f'<div class="rvs">{cards}</div>\n' + H2('s1', 'רוצים להיות הלקוח הבא שממליץ?') + P('ספרו לי מה קורה אצלכם – רעש, גללים או מכרסם שראיתם – ואני אגיד לכם מה עושים ומתי אני יכול להגיע. רוב הלקוחות שלי מגיעים מהמלצה של שכן או חבר.'))
rvcss = '.rvs{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin:16px 0}.rv{margin:0;background:#fff;border:3px solid var(--ink);border-radius:18px;padding:16px;display:flex;flex-direction:column;gap:10px;box-shadow:6px 6px 0 var(--c2)}.rv .st{color:#e0a800;font-size:20px;letter-spacing:2px}.rv blockquote{margin:0;line-height:1.75;font-size:16px}.rv figcaption{margin-top:auto;display:flex;justify-content:space-between;font:700 15px Rubik}.rv figcaption span{color:var(--mute);font-weight:500}'
built.append(out('reviews', title='המלצות על לוכדי עכברים וחולדות – מה הלקוחות אומרים | הלוכד', desc='המלצות וחוות דעת מלקוחות שהזמינו לכידה והדברה של עכברים וחולדות דרך הלוכד.',
    css=css_for(3) + rvcss, schema_tag=sch('המלצות', 'המלצות', 'המלצות לקוחות'),
    hero=hero('המלצות', 'לקוחות מספרים', 'המלצות', 'מה לקוחות כותבים אחרי לכידה והדברה של מכרסמים', f'{len(R)} המלצות מלקוחות מכל הארץ, כמו שנכתבו.'),
    body=B, toc=[('s0', 'ההמלצות'), ('s1', 'יצירת קשר')]))

# ---------- צור קשר ----------
B = (H2('s0', 'איך מגיעים אליי') + P('הכי מהיר זה טלפון או וואטסאפ. אם אתם בלילה ושומעים רעש, או שראיתם מכרסם עכשיו – תתקשרו. אם אפשר, צלמו את הגללים או את המקום ושלחו לי בוואטסאפ, כך אדע במה מדובר עוד לפני שאני יוצא אליכם.') +
     comp('cards', [('טלפון: 055-970-6833', 'זמין 24/6, גם בלילה. אני מגיע בדרך כלל עד 30 דקות.'), ('וואטסאפ', 'שלחו תמונה של גלל, של סימן כרסום או של המכרסם, ואגיד לכם מה זה.'),
                    ('שעות פעילות', '24 שעות ביום, שישה ימים בשבוע. בשבת אני לא עובד, וחוזר לעבודה במוצאי שבת.'), ('אזורי שירות', 'פריסה ארצית – מחיפה והקריות ועד באר שבע ודימונה.')], 'c')[0] +
     H2('s1', 'השאירו פרטים ואחזור אליכם') + P('משאירים שם, טלפון ועיר, ואני חוזר אליכם בדקות הקרובות:') + form('צריכים לוכד?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'יצירת קשר'))
built.append(out('contact', title='צור קשר – לוכד עכברים וחולדות 24/6 | הלוכד', desc='צריכים לוכד מכרסמים? התקשרו 055-970-6833, שלחו תמונה בוואטסאפ או השאירו פרטים. זמין 24/6 ומגיע בדרך כלל עד 30 דקות.',
    css=css_for(4) + comp('cards', [('a', 'b')], 'c')[1], schema_tag=sch('צור-קשר', 'צור קשר', 'יצירת קשר', typ='ContactPage'),
    hero=hero('צור קשר', 'יצירת קשר', 'צור קשר', 'טלפון, וואטסאפ או טופס – מה שנוח לכם', 'אני זמין 24/6 ומגיע בדרך כלל עד 30 דקות.'), body=B, toc=[], editor=False, aside=False))

# ---------- בלוג ----------
grp = {}
for t in T: grp.setdefault(t.get('crumb', 'שירותים'), []).append(t)
order = [('מדריכים', 'מדריכים'), ('מקומות', 'מכרסם במקום מסוים'), ('מוצרים ושירותים', 'מוצרים ושירותים'), ('שירותים', 'השירותים שלי')]
B = H2('s0', 'כל המדריכים על עכברים וחולדות') + P('כאן ריכזתי את כל מה שכתבתי על מכרסמים: איך מזהים שיש עכבר בבית, מה עושים כשרואים חולדה, איזה פיתיון שמים במלכודת, ומה עושים כשמכרסם נכנס למזגן, לתקרה או לקיר. אפשר לחפש לפי מילה, או לגלול לפי נושא.')
B += '<div class="bsrch"><input id="bq" type="search" placeholder="חפשו מדריך, למשל: תקרה, רעל, גללים" aria-label="חיפוש מדריך"></div>\n'
for k, (c, lab) in enumerate(order):
    B += H2(f'g{k}', lab) + '<div class="bl">' + ''.join(f'<a href="#" data-t="{t["h1"]} {t["sub"]}"><b>{t["h1"]}</b><span>{t["sub"]}</span></a>' for t in grp.get(c, [])) + '</div>\n'
blcss = '.bsrch input{width:100%;font:600 17px Assistant;padding:14px 16px;border:3px solid var(--ink);border-radius:14px;margin:8px 0 6px}.bl{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:12px 0 18px}.bl a{display:block;background:#fff;border:2px solid var(--ink);border-inline-start:8px solid var(--c1);border-radius:14px;padding:12px 14px;text-decoration:none;color:var(--ink)}.bl a:hover{background:#fff8e1}.bl b{display:block;font:800 17px Rubik}.bl span{display:block;font-size:14.5px;color:var(--mute);margin-top:4px;line-height:1.5}.bl a[hidden]{display:none}'
bljs = "const bq=document.getElementById('bq');bq.addEventListener('input',()=>{const v=bq.value.trim();document.querySelectorAll('.bl a').forEach(a=>a.hidden=v&&!a.dataset.t.includes(v))});"
built.append(out('blog', title='בלוג הלוכד – מדריכים על עכברים, חולדות וחפרפרות | הלוכד', desc='כל המדריכים של הלוכד: איך מזהים עכבר בבית, מה עושים עם חולדה, פיתיונות, מלכודות, רעל ומכרסמים במזגן, בתקרה ובקיר.',
    css=css_for(5) + blcss, schema_tag=sch('בלוג', 'בלוג', 'מדריכים על מכרסמים', typ='CollectionPage'),
    hero=hero('מדריכים', 'מדריכים ושאלות', 'מדריכים', 'כל מה שכתבתי על עכברים, חולדות וחפרפרות – במקום אחד', f'{len(T)} מדריכים ועמודים, מסודרים לפי נושא ועם חיפוש.'), body=B, toc=[(f'g{k}', l) for k, (_, l) in enumerate(order)], js=bljs))

# ---------- אזורי שירות ----------
B = H2('s0', 'בחרו עיר') + P('אני עובד בפריסה ארצית, מחיפה והקריות ועד באר שבע ודימונה. לכל עיר יש עמוד משלה, עם מה שחשוב לדעת על מכרסמים באותו אזור – השכונות, סוגי הבתים והבעיות הנפוצות. חפשו את העיר שלכם או בחרו מהרשימה לפי אזור.')
B += '<div class="bsrch"><input id="cq" type="search" placeholder="הקלידו שם עיר" aria-label="חיפוש עיר"></div><p id="cn" class="k-hint" aria-live="polite"></p>\n'
for k, (reg, ds) in enumerate(CITY_REG.items()):
    B += H2(f'r{k}', reg) + '<div class="cg">' + ''.join(f'<a href="#" data-c="{city_name(d)}">{city_name(d)}<small>לוכד עכברים ב{city_name(d)}</small></a>' for d in ds.split()) + '</div>\n'
B += H2('s9', 'לא מצאתם את העיר שלכם?') + P('גם אם אין עדיין עמוד לעיר שלכם, כנראה שאני מגיע גם אליה. תתקשרו או תשלחו הודעה בוואטסאפ, ואגיד לכם מתי אני יכול להגיע.')
cgcss = '.cg{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin:12px 0 18px}.cg a{display:block;background:#fff;border:2px solid var(--ink);border-radius:14px;padding:10px 12px;font:800 17px Rubik;color:var(--ink);text-decoration:none;text-align:center}.cg a:hover{background:var(--c2)}.cg small{display:block;font:500 12.5px Assistant;color:var(--mute);margin-top:2px}.cg a[hidden]{display:none}' + blcss
cgjs = "const cq=document.getElementById('cq'),cn=document.getElementById('cn');cq.addEventListener('input',()=>{const v=cq.value.trim();let n=0;document.querySelectorAll('.cg a').forEach(a=>{const h=v&&!a.dataset.c.includes(v);a.hidden=h;if(!h)n++});cn.textContent=v?(n?'נמצאו '+n+' ערים':'לא מצאתי עיר כזאת ברשימה – תתקשרו, כנראה שאני מגיע גם אליכם'):''})"
built.append(out('areas', title='אזורי שירות – לוכד עכברים וחולדות בכל הארץ | הלוכד', desc='לוכד עכברים וחולדות בפריסה ארצית: תל אביב וגוש דן, השרון, השפלה, ירושלים, הדרום וחיפה. בחרו עיר וקבלו את כל המידע.',
    css=css_for(6) + cgcss, schema_tag=sch('אזורי-שירות', 'אזורי שירות', 'אזורי שירות', typ='CollectionPage'),
    hero=hero('אזורי שירות', 'פריסה ארצית', 'אזורי שירות', 'לוכד עכברים וחולדות ב-50 ערים ברחבי הארץ', 'חפשו את העיר שלכם, או בחרו לפי אזור.'), body=B, toc=[(f'r{k}', r) for k, r in enumerate(CITY_REG)], js=cgjs, editor=False))

# ---------- פרופיל ----------
B = (H2('s0', 'יהודה פוזאילוב – מדביר מורשה') + P('יהודה פוזאילוב הוא המדביר המורשה שכותב ובודק את התוכן באתר הלוכד. הוא מחזיק ברישיון מדביר מס׳ 3639 מטעם המשרד להגנת הסביבה, ועובד בלכידה והדברה של מכרסמים כבר יותר מ-10 שנים – בבתים פרטיים, בבנייני מגורים, במסעדות, במשרדים ובמחסנים. כל מדריך באתר עובר דרכו, כדי שהמידע יהיה נכון, בטוח ומבוסס על מה שקורה באמת בשטח.') +
     '<figure class="pf"><img src="img/license-yehuda.jpg" alt="רישיון מדביר של יהודה פוזאילוב" width="900" height="573" loading="lazy"><figcaption>רישיון מדביר בתוקף – מס׳ 3639</figcaption></figure>\n' +
     H2('s1', 'במה יהודה מתמחה') + comp('cards', [('לכידה ביד ובכלוב', 'לכידה של עכברים וחולדות על המקום, בלי רעל בתוך הבית.'), ('הדברה בביוב ובחצר', 'רעל ייעודי בבורות הביוב ותיבות האכלה נעולות סביב הבית.'),
                                                   ('חפרפרות וחולדים', 'טיפול בגינה במחילות, בלי לפגוע בדשא ובצמחייה.'), ('איתור נקודות כניסה', 'מראה מאיפה המכרסם נכנס. בחלק מהמקרים אפשר גם לאטום, בתוספת תשלום.')], 'p')[0] +
     H2('s2', 'מדריכים שיהודה כתב') + '<div class="bl">' + ''.join(f'<a href="#" data-t=""><b>{t["h1"]}</b><span>{t["sub"]}</span></a>' for t in T[11:23]) + '</div>\n')
built.append(out('profile', title='יהודה פוזאילוב – מדביר מורשה, רישיון 3639 | הלוכד', desc='יהודה פוזאילוב, מדביר מורשה ברישיון 3639 של המשרד להגנת הסביבה, כותב ובודק את המדריכים באתר הלוכד.',
    css=css_for(7) + comp('cards', [('a', 'b')], 'p')[1] + blcss + '.pf{margin:22px auto;max-width:720px}.pf img{display:block;width:100%;height:auto;border:3px solid var(--ink);border-radius:18px}.pf figcaption{font:700 15px Rubik;text-align:center;margin-top:8px}',
    schema_tag=sch('פרופיל', 'יהודה פוזאילוב', 'פרופיל המדביר', typ='ProfilePage'),
    hero=hero('יהודה פוזאילוב', 'העורך המקצועי', 'יהודה פוזאילוב', 'מדביר מורשה · רישיון מס׳ 3639 · ✔ בתוקף', 'יותר מ-10 שנים של לכידה והדברת מכרסמים, וכל מדריך באתר עובר דרכו.'), body=B, toc=[('s1', 'התמחויות'), ('s2', 'מדריכים')], editor=False))

# ---------- עמודים משפטיים ----------
LEG = [('privacy', '/doc/מדיניות-פרטיות', 'מדיניות פרטיות'), ('terms', '/doc/תנאי-שימוש', 'תנאי שימוש'), ('access', '/doc/הצהרת-נגישות', 'הצהרת נגישות')]
LFIX = [('24/7', '24/6'), ('24 שעות ביממה, 7 ימים בשבוע', '24/6'), ('http://www.mousecatcher.co.il', 'https://mousecatcher.co.il'), ('https://www.mousecatcher.co.il/', 'https://mousecatcher.co.il/')]
for n, (d, u, h1) in enumerate(LEG):
    o, _ = extract(u); B = ''; k = 0
    for x in o[1:]:
        tag, _, v = x.partition(': ')
        for a, b in LFIX: v = v.replace(a, b)
        if tag == 'h1' or (tag == 'h2' and k == 0 and v.startswith(h1)): continue
        if tag in ('h2', 'h3'): B += f'<h2 id="l{k}">{v}</h2>\n'; k += 1
        elif tag == 'p' and v.strip(): B += P(v)
        elif tag == 'li': B += f'<ul><li>{v}</li></ul>\n'
    B = B.replace('</ul>\n<ul>', '')
    built.append(out(d, title=f'{h1} | הלוכד', desc=f'{h1} של אתר הלוכד – mousecatcher.co.il', css=css_for(8 + n) + '.art h2{font-size:21px}', schema_tag=sch(u.lstrip('/'), h1, h1, typ='WebPage'),
        hero=hero(h1, 'מידע משפטי', h1, f'{h1} של אתר הלוכד', 'עודכן 28.11.2026'), body=B, toc=[], editor=False, aside=False))
print(built)
