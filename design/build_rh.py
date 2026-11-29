from build_nc import *
SL = 'לוכד-עכברים-ברחובות'; U = '/doc/' + SL; DIR = 'c-rehovot'
X = [('את ה"לוכד", שכבר צבר ניסיון רב בתחום ולכן יכול להבטיח וגם לקיים', 'את הלוכד. צברתי ניסיון רב בתחום, ולכן אני יכול להבטיח וגם לקיים'),
     ('הצוות המקצועי של הלוכד מודע ללחץ הרב של כל מי שנמצא סביבו עכברים או חולדות, ולכן מקפיד', 'אני מודע ללחץ הרב של כל מי שנמצא סביבו עכברים או חולדות, ולכן מקפיד'),
     ('ברחובות .', 'ברחובות.'), ('הדברת עכברים .', 'הדברת עכברים.'), ('עכבר או חולדה .', 'עכבר או חולדה.'),
     ('שירות בשעות הלילה או בסופי שבוע יהיה מעט יקר יותר', 'שירות בשעות הלילה יהיה מעט יקר יותר')]
head, S, FAQ = old(SL, X)
H = [t for t, _ in S]; R = [r for _, r in S]
sz = imgs(DIR, [('hafira.jpg', 'hero.jpg')])
desc = head[2].replace('מזמינים רק דרך הלוכד!', 'מזמינים דרך הלוכד.')
B = f'<h2 id="s0">{H[0]}</h2>\n' + P(R[0][0])
B += f'<h2 id="s1">{H[1]}</h2>\n' + rows(R[1])
B += f'<h2 id="s2">{H[2]}</h2>\n' + P(R[2][0])
# גורמי מחיר
B += '<div class="cost"><div><b>מיקום ידוע</b><span>מוריד את המחיר</span></div><div><b>מספר המכרסמים</b><span>משפיע על המחיר</span></div><div><b>שיטת הטיפול</b><span>לפי הנסיבות</span></div><div><b>שעות הלילה</b><span>מעט יקר יותר</span></div></div>\n'
B += f'<h2 id="s3">{H[3]}</h2>\n' + rows(R[3])
# בוחר מלכודות
r4 = R[4]; tr = [re.sub(r'^\d+\. ', '', x) for x in r4 if re.match(r'^\d+\. ', x)]
B += f'<h2 id="s4">{H[4]}</h2>\n' + P(r4[0]) + P(r4[1]) + '<div class="pick" role="tablist">' + ''.join(
    f'<button type="button" role="tab" aria-selected="{str(i == 0).lower()}" data-i="{i}">{t.split(" - ")[0]}</button>' for i, t in enumerate(tr)) + '</div><div class="pk">' + ''.join(
    f'<p data-p="{i}"{"" if i == 0 else " hidden"}>{t.split(" - ", 1)[1]}</p>' for i, t in enumerate(tr)) + '</div>\n' + P(r4[-1])
