import sys; sys.path.insert(0, '/home/claude/mc/design')
from pagekit import *

FAQ = [
 ('איזה שסתום אל חוזר לביוב מומלץ יותר?', 'שסתום הנירוסטה חזק ועמיד יותר, לכן הוא המומלץ מבחינתי כפתרון לטווח ארוך. לעומתו, שסתום הבאפלו שעשוי מפלסטיק נוטה להישחק מהר יותר ולאבד את האטימות שלו, ככה שצריך להחליף אותו אחרי כמה שנים.'),
 ('האם אפשר לקנות שסתום לבד ולשלם רק על התקנה?', 'כן, אבל חשוב שזה יהיה שסתום בקוטר שמתאים לצינור שבביוב שלכם. אם אתם לא יודעים מה הקוטר הנכון, כדאי שתשאירו לי את הבחירה.'),
 ('כמה עולה שסתום אל חוזר כולל התקנה?', 'עלות התקנת שסתום אל חוזר היא 850 ₪ + מע״מ. אם צריך גם ללכוד את החולדה באותו ביקור, הלכידה והשסתום יחד עולים 1,200–1,500 ₪ + מע״מ.'),
 ('האם אפשר להתקין שסתום אל חוזר לבד?', 'תיאורטית כן, כל עוד פתח ה-4 צול קרוב לפתח הביוב, אבל צריך בשביל זה ניסיון. אם תעשו את זה לא כמו שצריך או אם תנעלו בטעות את השסתום ותשכחו לפתוח אותו, אתם עלולים לגרום לסתימה.'),
]
desc = 'שסתום אל חוזר לביוב נגד חולדות כולל התקנה לחסימת מעבר של חולדות מהביוב לבית או למשרד. בדקו מחיר התקנת שסתום אל חוזר 4 או 6 צול והזמינו אותנו.'
css = r'''
.ph figure img{transform:none;border-radius:50% 50% 28px 28px;aspect-ratio:4/5}
/* איך זה עובד */
.how{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:22px;align-items:center;background:#fff;border:3px solid var(--ink);border-radius:26px;padding:22px;margin:24px 0;box-shadow:8px 8px 0 var(--beam)}
.how svg{width:100%;height:auto;display:block}
.how .sw{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}
.how .sw button{min-height:46px;border:2px solid var(--ink);background:#fff;border-radius:999px;padding:0 16px;font:700 16px Rubik;cursor:pointer;color:var(--ink)}
.how .sw button[aria-pressed=true]{background:var(--ink);color:var(--beam)}
.how h3{font-size:22px;margin:0 0 8px}.how p{margin:0;font-size:17px}
#flap{transform-box:fill-box;transform-origin:0% 0%;transition:transform .6s}
.st-open #flap{transform:rotate(55deg)}
.drop{opacity:0;transition:opacity .3s}.st-open .drop{opacity:1;animation:fl 1.2s linear infinite}
.st-open .drop:nth-child(2){animation-delay:.4s}.st-open .drop:nth-child(3){animation-delay:.8s}
@keyframes fl{from{transform:translateX(0);opacity:1}to{transform:translateX(-270px);opacity:.2}}
#rat{opacity:0;transform:translateX(-70px);transition:transform .9s,opacity .3s}.st-rat #rat{opacity:1;transform:translateX(66px)}
.st-rat .xmark{opacity:1}.xmark{opacity:0;transition:opacity .3s .6s}
/* תהליך ההתקנה */
.inst{background:var(--ink);color:#fff;border-radius:28px;padding:24px;margin:26px 0}
.inst h3{color:var(--beam);font-size:24px;margin:0 0 6px}
.inst .bar{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin:14px 0 18px}
.inst .bar button{height:44px;border-radius:12px;border:2px solid #3c5564;background:transparent;color:#cfd8de;font:800 16px Rubik;cursor:pointer}
.inst .bar button.done{background:#2b4352;color:#fff}.inst .bar button[aria-current=step]{background:var(--beam);border-color:var(--beam);color:var(--ink)}
.prices{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0}.prices div{border:3px solid var(--ink);border-radius:20px;background:#fff;padding:18px;text-align:center}.prices .best{background:var(--beam2);box-shadow:6px 6px 0 var(--ink)}.prices span{display:block;font:800 17px Rubik}.prices b{display:block;font:900 38px Rubik;color:var(--act2);margin:6px 0 2px}.prices small{color:var(--mute);font-size:14px}@media(max-width:600px){.prices{grid-template-columns:1fr}}
.inst .stage[hidden]{display:none}.inst .stage{display:grid;grid-template-columns:200px minmax(0,1fr);gap:20px;align-items:center;background:var(--night2);border-radius:20px;padding:18px;min-height:210px}
.inst .stage svg{width:100%;height:auto}
.inst .stage h4{font:800 21px Rubik;margin:0 0 8px;color:#fff}.inst .stage p{margin:0;color:#dbe3e8;font-size:17px}
.inst .stage .t{display:inline-block;margin-top:10px;background:var(--beam);color:var(--ink);border-radius:999px;padding:3px 12px;font:700 14px Rubik}
.inst .nav{display:flex;justify-content:space-between;gap:10px;margin-top:14px}
.inst .nav button{min-height:48px;padding:0 20px;border-radius:999px;border:2px solid var(--beam);background:transparent;color:var(--beam);font:800 16px Rubik;cursor:pointer}
.inst .nav button:disabled{opacity:.35;cursor:default}
/* מתי צריך */
.when{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:18px 0}
.when div{background:#fff;border:3px solid var(--ink);border-radius:18px;padding:16px 18px}
.when b{display:block;font:800 19px Rubik;margin-bottom:6px}.when b i{font-style:normal;color:var(--act)}
.when p{margin:0;font-size:16.5px}
/* השוואה */
.cmp{width:100%;border-collapse:separate;border-spacing:0;border:3px solid var(--ink);border-radius:18px;overflow:hidden;margin:16px 0;background:#fff;font-size:16.5px}
.cmp th,.cmp td{padding:12px 14px;border-bottom:2px solid var(--line);border-inline-start:2px solid var(--line);text-align:right;vertical-align:top}
.cmp th{background:var(--beam2);font:800 17px Rubik}.cmp tr:last-child td{border-bottom:0}.cmp td:first-child,.cmp th:first-child{border-inline-start:0;font-weight:700}
/* מחשבון */
.calc{background:var(--beam2);border:3px solid var(--ink);border-radius:24px;padding:20px;margin:22px 0}
.calc h3{font-size:22px;margin:0 0 12px}
.calc .row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-bottom:12px}
.calc .row span{font-weight:700;min-width:150px}
.calc .row button{min-height:46px;padding:0 16px;border-radius:14px;border:2px solid var(--ink);background:#fff;font:700 16px Rubik;cursor:pointer;color:var(--ink)}
.calc .row button[aria-pressed=true]{background:var(--ink);color:var(--beam)}
.calc .res{background:#fff;border:2px dashed var(--ink);border-radius:16px;padding:14px 16px;font-size:17px}
.calc .res b{font:900 28px Rubik;color:var(--act2)}
.case{display:grid;grid-template-columns:150px minmax(0,1fr);gap:18px;align-items:center;background:#fff;border:3px solid var(--ink);border-radius:22px;padding:16px;margin:20px 0}
.case img{width:150px;height:150px;object-fit:cover;border-radius:16px}
.case p{margin:0 0 8px;font-size:16.5px}.case .sum{font:800 18px Rubik;color:var(--act2)}
@media(max-width:700px){.how,.inst .stage,.case{grid-template-columns:minmax(0,1fr)}.inst .stage svg{max-width:200px;justify-self:center}.when{grid-template-columns:minmax(0,1fr)}.case img{width:100%;height:auto;aspect-ratio:4/3}.cmp{font-size:15px}.cmp th,.cmp td{padding:9px}}
'''
HOW = '''<div class="how st-open" id="how">
<svg viewBox="0 0 360 200" role="img" aria-label="שרטוט של שסתום אל חוזר בתוך צינור ביוב">
<rect x="10" y="70" width="340" height="70" rx="10" fill="#e9eef1" stroke="#0f1c26" stroke-width="4"/>
<text x="70" y="60" text-anchor="middle" font-family="Rubik" font-size="14" font-weight="700" fill="#56636b">← לביוב</text><text x="300" y="60" text-anchor="middle" font-family="Rubik" font-size="14" font-weight="700" fill="#56636b">מהבית</text>
<rect x="168" y="70" width="10" height="70" fill="#0f1c26"/>
<rect id="flap" x="170" y="74" width="8" height="62" rx="3" fill="#c4401c"/>
<g class="drops" fill="#1d8fae"><circle class="drop" cx="300" cy="118" r="6"/><circle class="drop" cx="300" cy="100" r="5"/><circle class="drop" cx="300" cy="125" r="4"/></g>
<g id="rat"><g transform="translate(40,104)"><ellipse cx="22" cy="10" rx="22" ry="12" fill="#5b4a3c"/><circle cx="44" cy="4" r="9" fill="#5b4a3c"/><circle cx="47" cy="1" r="2" fill="#fff"/><circle cx="40" cy="-5" r="5" fill="#7a6656"/><path d="M0 12 C-20 18,-30 6,-40 14" stroke="#7a6656" stroke-width="3" fill="none"/></g></g>
<g class="xmark" stroke="#c4401c" stroke-width="7" stroke-linecap="round"><path d="M145 30 l26 26 M171 30 l-26 26"/></g>
</svg>
<div><div class="sw" role="group" aria-label="מצב השסתום"><button type="button" data-s="open" aria-pressed="true">💧 מורידים מים</button><button type="button" data-s="rat" aria-pressed="false">🐀 חולדה מנסה לעלות</button></div>
<div data-h="open"><h3>מורידים מים – הדש נפתח</h3><p>המים דוחפים את הדש ועוברים לביוב בלי שום הפרעה. אחרי שהם עוברים, הדש נסגר מעצמו.</p></div><div data-h="rat" hidden><h3>חולדה מנסה לעלות – הדש נשאר סגור</h3><p>מהצד של הביוב אי אפשר לפתוח את הדש. החולדה נתקעת בצינור ולא מגיעה לאסלה, וגם ריחות וג׳וקים נשארים בחוץ.</p></div></div></div>'''
SVGS = [
 '<svg viewBox="0 0 200 160" aria-hidden="true"><rect x="20" y="90" width="160" height="50" rx="8" fill="#5b6b74"/><rect x="70" y="60" width="60" height="34" rx="6" fill="#ffd24a" stroke="#0f1c26" stroke-width="3"/><text x="100" y="82" text-anchor="middle" font-family="Rubik" font-weight="800" font-size="14">4 צול</text><circle cx="150" cy="40" r="22" fill="none" stroke="#ffd24a" stroke-width="5"/><path d="M166 56 l16 16" stroke="#ffd24a" stroke-width="6" stroke-linecap="round"/></svg>',
 '<svg viewBox="0 0 200 160" aria-hidden="true"><rect x="20" y="60" width="160" height="50" rx="8" fill="#e9eef1" stroke="#0f1c26" stroke-width="3"/><path d="M40 85 h120" stroke="#1d8fae" stroke-width="8" stroke-dasharray="14 10" stroke-linecap="round"/><path d="M30 130 h140" stroke="#ffd24a" stroke-width="4"/><path d="M30 122 v16 M170 122 v16" stroke="#ffd24a" stroke-width="4"/><text x="100" y="152" text-anchor="middle" font-family="Rubik" font-size="13" fill="#fff">מדידת קוטר</text></svg>',
 '<svg viewBox="0 0 200 160" aria-hidden="true"><rect x="20" y="60" width="160" height="50" rx="8" fill="#e9eef1" stroke="#0f1c26" stroke-width="3"/><rect x="60" y="64" width="50" height="42" rx="6" fill="#c4401c"/><path d="M110 70 h20 M110 85 h20 M110 100 h20" stroke="#ffd24a" stroke-width="5" stroke-linecap="round"/><path d="M150 85 h-30" stroke="#fff" stroke-width="4"/><text x="100" y="140" text-anchor="middle" font-family="Rubik" font-size="13" fill="#fff">סיליקון והחדרה</text></svg>',
 '<svg viewBox="0 0 200 160" aria-hidden="true"><rect x="20" y="60" width="160" height="50" rx="8" fill="#e9eef1" stroke="#0f1c26" stroke-width="3"/><rect x="88" y="62" width="12" height="46" fill="#c4401c"/><rect x="120" y="20" width="44" height="36" rx="6" fill="#ffd24a" stroke="#0f1c26" stroke-width="3"/><path d="M130 20 v-8 a12 12 0 0 1 24 0 v8" fill="none" stroke="#0f1c26" stroke-width="4"/><text x="100" y="140" text-anchor="middle" font-family="Rubik" font-size="13" fill="#fff">נעילת ביטחון</text></svg>',
 '<svg viewBox="0 0 200 160" aria-hidden="true"><rect x="20" y="60" width="160" height="50" rx="8" fill="#e9eef1" stroke="#0f1c26" stroke-width="3"/><circle cx="60" cy="85" r="7" fill="#1d8fae"/><circle cx="90" cy="85" r="7" fill="#1d8fae"/><circle cx="120" cy="85" r="7" fill="#1d8fae"/><circle cx="100" cy="30" r="20" fill="#1f9d55"/><path d="M90 30 l7 7 l13 -14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><text x="100" y="140" text-anchor="middle" font-family="Rubik" font-size="13" fill="#fff">בדיקת זרימה</text></svg>']
