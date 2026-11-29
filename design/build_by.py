from build_nc import *
SL = 'לוכד-עכברים-בבת-ים'; U = '/doc/' + SL; DIR = 'c-bat-yam'
X = [('יש צורך להזמין חברת הדברה מקצועית', 'כדאי להזמין לוכד מקצועי'),
     ('קיים אצלנו שירות של לוכד עכברים בבית ים לזמינות מידית בכל שעה שתרצו.', 'אצלי יש שירות של לוכד עכברים בבת ים בזמינות מיידית, 24/6.'),
     ('החיסרון העיקרי הוא שהעכבר לא מת באופן מידי מהרעל אלא לאחר כשבוע.', 'החיסרון העיקרי הוא שהעכבר לא מת מיד מהרעל, אלא בדרך כלל אחרי 3–5 ימים.')]
head, S, FAQ = old(SL, X)
H = [t for t, _ in S]; R = [r for _, r in S]
sz = imgs(DIR, [('raal-acbarim-kahol.jpg', 'hero.jpg')])
desc = head[2].replace('מזמינים רק דרך הלוכד!', 'מזמינים דרך הלוכד.')
B = f'<h2 id="s0">{H[0]}</h2>\n' + P(R[0][0])
# כרטיסי זיהוי
r1 = R[1]; sp = [(r1[i], r1[i + 1]) for i in range(3, len(r1), 2)]
B += f'<h2 id="s1">{H[1]}</h2>\n' + P(r1[0]) + '<p class="hint">לחצו על כל אחד מהסוגים כדי לראות איפה הוא מסתתר:</p><div class="ids">' + ''.join(
    f'<details><summary><span class="no">{j + 1}</span><span class="nm">{n}</span><span class="op">איפה הוא מסתתר?</span></summary><p>{w}</p></details>' for j, (n, w) in enumerate(sp)) + '</div>\n'
B += f'<h2 id="s2">{H[2]}</h2>\n' + P(L(R[2][0], 'מחסנים'))
B += f'<h2 id="s3">{H[3]}</h2>\n' + rows(R[3])
r4 = R[4]
B += f'<h2 id="s4">{H[4]}</h2>\n' + P(r4[0]) + '<div class="traps">' + ''.join(
    f'<div><h3>{x.lstrip("√ ").split(" – ")[0]}</h3><p>{x.lstrip("√ ").split(" – ", 1)[1]}</p></div>' for x in r4[1:]) + '</div>\n'