B += form('צריכים לוכד ברחובות?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים ברחובות')
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(R[5][0]) + P(R[5][1]) + P(L(R[5][2], 'גללים של עכבר או חולדה'))
# קטע ייחודי: "מה מצאתם?"
B += '''<h2 id="sf">בית עם חצר ברחובות? בחרו מה מצאתם, ותדעו מי ביקר אצלכם</h2>
<p>רחובות היא עיר ירוקה עם הרבה בתים פרטיים, חצרות וגינות, ובשוליים שלה עדיין יש פרדסים, שדות ושטחים פתוחים. במזרח העיר ובשכונות החדשות הבתים צמודים לשטחים האלה, ובשכונות הוותיקות יש עצי פרי ישנים, מחסנים וערימות גזם. בבית כזה המכרסם מגיע בדרך כלל מהחצר ולא מהביוב, ולכן הסימנים הראשונים נמצאים בחוץ: חור בדשא, פרי מכורסם או רעש בגג. לחצו על מה שמצאתם:</p>
<div class="found" role="tablist">
<button type="button" aria-selected="true" data-f="0">חור בדשא או בערוגה</button><button type="button" aria-selected="false" data-f="1">פירות מכורסמים על העץ</button><button type="button" aria-selected="false" data-f="2">רעש בגג או בתקרה בלילה</button><button type="button" aria-selected="false" data-f="3">כבלים מכורסמים במחסן</button><button type="button" aria-selected="false" data-f="4">גללים ליד אוכל של כלב</button></div>
<div class="fa">
<div data-a="0"><h3>כנראה חולדה – ייתכן גם חפרפרת</h3><p>חור עגול ליד קיר או מתחת לריצוף, עם שביל דרוס בדשא, הוא בדרך כלל פתח של מחילת חולדה. תלולית עפר בלי פתח גלוי מתאימה יותר לחפרפרת. אל תסתמו את החור לפני הטיפול, כי החולדה תחפור פתח חדש, לפעמים קרוב יותר לבית.</p></div>
<div data-a="1" hidden><h3>כנראה חולדה – חולדות מטפסות מצוינות</h3><p>פירות שנאכלו על העץ, עם סימני שיניים, הם סימן קלאסי לחולדה שמטפסת על הענפים. אספו פירות שנפלו, וגזמו ענפים שנוגעים בגג או בקירות, כי דרכם היא עוברת אל הבית.</p></div>
<div data-a="2" hidden><h3>חולדה או עכבר – תלוי בעוצמת הרעש</h3><p>ריצה קלה ומהירה מתאימה לעכבר, ורעש כבד יותר של גרירה וכרסום מתאים לחולדה. בגג רעפים זה קורה בעיקר כשמתקרר. כדאי לבדוק את מצב הרעפים ואת הפתחים סביב צינורות שעולים לגג.</p></div>
<div data-a="3" hidden><h3>כנראה חולדה במחסן – וזה גם סיכון</h3><p>כרסום של כבלי חשמל הוא סימן מסוכן, כי הוא עלול לגרום לקצר. אל תיגעו בכבלים החשופים, נתקו את החשמל במחסן אם אפשר, והזמינו לוכד. אחר כך כדאי לסדר את המחסן ולהרים ציוד מהרצפה.</p></div>
<div data-a="4" hidden><h3>עכבר או חולדה – לפי גודל הגללים</h3><p>גללים קטנים בגודל גרגר אורז הם של עכבר, וגללים גדולים יותר עם קצה מחודד הם של חולדה. אוכל של חיות מחמד שנשאר בחוץ בלילה הוא מזון קבוע עבורם – הכניסו אותו הביתה עם רדת החשכה.</p></div>
</div>
<p>מפגע ציבורי, כמו בור ביוב פתוח או פח עירוני שגולש, מדווחים למוקד העירוני של עיריית רחובות בטלפון 106.</p>
<p>קישורים רלוונטיים: <a href="https://www.rehovot.muni.il/" rel="noopener" target="_blank">אתר עיריית רחובות</a>.</p>
'''
css = BASE_NC + r'''
.ph figure img{border-radius:60% 40% 45% 55%/50% 45% 55% 50%;aspect-ratio:1/1;object-fit:cover}
.cost{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin:14px 0;border:3px solid var(--ink);border-radius:18px;overflow:hidden;background:#fff}
.cost>div{padding:14px;border-inline-start:2px dashed var(--line);text-align:center}.cost>div:first-child{border-inline-start:0}.cost b{display:block;font:800 16.5px Rubik}.cost span{font-size:14.5px;color:var(--mute)}
.pick{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}.pick button,.found button{font:700 15.5px Rubik;border:2px solid var(--ink);border-radius:999px;padding:9px 16px;background:#fff;cursor:pointer}
.pick button[aria-selected=true]{background:#1f6f5c;color:#fff}.pk{border:3px solid var(--ink);border-radius:16px;padding:14px 16px;margin:10px 0 16px;background:#f2f8f5}.pk p{margin:0;line-height:1.7}
.found{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin:14px 0 0}.found button{border-radius:14px;text-align:center;line-height:1.4}.found button[aria-selected=true]{background:var(--beam)}
.fa>div{border:3px solid var(--ink);border-top:10px solid var(--beam);border-radius:16px;padding:14px 16px;margin:10px 0 16px;background:#fff}.fa h3{font:800 18px Rubik;margin:0 0 6px}.fa p{margin:0;line-height:1.7}
@media(max-width:800px){.cost{grid-template-columns:1fr 1fr}.cost>div:nth-child(3){border-inline-start:0}.found{grid-template-columns:1fr 1fr}}
'''
js = """function tabs(sel,attr,panel){const bs=document.querySelectorAll(sel+' button');bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-selected',x===b));document.querySelectorAll('['+panel+']').forEach(p=>p.hidden=p.getAttribute(panel)!==b.dataset[attr])}))}tabs('.pick','i','data-p');tabs('.found','f','data-a');"""
toc = [('s1', 'זמינות ומחיר'), ('s2', 'איך נקבעת העלות'), ('s3', 'חולדות ערמומיות'), ('s4', 'סוגי מלכודות'), ('s5', 'איפה מסתתרים'), ('sf', 'מה מצאתם?')]
hero_html = hero('אזורי שירות', 'לוכד עכברים ברחובות', 'לוכד עכברים וחולדות', 'לוכד עכברים ברחובות', 'לכידת עכברים וחולדות בבתים, בחצרות ובעסקים ברחובות',
  'מבתים פרטיים עם גינה ועד משרדים ומפעלים – אני מגיע, מוצא מאיפה המכרסם בא ולוכד אותו.',
  'hero.jpg', 'פתח מחילה של חולדה בדשא בחצר בית ברחובות', *sz['hero.jpg'], 'פתח מחילה בדשא – סימן ראשון בבית עם חצר')
sch = schema('doc/' + SL, 'לוכד עכברים ברחובות', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים ברחובות', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('השפלה', 'לוכד עכברים בערים ליד רחובות', [('', 'נס ציונה', 'לוכד עכברים בנס ציונה'), ('', 'יבנה', 'לוכד עכברים ביבנה'), ('', 'גדרה', 'לוכד עכברים בגדרה'), ('', 'גן יבנה', 'לוכד עכברים בגן יבנה'), ('', 'באר יעקב', 'לוכד עכברים בבאר יעקב')])
title = head[0].strip() + ' | הלוכד'
n = page(D0 + DIR + '/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js=js)
print('ok', n, title); check(D0 + DIR + '/index.html')