STEPS = [
 ('איתור פתח הביקורת', 'אני מאתר את בור הביוב של הבית ואת פתח ה-4 צול שמוביל אליו מהאסלה. ככל שהפתח עמוק יותר או מוסתר מתחת לריצוף, ההתקנה מורכבת יותר, ולכן זה הדבר הראשון שאני בודק.', 'כ-10 דקות'),
 ('ניקוי ובדיקת הקוטר', 'מנקה את קצה הצינור מלכלוך ומשקעים, ומודד את הקוטר הפנימי. כך אני יודע בוודאות אם צריך שסתום של 4 צול או של 6 צול, ושהוא ייאטם עד הסוף.', 'כ-10 דקות'),
 ('סיליקון והחדרה', 'מורח חומר סיליקוני על פתח השסתום, כדי שייכנס בקלות וייצמד היטב לדפנות הצינור, ומחדיר אותו פנימה עד שהוא יושב במקום בלי רווחים.', 'כ-15 דקות'),
 ('בדיקת נעילת הביטחון', 'מוודא שהשסתום מאובטח ושנעילת הביטחון שלו פתוחה ועובדת. שסתום שנשאר נעול בטעות חוסם גם את מי הביוב, ולכן זה שלב שאני אף פעם לא מדלג עליו.', 'כ-5 דקות'),
 ('בדיקת זרימה מהאסלה', 'מורידים מים כמה פעמים ומוודאים שהמים עוברים חופשי ושהדש נסגר מיד אחריהם. רק כשהכול תקין השסתום מוכן לשימוש, ואתם מקבלים עליו אחריות.', 'כ-5 דקות')]