B += form('צריכים לוכד בבת ים?', 'משאירים פרטים, ואני חוזר אליכם תוך דקות', 'הזמנת לוכד עכברים בבת ים')
B += f'<h2 id="s5">{H[5]}</h2>\n' + P(R[5][0])
B += fig('hero2.jpg', '', 1, 1, '') if False else ''
# קטע ייחודי: הים והחורף
B += '''<h2 id="sy">בת ים, הים והחורף – למה דווקא בחורף חולדות נכנסות לבניינים</h2>
<p>בת ים נמצאת על קו החוף, ורוב הבניינים בה נבנו קרוב מאוד לים. השילוב הזה יוצר בעיה שאני פוגש בעיר יותר מבמקומות אחרים: בחורף, כשיורדים גשמים חזקים והים סוער, מערכת הביוב והניקוז מתמלאת מהר, והחולדות שחיות בה עולות למעלה ומחפשות מקום יבש. הן מגיעות לבורות הביוב בחצרות, לחדרי האשפה ולמחסנים בקומות הקרקע, ומשם לדירות. בקיץ הבעיה עוברת לטיילת, למסעדות ולפחים שליד החוף, שמספקים להן מזון בשפע.</p>
<p>כך נראית השנה מבחינת מכרסמים בבת ים, ומה כדאי לעשות בכל תקופה:</p>
<div class="tide">
<div class="w"><h3>נובמבר–פברואר</h3><b>הסופות דוחפות חולדות מהביוב</b><p>בדקו את מכסי בורות הביוב בחצר לפני הגשם הראשון, ובקומת קרקע שקלו שסתום אל חוזר באסלה.</p></div>
<div class="s"><h3>מרץ–מאי</h3><b>עונת ההמלטות</b><p>סדרו את המחסנים, פנו גרוטאות וקרטונים, ואטמו פתחים סביב צנרת ומזגנים.</p></div>
<div class="u"><h3>יוני–ספטמבר</h3><b>הטיילת והמסעדות</b><p>פחים סגורים, פינוי אשפה בכל ערב, ובעסקים ליד החוף – תיבות האכלה קבועות סביב המבנה.</p></div>
<div class="a"><h3>אוקטובר</h3><b>מתכוננים לחורף</b><p>זה הזמן לבקש מוועד הבית טיפול בבורות הביוב, לפני שהחולדות מחפשות מחסה.</p></div>
</div>
<p>מפגע ברחוב, כמו בור ביוב פתוח או פח עירוני שגולש, מדווחים למוקד העירוני של עיריית בת ים בטלפון 106.</p>
<p>קישורים רלוונטיים: <a href="https://www.bat-yam.muni.il/" rel="noopener" target="_blank">אתר עיריית בת ים</a>.</p>
'''
css = BASE_NC + r'''
.ph figure img{border-radius:24px 120px 24px 24px;aspect-ratio:1/1;object-fit:cover}
.hint{font:700 15.5px Rubik;color:var(--act2);margin:10px 0 0}
.ids{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0 16px;align-items:start}
.ids details{border:3px solid var(--ink);border-radius:16px;background:#fff;overflow:hidden;transition:box-shadow .15s}
.ids details:hover{box-shadow:4px 4px 0 var(--ink)}
.ids summary{cursor:pointer;list-style:none;display:grid;grid-template-columns:38px 1fr;gap:6px 12px;align-items:center;padding:14px 16px}.ids summary::-webkit-details-marker{display:none}
.ids .no{grid-row:span 2;width:38px;height:38px;border-radius:12px;background:#3d6fb6;color:#fff;display:grid;place-items:center;font:900 17px Rubik}
.ids .nm{font:800 18px Rubik}
.ids .op{justify-self:start;display:inline-flex;align-items:center;gap:8px;font:700 14px Rubik;background:var(--beam);border:2px solid var(--ink);border-radius:999px;padding:4px 12px}
.ids .op::after{content:"+";font:900 18px/1 Rubik}.ids details[open] .op::after{content:"−"}
.ids details[open]{box-shadow:4px 4px 0 #3d6fb6}.ids details[open] .no{background:var(--act2)}
.ids p{margin:0;padding:12px 16px 14px;border-top:2px dashed var(--line);background:#f4f8fd;line-height:1.7}
.traps{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:14px 0}.traps>div{border:2px solid var(--ink);border-radius:14px;padding:12px;background:#fff;border-bottom:8px solid #3d6fb6}
.traps>div:nth-child(2){border-bottom-color:#1f6f5c}.traps>div:nth-child(3){border-bottom-color:var(--beam)}.traps>div:nth-child(4){border-bottom-color:var(--act2)}
.traps h3{font:800 16.5px Rubik;margin:0 0 6px}.traps p{margin:0;font-size:15px;line-height:1.6}
.tide{display:grid;gap:0;margin:16px 0;border:3px solid var(--ink);border-radius:20px;overflow:hidden;background:#fff}
.tide>div{display:grid;grid-template-columns:150px 1fr;gap:2px 14px;padding:14px 16px;border-top:2px solid var(--line)}.tide>div:first-child{border-top:0}
.tide h3{grid-row:span 2;margin:0;font:800 16px Rubik;color:#fff;border-radius:12px;display:grid;place-items:center;text-align:center;padding:6px}
.tide .w h3{background:#3d6fb6}.tide .s h3{background:#1f6f5c}.tide .u h3{background:#c98a00}.tide .a h3{background:var(--act2)}
.tide b{font:800 16.5px Rubik}.tide p{margin:0;font-size:15.5px;line-height:1.6}
@media(max-width:900px){.traps{grid-template-columns:1fr 1fr}}@media(max-width:600px){.ids,.traps{grid-template-columns:1fr}.tide>div{grid-template-columns:1fr}.tide h3{grid-row:auto}}
'''
toc = [('s1', 'סוגי מכרסמים'), ('s2', 'למה הם מגיעים'), ('s3', 'איפה הם נמצאים'), ('s4', 'איך לוכדים'), ('s5', 'לוכד חולדות'), ('sy', 'הים והחורף')]
hero_html = hero('אזורי שירות', 'לוכד עכברים בבת ים', 'לוכד עכברים וחולדות', 'לוכד עכברים בבת ים', 'לכידת עכברים וחולדות בבניינים ובעסקים לאורך החוף',
  'מהבניינים הוותיקים ועד המסעדות שליד הטיילת – אני מגיע, מאתר את המכרסם ולוכד אותו, ומטפל גם במקור שבביוב.',
  'hero.jpg', 'פיתיון רעל ייעודי למכרסמים בבת ים', *sz['hero.jpg'], 'פיתיון ייעודי – רק בתוך תיבת האכלה סגורה')
sch = schema('doc/' + SL, 'לוכד עכברים בבת ים', desc, [('דף הבית', '/'), ('אזורי שירות', '/אזורי-שירות'), ('לוכד עכברים בבת ים', U)], FAQ, '2023-06-01', 'hero.jpg')
extra = sib('לאורך החוף', 'לוכד עכברים בערים ליד בת ים', [('', 'תל אביב', 'לוכד עכברים בתל אביב'), ('', 'חולון', 'לוכד עכברים בחולון'), ('', 'ראשון לציון', 'לוכד עכברים בראשון לציון'), ('', 'אור יהודה', 'לוכד עכברים באור יהודה'), ('', 'נס ציונה', 'לוכד עכברים בנס ציונה')])
title = head[0].strip() + ' | הלוכד'
n = page(D0 + DIR + '/index.html', title=title, desc=desc, css=css, schema_tag=sch, hero=hero_html, body=B, toc=toc, extra_sections=extra, js='')
print('ok', n, title); check(D0 + DIR + '/index.html')
