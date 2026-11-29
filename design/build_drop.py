import sys; sys.path.insert(0, '/home/claude/mc/design')
from pagekit import *

LAB = open('/tmp/lab_sec.html', encoding='utf-8').read()
LAB = LAB.replace('<a class="lab-more" href="/קקי-של-עכבר-או-חולדה">המדריך המלא לזיהוי גללים ←</a>', '')
LAB = LAB.replace('<section class="band lab" id="lab"><div class="wrap">', '<div class="lab" id="s1">').replace('</div></section>', '</div>', 1)
LAB = LAB[:LAB.rfind('</div>')]  # מסירים את סגירת ה-wrap
LAB_CSS = open('/tmp/lab_css.css', encoding='utf-8').read()
LAB_JS = open('/tmp/lab_js.js', encoding='utf-8').read()

FAQ = [
 ('האם צואת עכברים יכולה לגרום לכם להיות חולים?', 'אם תיגעו בצואה של העכבר ולאחר מכן תיגעו בעיניים, באף או בפה, אתם עלולים להידבק בווירוס שהעכבר היה נגוע בו. לכן מומלץ שלא לבוא במגע עם הצואה, ולנקות אותה עם כפפות בלבד.'),
 ('האם צואת חולדות רעילה לאדם?', 'צואת חולדות יכולה להיות מקור למחלות, לגרום לתגובות אלרגיות ולזהם מקורות מזון במגע. ברגע שהיא מתייבשת, היא יכולה גם להוות סכנה בריאותית אם היא מתפזרת באוויר ונושמים אותה.'),
 ('כמה גללים משאירים מכרסמים?', 'יש הבדל בכמות הגללים שמשאיר כל מכרסם; עכברים משאירים בסביבתם 70-150 גללים מדי יום, בעוד שחולדות משאירות 35-50 גללים. כך או כך, צריך להיפטר מהמכרסמים בהקדם.'),
 ('איך יודעים שהקקי של העכבר טרי?', 'צואת עכברים טרייה תהיה לחה ובעלת צבע שחור בוהק, בעוד שצואה ישנה תהיה דהויה יותר ותתפורר במגע. הגללים נשארים טריים למשך 48-72 שעות.'),
 ('האם אפשר לשאוב גללי עכבר עם שואב אבק?', 'חשוב מאוד שלא לטאטא או לשאוב את גללי העכברים מבלי לחטא אותם, שכן שיטות ניקוי אלו עלולות לגרום לחלקיקים שלהם לעלות לאוויר. אפשר להיפטר מהם עם מגבת נייר.'),
]
desc = 'איך נראה קקי של עכבר או חולדה? מה ההבדל בין צואה של עכבר וגללים של חולדה? מה עושים אם מוצאים גללי עכבר בבית? שלחו לנו תמונה ב-WhatsApp ונשמח לסייע.'
css = LAB_CSS + r'''
.ph figure img{transform:rotate(2deg);border-radius:20px;aspect-ratio:3/4}
.lab{background:transparent;border:0;margin:20px 0}.lab .lab-head{margin-bottom:14px}
.lab-box{grid-template-columns:minmax(0,1fr)!important}
/* גלריה */
.gal{position:relative;margin:18px 0}\n.pics2{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}.pics2 figure,.pic1{margin:16px 0}.pics2 img,.pic1 img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:18px;border:3px solid var(--ink)}.pic1 img{max-width:360px;display:block}.pics2 figcaption,.pic1 figcaption{font-size:14px;color:var(--mute);margin-top:6px}\n.warn{color:var(--ink)!important;background:var(--beam2)!important;border-color:var(--ink)!important}
.gal .row{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}
.gal figure{flex:0 0 calc(50% - 7px);margin:0;scroll-snap-align:start}
.gal img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:18px;border:3px solid var(--ink)}
.gal figcaption{font-size:14px;color:var(--mute);margin-top:6px}
.gal .nav{display:flex;gap:10px;margin-top:10px}
.gal .nav button{width:48px;height:48px;border-radius:50%;border:3px solid var(--ink);background:#fff;font-size:20px;cursor:pointer}
/* טבלה */
.cmp{width:100%;border-collapse:separate;border-spacing:0;border:3px solid var(--ink);border-radius:18px;overflow:hidden;margin:16px 0;background:#fff;font-size:16.5px}
.cmp th,.cmp td{padding:12px 14px;border-bottom:2px solid var(--line);border-inline-start:2px solid var(--line);text-align:right;vertical-align:top}
.cmp th{background:var(--beam2);font:800 17px Rubik}.cmp tr:last-child td{border-bottom:0}.cmp td:first-child,.cmp th:first-child{border-inline-start:0;font-weight:700}
/* ניקוי */
.clean{list-style:none;padding:0;margin:20px 0;display:grid;gap:0;counter-reset:c;position:relative}
.clean li{position:relative;padding:4px 64px 22px 0;border-inline-start:0}
.clean li::before{counter-increment:c;content:counter(c);position:absolute;right:0;top:0;width:46px;height:46px;border-radius:50%;background:var(--beam);border:3px solid var(--ink);display:grid;place-items:center;font:900 20px Rubik}
.clean li::after{content:"";position:absolute;right:22px;top:48px;bottom:0;width:3px;background:var(--line)}
.clean li:last-child::after{display:none}
.clean b{display:block;font:800 19px Rubik}.clean span{font-size:16.5px}
.clean em{font-style:normal;display:inline-block;margin-top:6px;background:var(--sand);border-radius:999px;padding:2px 12px;font-size:14px;font-weight:700}
.warn{background:#fde4da;border:3px solid var(--act2);border-radius:18px;padding:14px 18px;font-weight:700;color:var(--act2);margin:12px 0 22px}
@media(max-width:700px){.gal figure{flex-basis:80%}.cmp{font-size:15px}.cmp th,.cmp td{padding:9px}}
'''
body = f'''<h2 id="s0">זיהוי קקי של עכבר או חולדה – המדריך המלא</h2>
<p>עכברים וחולדות הם מכרסמים שיוצרים נזק רב ושאף אחד לא רוצה שיכנסו לבית שלו. שניהם מצליחים להיכנס דרך חורים קטנטנים בקירות ודרך הצנרת ושניהם משאירים אחריהם נזק בצורת גללים ושתן שמסוכן לבני האדם. לכידת עכבר או חולדה היא משימה לא פשוטה אך היא אפשרית כאשר פונים למומחים בתחום. המשימה הראשונה היא זיהוי קקי של עכבר או של חולדה וכשהוא נמצא יש לפעול להרחקת המכרסמים וניקיון האזור בו הם שהו.</p>
{LAB}
<h2 id="s2">איך נראה קקי של עכבר</h2>
<p>ישנן מספר דרכים לזהות שישנו עכבר בבית או לפחות לחשוד בכך (<a href="#">גלו איך יודעים שיש עכבר בבית</a>). רעש של כרסום שמופיע בשעות הלילה, "שבילי" שתן וכמובן מציאת צואה של עכבר הם סימנים בולטים. הקקי נראה כגליל קטן ושחור, הוא יכול להופיע בנקודה אחת שיכולה להצביע שבקרבתה העכבר מצא אוכל או שתייה שגרמו לו להישאר בסביבה. אם ישנם גללים רבים יתכן מאד ומדובר במשפחה שלמה.</p>
<div class="pics2"><figure><img src="img/m-coin.jpg" alt="גללים של עכבר" width="499" height="638" loading="lazy"><figcaption>קקי של עכבר בבית</figcaption></figure><figure><img src="img/m-entry.jpg" alt="גללים של עכבר בכניסה לבית" width="395" height="700" loading="lazy"><figcaption>גללים של עכבר במחסן</figcaption></figure></div>
<h2 id="s3">איך נראה קקי של חולדה?</h2>
<p>סימנים של עכבר וחולדה יכולים להיות דומים אך כדאי לזהות במי מדובר לפני הטיפול. קקי של חולדה יהיה דומה לזה של העכבר אך גדול יותר. גם החולדה אוהבת מקומות חשוכים ובטוחים ולכן נראה את הגללים במגירות המטבח, קצות הארונות, מאחורי המקרר ואפילו התנור. כדאי לדעת כי העבודה שחולדה או חולדות בחרו דווקא בביתכם אינה מעידה על רמת ההיגיינה שלכם אלא שהן מצאו דרך לחדור לביתכם וככל הנראה מצאו מקור אוכל ומים זמינים.</p>
<div class="gal"><div class="row" id="gr">
<figure><img src="img/r-yard.jpg" alt="גללים של חולדה בחצר" width="500" height="666" loading="lazy"><figcaption>גללים של חולדה בחצר</figcaption></figure>
<figure><img src="img/r-paper.jpg" alt="קקי של חולדה" width="500" height="666" loading="lazy"><figcaption>קקי של חולדה</figcaption></figure>
<figure><img src="img/r-store.jpg" alt="צואה של חולדה ליד הכיור" width="550" height="562" loading="lazy"><figcaption>צואה של חולדה ליד הכיור</figcaption></figure>
</div><div class="nav"><button type="button" aria-label="הקודם" data-d="1">→</button><button type="button" aria-label="הבא" data-d="-1">←</button></div></div>
<h2 id="s5">מצאתם צואת עכבר או חולדה – מה הצעד הבא?</h2>
<p>במקרה שעולה חשד יש לחפש אחר גללים של חולדה או עכבר ולא להתעלם מהסימנים המקדימים. ברגע שהמכרסמים נמצאים בבית הם עלולים להעביר לבני הבית מחלות לא רצויות ולכן יש לזהות במי מדובר ולקבוע את הדרך היעילה ביותר ללכוד וכן <a href="#">להרחיק מכרסמים</a>. חיפוש אחר צואה של חולדה לא צריך להיות פעולה מסובכת כיוון שפעמים רבות היכן שיש צואה יהיה גם שתן ולו ריח חזק מאד.</p>
<p>כמעט ולא ניתן להתעלם מהשתן של העכברים או החולדות אך סימנים נוספים יכולים להיות מאכלים שכורסמו (כמו גם קופסאות דגנים וקמח). במקרה שמצאתם סימנים על מזונות עליכם לזרוק אותם ולנקות את האזור. צואת עכברים תפונה באופן הבא:</p>
<ol class="clean">
<li><b>מאווררים</b><span>תחילה מומלץ לאוורר את האזור למשך כ-30 דקות.</span><br><em>כ-30 דקות</em></li>
<li><b>מרססים</b><span>מומלץ לרסס קקי של חולדה או עכבר באקונומיקה מהולה במים או חומר מחטא אחר – לפני הפינוי שלו.</span></li>
<li><b>מפנים</b><span>גללי עכבר או חולדה יפונו באמצעות מגבת נייר לתוך שקית אטומה.</span></li>
<li><b>זורקים</b><span>מומלץ לזרוק גללים של עכבר וחולדה מיד לפח שמחוץ לבית ולא להשאיר אותם בפנים.</span></li>
</ol>
<p class="warn">🧤 את כל הפעולות יש לבצע עם כפפות על הידיים. בסיום התהליך יש לחטא שוב את המקום, לנקות אותו ולאוורר אותו למשך כ-30 דקות נוספות.</p>
{form('מצאתם גללים בבית?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד אחרי מציאת גללים')}
<h2 id="s6">איך להיפטר ממכרסמים בבית?</h2>
<p>השלב הראשון הוא איתור גללים של עכבר או חולדה. לאחר שמצאתם אותם תרצו לטפל במכרסם בצורה המהירה והיעילה ביותר. ישנן מלכודות ביתיות שונות אך הן דורשות סבלנות רבה והן יעבדו טוב יותר על עכברים מאשר על חולדות. הבעיה הגדולה עם מציאת המכרסמים היא שלפעמים הם באים כמשפחה ולא כיחידים ולכן יש להמשיך בתהליך התפיסה שלהם גם לאחר שאחד נמצא.</p>
<p>במקרה של חולדות כדאי לדעת כי הן חכמות במיוחד ויכולות להעביר מידע אחת לשנייה. לכן, יהיה לכם קשה עוד יותר לתפוס אותן ובוודאי שלא תוך זמן של ימים ספורים. הדרך היעילה והמהירה ביותר להיפטר מהמטרד היא לפנות אל <a href="#">לוכד עכברים עם ניסיון</a>. הלוכד מתמחה בטיפול מהיר ויעיל בעכברים וחולדות, לוכד מנוסה יפזר את המלכודות היעילות ביותר וידאג לפנות את המכרסמים למקום מרוחק כך שלא יחזרו שוב לביתכם.</p>
<h2 id="s4">ההבדלים העיקריים בין צואת עכברים לצואת חולדות</h2>
<p>מאחר ששני המכרסמים האלה דומים, הגיוני שגם הצואה שלהם תהיה דומה. עם זאת, יש כמה וכמה נקודות שוני בין עכברים לחולדות, ואותו הדבר נכון גם בנוגע לצואה שהם משאירים אחריהם. אלו הם ההבדלים העיקריים שבין צואת העכברים לבין צואת החולדות:</p>
<table class="cmp"><thead><tr><th>פרמטרים להשוואה</th><th>צואה של עכבר</th><th>צואה של חולדה</th></tr></thead><tbody>
<tr><td>מראה</td><td>צבע חום וקצוות משוננים בשני הצדדים</td><td>צבע שחור וקצה מחודד</td></tr>
<tr><td>גודל</td><td>0.6 ס"מ או קטן יותר</td><td>1.3 ס"מ או גדול יותר</td></tr>
<tr><td>ברק</td><td>גללים טריים מבריקים, ישנים דהויים</td><td>גללים טריים מבריקים, ישנים דהויים</td></tr>
<tr><td>כמות</td><td>הרבה גללים קטנטנים במקום אחד</td><td>מעט גללים ולעיתים בערימה</td></tr>
<tr><td>מיקום</td><td>ארונות המטבח, אזורים שבהם מצאו העכברים מזון וסביבת המחילה שלהם</td><td>רצפה, ארונות המטבח וסביבת המחילה של החולדות</td></tr>
</tbody></table>
<figure class="pic1"><img src="img/r-sink.jpg" alt="קקי של חולדה" width="500" height="666" loading="lazy"><figcaption>צואה של חולדה בכיור המטבח</figcaption></figure>
{faq(FAQ, 's7', 'שאלות נפוצות על צואת עכברים וחולדות')}'''
toc = [('s1', 'מעבדת הגללים'), ('s2', 'קקי של עכבר'), ('s3', 'קקי של חולדה'), ('s5', 'מה הצעד הבא'), ('s6', 'איך להיפטר מהם'), ('s4', 'ההבדלים העיקריים'), ('s7', 'שאלות נפוצות')]
hero_html = hero('בלוג', 'קקי של עכבר או חולדה', 'זיהוי סימנים', 'קקי של עכבר או חולדה', 'זיהוי גללים בבית – השוו לסרגל ולתמונות אמיתיות, או שלחו תמונה בוואטסאפ',
  'מצאתם גללים בארון, במגירה או ליד הכיור, ואתם לא בטוחים מי השאיר אותם? לפי הגודל, הצורה והמראה אפשר לדעת אם זה עכבר או חולדה, ואם הוא עדיין בבית. בעמוד הזה תמצאו את כל מה שצריך כדי לזהות, לנקות בבטחה ולהחליט מה עושים עכשיו.',
  'r-sink.jpg', 'גללים של חולדה בכיור המטבח', 500, 666, 'גללים של חולדה בכיור', cta_wa='📷 שלחו תמונה לזיהוי')