INST = '<div class="inst" id="s3"><h3>כך מתקינים שסתום אל חוזר – שלב אחר שלב</h3><p style="margin:0;color:#c9d4da">כל ההתקנה לוקחת בדרך כלל פחות משעה. לחצו על שלב או עברו עם החצים.</p>\n<div class="bar" role="tablist">' + ''.join(f'<button type="button" data-i="{i}" aria-label="שלב {i+1}: {t}">{i+1}</button>' for i,(t,_,_) in enumerate(STEPS)) + '</div>\n' + ''.join(f'<div class="stage" data-i="{i}"{"" if i==0 else " hidden"}>{sv}<div><h4>{i+1}. {t}</h4><p>{p_}</p><span class="t">⏱ {d}</span></div></div>' for i, ((t, p_, d), sv) in enumerate(zip(STEPS, SVGS))) + '\n<div class="nav"><button type="button" id="inext">השלב הבא ←</button><button type="button" id="iprev">→ השלב הקודם</button></div></div>'
JS = r'''const S=[...document.querySelectorAll('.inst .stage')];
const bars=[...document.querySelectorAll('.inst .bar button')];let cur=0;
const go=i=>{cur=i;S.forEach((x,j)=>x.hidden=j!==i);bars.forEach((b,j)=>{b.classList.toggle('done',j<i);b.toggleAttribute('aria-current',j===i);if(j===i)b.setAttribute('aria-current','step')});iprev.disabled=i===0;inext.disabled=i===S.length-1};
bars.forEach(b=>b.onclick=()=>go(+b.dataset.i));inext.onclick=()=>go(Math.min(cur+1,S.length-1));iprev.onclick=()=>go(Math.max(cur-1,0));go(0);
const hw=document.getElementById('how'),sb=[...hw.querySelectorAll('.sw button')];
const sh=k=>{hw.className='how st-'+k;hw.querySelectorAll('[data-h]').forEach(x=>x.hidden=x.dataset.h!==k);sb.forEach(b=>b.setAttribute('aria-pressed',b.dataset.s===k))};sb.forEach(b=>b.onclick=()=>sh(b.dataset.s));sh('open');
'''
body = f'''<h2 id="s0">התקנת שסתום אל חוזר לביוב – פתרון נגד חולדות מהאסלה</h2>
<p>בכל פעם שמזמינים אותי ללכוד חולדה שעלתה מהאסלה, אני ממליץ על הפתרון הזה, כי הלכידה עצמה היא פתרון חד פעמי, אבל השסתום הוא פתרון שמרחיק חולדות לצמיתות. ככה בעצם אני יכול למנוע מהבעיה הזו לחזור על עצמה, וזה חוסך לכם אלפי שקלים בשנה על הצורך בלכידת והדברת חולדות.</p>
<h2 id="s1">מה זה שסתום אל חוזר לביוב?</h2>
<p>השסתום הזה הוא התקן במידת 4-6 צול שעשוי מפלסטיק (שסתום באפלו) או נירוסטה, ומיועד להתקנה בתוך בור הביוב. התפקיד העיקרי שלו זה למנוע חדירה של חולדות לתוך הדירה או הבית הפרטי דרך הביוב, שם חיות רוב החולדות שבסביבת הבית שלכם (חולדות החוף). מצד אחד זה מאפשר זרימת מים תקינה מהאסלה לביוב, ומצד שני זה מונע כל אפשרות שהחולדות יוכלו לעלות דרך הצנרת לבית.</p>
{HOW}
<h2 id="s2">היתרונות של שסתום אל חוזר למניעת עליית חולדות מהביוב</h2>
<p>מעבר לכך שהשסתום מונע מעבר של חולדות לצנרת <a href="#">ולאסלה</a>, הוא גם מונע חדירה של מזיקים אחרים שיכולים להגיע מהביוב, כמו למשל ג'וקים ואפילו נחשים. בגלל שהוא חוסם מעבר של כל חומר במעלה הצנרת (כולל מי ביוב), הוא גם מונע ריחות רעים שעולים מהאסלה. אבל היתרון הכי גדול זה החיסכון שהוא יוצר לאורך שנים, כי מתקינים אותו בעלות חד פעמית, ולא צריך יותר להזמין לוכד חולדות כדי שיתפוס את המכרסמים שעולים מהביוב.</p>
<h2 id="s5">האם יש חסרונות לשסתום אל חוזר נגד חולדות?</h2>
<p>לשסתום הנירוסטה אין חסרונות, ולכן הוא האחד שאני נוטה להשתמש בו. לעומת זאת, לשסתום באפלו (פלסטיק) יש כמה חסרונות: קודם כל, הקוטר הפנימי שלו קצת קטן יותר מהקוטר הרגיל של הצינור, לכן אם התרגלתם להשליך מגבונים לחים לאסלה, כדאי שתימנעו מזה, כי זה עלול לעשות סתימה. דבר שני, בגלל שהוא עשוי מפלסטיק, שסתום הבאפלו נשחק מהר יותר, ולכן צריך להחליף אותו אחרי כמה שנים טובות.</p>
<h2 id="s4">מתי צריך להתקין שסתום אל חוזר לביוב?</h2>
<p>אז איך תדעו האם השסתום הזה אכן מתאים לכם ויסייע לכם? הנה המקרים שבהם תוכלו להיות בטוחים ששסתום אל חוזר הוא הפתרון הנכון:</p>
<div class="when">
<div><b><i>1.</i> הימצאות חולדות בביוב</b><p>אם היה אצלכם לוכד חולדות שאכן וידא כי יש חולדות בביוב, כמובן שהתקן שכזה נדרש כדי למנוע מהן לעלות לבית מהאסלה. <a href="#">אפשר להדביר את החולדות</a> בעזרת רעלים בביוב, אבל זה פתרון זמני. השסתום הוא פתרון לתמיד.</p></div>
<div><b><i>2.</i> בעיית חולדות חוזרת ונשנית</b><p>התקן אל חוזר למערכת הביוב יוכל לוודא שאתם לא תצטרכו עוד לסבול מהבעיה שלא הצלחתם לפתור ביעילות עד היום. אם החולדות עולות מהאסלה פעם אחרי פעם, השסתום הוא הדבר היחידי שימנע את זה.</p></div>
<div><b><i>3.</i> חולדות אצל השכנים</b><p>אם יש בשכונה שלכם בעיית חולדות באופן כללי, סביר להניח שהן מגיעות מהביוב, וההתקן ישמור על הבית שלכם מוגן. מומלץ להתקין אותו לפני שתמצאו חולדה רטובה שעלתה אליכם מהביוב.</p></div>
<div><b><i>4.</i> שיפוץ בבית</b><p>אם אתם משפצים את הבית, זו הזדמנות מצוינת לשלב את ההתקן הזה ולמנוע הגעת חולדות בעתיד. באופן כללי עבודות שיפוץ עלולות למשוך מזיקים ומכרסמים, ובכל מקרה ישנה התעסקות עם הצנרת, אז ההתקנה הזו יכולה להיות למעשה חלק בלתי נפרד מהשיפוץ.</p></div>
</div>
<h2 id="s3">איך מתקינים שסתום אל חוזר בביוב?</h2>
<p>דבר ראשון אני מורח חומר סיליקוני על פתח השסתום כדי שיחדור בקלות וייצמד כמו שצריך לצנרת. אחרי שווידאתי שהוא מאובטח כמו שצריך, נשאר לי רק לוודא שנעילת הביטחון שלו עובדת כמו שצריך, לוודא שהוא מאפשר מעבר מים תקין ונסגר כמו שצריך. אם הכל תקין, הוא מוכן לשימוש.</p>
{INST}
<figure class="pic" style="grid-template-columns:minmax(0,1fr)"><img src="img/install.jpg" alt="אל חוזר לביוב נגד חולדות" width="630" height="628" loading="lazy" style="aspect-ratio:4/3"><figcaption>תהליך ההתקנה של שסתום אל חוזר נגד חולדות</figcaption></figure>
<h2 id="s6">כמה עולה התקנת שסתום אל חוזר?</h2>
<p>עלות התקנת שסתום אל חוזר היא 850 ₪ + מע״מ, כולל השסתום, ההתקנה והאחריות. אם החולדה עדיין בבית, אפשר לשלב באותו ביקור גם ניסיון לכידה, ואז הלכידה והשסתום יחד עולים 1,200–1,500 ₪ + מע״מ. מדובר בתשלום חד פעמי, שזה כמעט שווה ערך ל-2-3 לכידות מכרסמים.</p>
<div class="prices"><div><span>שסתום אל חוזר</span><b>850 ₪</b><small>+ מע״מ · כולל התקנה ואחריות</small></div><div class="best"><span>לכידה + שסתום אל חוזר</span><b>1,200–1,500 ₪</b><small>+ מע״מ · באותו ביקור</small></div></div>
<h2 id="s8">דוגמה להצעת מחיר להתקנת שסתום אל חוזר כולל לכידה</h2>
<div class="case"><img src="img/rat-toilet.jpg" alt="חולדה שנלכדה אחרי שעלתה מהאסלה" width="400" height="392" loading="lazy"><div><p>הזמינו אותי לבית פרטי בתל אביב <a href="#">ללכידת חולדה</a> שהתבצרה בחדר השירותים. אמרתי ללקוח מיד לסגור את הדלת ולשים מגבת רטובה מתחתיה כדי שהחולדה לא תברח, והגעתי לבית תוך פחות משעה. היה לי ברור שהחולדה שתפסתי שם יצאה מהאסלה, והלקוח סיפר לי שזו לא הפעם הראשונה שזה קרה לו, אז המלצתי להתקין לו שסתום אל חוזר. הראיתי לו את השסתום, הסברתי לו איך זה עובד, והוא היה מעוניין.</p><p class="sum">לכידת החולדה יחד עם התקנת שסתום אל חוזר באותו ביקור עלתה 1,200 ₪ + מע״מ.</p></div></div>
<h2 id="s9">למה להזמין את הלוכד להתקנת שסתום נגד חולדות בביוב?</h2>
<p>יש לי ניסיון של למעלה מ-10 שנים בלכידת חולדות ובהתקנת שסתומי אל חוזר, ואני יכול להתקין אותם בכל מערכת ביוב שקיימת בהצלחה רבה. עזרתי כבר למאות ישראלים לפתור את בעיית החולדות מהביוב לצמיתות, ואני יכול לעזור גם לכם. אני זמין 24/6, אז דברו איתי עכשיו, קבלו הצעת מחיר, ואוכל להגיע אליכם כבר היום להתקנת השסתום בביוב שלכם.</p>
{form('חולדה עלתה מהאסלה?', 'משאירים פרטים, ואני חוזר עם הצעת מחיר לשסתום', 'הצעת מחיר לשסתום אל חוזר')}
{faq(FAQ, 's7', 'שאלות ששאלו אותי לקוחות על שסתום אל חוזר לביוב')}'''
toc = [('s1', 'מה זה שסתום אל חוזר'), ('s5', 'חסרונות'), ('s4', 'מתי צריך להתקין'), ('s3', 'איך מתקינים'), ('s6', 'מחיר ומחשבון'), ('s7', 'שאלות נפוצות')]
hero_html = hero('לוכד חולדות', 'שסתום אל חוזר', 'הרחקת חולדות', 'שסתום אל חוזר לביוב', 'פתרון נגד חולדות מהאסלה – מתקינים פעם אחת',
  'כדי למנוע מחולדות לעלות מהאסלה, אפשר להתקין שסתום אל חוזר לביוב, שלמעשה מונע מעבר של כל גורם – שפכים, ריחות רעים, מזיקים ומכרסמים – בחזרה לאסלה.',
  'install.jpg', 'התקנת שסתום אל חוזר בבור ביוב', 630, 628, 'התקנה בבור ביוב בחצר')