sch = schema('doc/קקי-של-עכבר-או-חולדה', 'קקי של עכבר או חולדה', desc, [('דף הבית', '/'), ('בלוג', '/בלוג'), ('קקי של עכבר או חולדה', '/doc/קקי-של-עכבר-או-חולדה')], FAQ, '2023-06-01', 'r-sink.jpg')
extra = sib('עוד מדריכים', 'סימנים נוספים לבדוק', [('👂', 'רעש של חולדה', 'שריטות וריצות בלילה'), ('🐭', 'מה ההבדל בין עכבר לחולדה', 'גודל, זנב, אוזניים ומחבוא'), ('🧀', 'מה עכברים אוכלים', 'מה מושך אותם למטבח'), ('🔁', 'האם עכברים חוזרים', 'ואיך מונעים את זה')])
JS = LAB_JS + r'''
const gr=document.getElementById('gr');document.querySelectorAll('.gal .nav button').forEach(b=>b.onclick=()=>gr.scrollBy({left:(+b.dataset.d)*gr.firstElementChild.getBoundingClientRect().width,behavior:'smooth'}));'''
n = page('/home/claude/mc/design/p-drop/index.html', title='קקי של עכבר או חולדה - זיהוי גללים בבית ב-WhatsApp✔️ | הלוכד', desc=desc, css=css, schema_tag=sch, hero=hero_html, body=body, toc=toc, extra_sections=extra, js=JS)
print('ok', n)