now = '''<section class="now" aria-label="חולדה באסלה עכשיו"><div class="wrap">
<h2>חולדה באסלה עכשיו?</h2>
<div><b>סגרו את המכסה</b>ושימו עליו משקל כבד, כמו ארגז או שק.</div>
<div><b>אל תורידו מים</b>זה רק דוחף אותה פנימה ומוציא אותה שוב.</div>
<div><b>סגרו את דלת החדר</b>ושימו מגבת רטובה ברווח שמתחת לדלת.</div>
<div><b>התקשרו אליי</b>לכידה עכשיו, ואחר כך מתקינים שסתום.</div>
</div></section>'''
sch = schema('doc/שסתום-אל-חוזר', 'שסתום אל חוזר לביוב', desc, [('דף הבית', '/'), ('לוכד חולדות', '/לוכד-חולדות'), ('שסתום אל חוזר', '/doc/שסתום-אל-חוזר')], FAQ, '2024-01-01', 'install.jpg')
extra = sib('ממשיכים מכאן', 'עוד על חולדות שמגיעות מהצנרת', [('🚽', 'חולדה באסלה', 'מה עושים ברגע הראשון'), ('🔧', 'חולדה בצנרת', 'רעשים בתוך הקירות והצינורות'), ('🛡️', 'הרחקת חולדות', 'איטום וחסימת הדרכים לבית'), ('🧪', 'הדברת חולדות', 'כשיש הרבה חולדות בבניין')])
n = page('/home/claude/mc/design/p-valve/index.html', title='אל חוזר לביוב נגד חולדות [4 או 6 צול] מחיר זול☑️ | הלוכד', desc=desc, css=css, schema_tag=sch, hero=hero_html, now=now, body=body, toc=toc, extra_sections=extra, js=JS)
print('ok', n)
