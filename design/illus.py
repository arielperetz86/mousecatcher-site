# ספריית איורים קטנים (SVG) לרכיבים באתר הלוכד
import re
K = '#1d1d1b'
def _w(inner):
    return ('<svg class="ill" viewBox="0 0 72 72" aria-hidden="true" focusable="false">'
            '<circle cx="36" cy="36" r="34" fill="var(--ill-bg,#f6edda)"/>'
            f'<g fill="none" stroke="{K}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>')
A = 'fill="var(--c1,#b5432f)"'
B = 'fill="#fff"'
I = {
 'mouse': f'<ellipse cx="36" cy="42" rx="17" ry="11" {B}/><circle cx="24" cy="28" r="6" {B}/><circle cx="20" cy="40" r="1.6" fill="{K}"/><path d="M19 44l-6 1M53 44c8 0 9 8 3 10"/><circle cx="14" cy="44" r="2" {A} stroke="none"/>',
 'rat': f'<path d="M14 46c0-12 10-20 24-20 10 0 18 8 18 18H22z" {B}/><circle cx="22" cy="30" r="5" {B}/><circle cx="21" cy="40" r="1.6" fill="{K}"/><path d="M56 44c6 0 8 6 4 10s-12 2-14 6"/><path d="M28 46v5M44 46v5"/>',
 'drop': f'<ellipse cx="26" cy="44" rx="5" ry="3" {A}/><ellipse cx="40" cy="48" rx="5" ry="3" {A}/><ellipse cx="46" cy="38" rx="5" ry="3" {A}/><ellipse cx="32" cy="34" rx="4" ry="2.6" {A}/><circle cx="50" cy="22" r="7" {B}/><path d="M55 27l5 5"/>',
 'pipe': f'<path d="M14 26h26a10 10 0 0 1 10 10v22" {B}/><path d="M14 38h22a2 2 0 0 1 2 2v18"/><path d="M14 22v20M34 58h20"/><circle cx="44" cy="52" r="3" {A} stroke="none"/>',
 'toilet': f'<rect x="22" y="14" width="18" height="14" rx="3" {B}/><path d="M18 30h34c0 10-7 16-17 16S18 40 18 30z" {B}/><path d="M28 46l-2 12h18l-2-12"/><circle cx="48" cy="22" r="4" {A} stroke="none"/>',
 'roof': f'<path d="M10 38L36 16l26 22" {B}/><path d="M18 34v22h36V34"/><path d="M24 30l24 0M20 36l32 0" stroke="var(--c1,#b5432f)"/><rect x="30" y="44" width="12" height="12"/>',
 'ceiling': f'<path d="M12 22h48" stroke-width="5"/><path d="M18 22v6h36v-6"/><path d="M26 28v4M36 28v4M46 28v4"/><path d="M28 48c0-6 4-10 10-10s10 4 10 10H28z" {B}/><path d="M24 54h28" stroke-dasharray="3 5"/>',
 'wall': f'<path d="M12 18h48v38H12z" {B}/><path d="M12 30h48M12 43h48M30 18v12M46 30v13M24 43v13M44 43v13"/><circle cx="38" cy="50" r="4" fill="{K}"/>',
 'ac': f'<rect x="12" y="20" width="48" height="20" rx="5" {B}/><path d="M18 34h36"/><path d="M24 46c0 4-3 4-3 8M36 46c0 4-3 4-3 8M48 46c0 4-3 4-3 8" stroke="var(--c1,#b5432f)"/>',
 'balcony': f'<path d="M14 40h44v16H14z" {B}/><path d="M22 40v16M30 40v16M38 40v16M46 40v16"/><path d="M20 40V18h32v22"/><path d="M36 18v22"/>',
 'yard': f'<circle cx="44" cy="26" r="12" fill="#cfe3c0"/><path d="M44 38v18"/><path d="M10 56h52"/><path d="M14 56l6-10 6 10M24 56l5-8 5 8" stroke="var(--c1,#b5432f)"/>',
 'office': f'<rect x="18" y="14" width="30" height="44" rx="2" {B}/><path d="M24 22h6M36 22h6M24 32h6M36 32h6M24 42h6M36 42h6"/><path d="M30 58v-8h6v8"/><path d="M48 30h8v28h-8"/>',
 'shop': f'<path d="M14 28l4-12h36l4 12z" {B}/><path d="M14 28c0 4 5 6 9 3 4 3 9 3 13 0 4 3 9 3 13 0 4 3 9 1 9-3" stroke="var(--c1,#b5432f)"/><path d="M18 34v22h36V34M30 56V42h12v14"/>',
 'kitchen': f'<rect x="14" y="16" width="44" height="40" rx="3" {B}/><path d="M36 16v40M14 34h44"/><path d="M30 24v4M42 24v4M30 42v4M42 42v4"/><circle cx="48" cy="48" r="3" {A} stroke="none"/>',
 'cage': f'<rect x="12" y="24" width="48" height="26" rx="3" {B}/><path d="M20 24v26M28 24v26M36 24v26M44 24v26M52 24v26"/><path d="M12 50h48" stroke-width="4"/><path d="M60 26l4-6" stroke="var(--c1,#b5432f)"/>',
 'snap': f'<rect x="12" y="38" width="48" height="12" rx="2" {B}/><path d="M18 38c0-10 8-16 18-16s18 6 18 16"/><circle cx="42" cy="44" r="4" {A} stroke="none"/>',
 'glue': f'<rect x="14" y="26" width="44" height="26" rx="4" {B}/><path d="M22 36c4 4 8-4 12 0s8 4 12 0" stroke="var(--c1,#b5432f)"/><path d="M28 18l16 0"/>',
 'box': f'<rect x="12" y="26" width="48" height="26" rx="5" {B}/><path d="M12 34h48"/><rect x="16" y="40" width="10" height="12" rx="2" fill="{K}"/><circle cx="50" cy="30" r="2" fill="{K}"/><path d="M48 18v8h6v-8a3 3 0 0 0-6 0z" stroke="var(--c1,#b5432f)"/>',
 'poison': f'<path d="M28 14h16M30 14v10l-8 10v20a4 4 0 0 0 4 4h20a4 4 0 0 0 4-4V34l-8-10V14" {B}/><circle cx="36" cy="42" r="5" {A} stroke="none"/><path d="M31 50l10-4M31 46l10 4"/>',
 'mesh': f'<rect x="14" y="14" width="44" height="44" rx="4" {B}/><path d="M14 25h44M14 36h44M14 47h44M25 14v44M36 14v44M47 14v44" stroke-width="2"/>',
 'seal': f'<path d="M14 50h44" stroke-width="5"/><path d="M24 50V30a12 12 0 0 1 24 0v20" {B}/><path d="M28 50c0-6 4-8 8-8s8 2 8 8" fill="var(--c1,#b5432f)" stroke="none"/>',
 'door': f'<rect x="22" y="12" width="28" height="46" rx="2" {B}/><circle cx="44" cy="36" r="2" fill="{K}"/><path d="M18 58h36M22 54h28" stroke="var(--c1,#b5432f)"/>',
 'ear': f'<path d="M24 30a12 12 0 1 1 22 7c-3 4-6 5-6 10a6 6 0 0 1-12 0" {B}/><path d="M50 20c4 4 4 12 0 16M56 16c7 7 7 21 0 28" stroke="var(--c1,#b5432f)"/>',
 'nose': f'<path d="M30 14c0 14-10 20-10 28a8 8 0 0 0 16 2 8 8 0 0 0 16-2" {B}/><path d="M44 20c4 2 4 6 0 8s-4 6 0 8M54 16c4 2 4 6 0 8s-4 6 0 8" stroke="var(--c1,#b5432f)"/>',
 'bite': f'<rect x="16" y="28" width="40" height="16" rx="8" {B} transform="rotate(-30 36 36)"/><path d="M33 31l6 10M30 38h12" stroke="var(--c1,#b5432f)"/>',
 'moon': f'<path d="M46 14a22 22 0 1 0 12 30A18 18 0 0 1 46 14z" fill="#fff3c4"/><circle cx="22" cy="22" r="1.5" fill="{K}"/><circle cx="16" cy="40" r="1.5" fill="{K}"/>',
 'sun': f'<circle cx="36" cy="36" r="11" fill="#ffd46b"/><path d="M36 12v6M36 54v6M12 36h6M54 36h6M19 19l4 4M49 49l4 4M19 53l4-4M49 23l4-4"/>',
 'snow': '<path d="M36 12v48M15 24l42 24M15 48l42-24M30 16l6 6 6-6M30 56l6-6 6 6"/>',
 'flower': f'<circle cx="36" cy="30" r="6" {A}/><circle cx="36" cy="18" r="6" {B}/><circle cx="48" cy="30" r="6" {B}/><circle cx="24" cy="30" r="6" {B}/><circle cx="36" cy="42" r="6" {B}/><path d="M36 48v12M36 56c-6-2-10-6-10-10"/>',
 'leaf': f'<path d="M18 54C18 30 30 18 56 16c0 26-14 38-38 38z" fill="#f2b56b"/><path d="M18 54L44 28"/>',
 'food': f'<path d="M14 44h44l-4 12H18z" {B}/><path d="M22 44c0-10 6-16 14-16s14 6 14 16"/><circle cx="30" cy="38" r="2" {A} stroke="none"/><circle cx="40" cy="36" r="2" {A} stroke="none"/>',
 'phone': f'<rect x="24" y="12" width="24" height="48" rx="5" {B}/><path d="M32 52h8"/><path d="M50 22c4 2 6 6 6 10M52 16c6 3 10 9 10 16" stroke="var(--c1,#b5432f)"/>',
 'eye': f'<path d="M10 36s10-16 26-16 26 16 26 16-10 16-26 16S10 36 10 36z" {B}/><circle cx="36" cy="36" r="7" {A}/>',
 'shield': f'<path d="M36 12l20 8v14c0 14-9 22-20 26-11-4-20-12-20-26V20z" {B}/><path d="M27 36l6 6 12-13" stroke="var(--c1,#b5432f)"/>',
 'hand': f'<path d="M24 58V30a4 4 0 0 1 8 0v-6a4 4 0 0 1 8 0v4a4 4 0 0 1 8 0v18c0 8-6 12-12 12z" {B}/><path d="M24 40l-6-6a4 4 0 0 0-6 5l12 14"/>',
 'cat': f'<path d="M18 26l4-12 8 8h12l8-8 4 12v16a18 14 0 0 1-36 0z" {B}/><circle cx="29" cy="34" r="2" fill="{K}"/><circle cx="43" cy="34" r="2" fill="{K}"/><path d="M33 40h6M16 40h8M48 40h8"/>',
 'wave': f'<rect x="14" y="26" width="14" height="20" rx="3" {B}/><path d="M36 26c4 6 4 14 0 20M44 20c7 9 7 23 0 32M52 14c10 12 10 32 0 44" stroke="var(--c1,#b5432f)"/>',
 'light': f'<path d="M26 32a10 10 0 1 1 20 0c0 6-4 8-4 14H30c0-6-4-8-4-14z" fill="#fff3c4"/><path d="M30 52h12M32 58h8"/><path d="M36 10v4M18 18l3 3M54 18l-3 3"/>',
 'clock': f'<circle cx="36" cy="36" r="20" {B}/><path d="M36 24v12l8 6" stroke="var(--c1,#b5432f)"/>',
 'search': f'<circle cx="32" cy="32" r="14" {B}/><path d="M42 42l12 12" stroke-width="5"/><path d="M26 30a6 6 0 0 1 6-6" stroke="var(--c1,#b5432f)"/>',
 'car': f'<path d="M12 44l6-14a6 6 0 0 1 5-4h26a6 6 0 0 1 5 4l6 14v8H12z" {B}/><path d="M18 38h36"/><circle cx="24" cy="52" r="5" fill="{K}"/><circle cx="48" cy="52" r="5" fill="{K}"/><path d="M30 30h12" stroke="var(--c1,#b5432f)"/>',
 'building': f'<rect x="14" y="18" width="22" height="40" {B}/><rect x="36" y="28" width="22" height="30" {B}/><path d="M20 26h4M28 26h2M20 34h4M28 34h2M20 42h4M28 42h2M42 36h4M50 36h2M42 44h4M50 44h2"/><path d="M10 58h52" stroke="var(--c1,#b5432f)"/>',
 'mole': f'<path d="M10 52h52"/><path d="M18 52a18 14 0 0 1 36 0" {B}/><circle cx="28" cy="44" r="1.6" fill="{K}"/><path d="M20 44h-6"/><path d="M48 52c4-6 8-6 12 0" stroke="var(--c1,#b5432f)"/>',
}
KW = [
 ('car', 'רכב|מכונית'), ('building', 'בבניין|בניין מגורים|חדר אשפה|ועד הבית'),
 ('toilet', 'אסלה'), ('mole', 'חפרפרת|חולד ארץ'), ('poison', 'רעל'), ('box', 'תיבת|תיבות|האכלה'), ('glue', 'דבק'),
 ('cage', 'כלוב|הומני|שחרור|לשחרר'), ('snap', 'קפיץ|מלכודת|מלכודות'), ('mesh', 'רשת|אוורור|חלון'),
 ('seal', 'אטימה|אוטמים|אוטם|צמר פלדה|פתחים|פתח'), ('door', 'דלת'), ('ac', 'מזגן|מיזוג|תעלות|תעלה|מנוע'),
 ('toilet', 'אסלה'), ('pipe', 'צנרת|צינור|ביוב|ניקוז|מרזב'), ('roof', 'גג|רעפים'), ('ceiling', 'תקרה|תקרת'),
 ('wall', 'קיר|גבס|בלוקים'), ('balcony', 'מרפסת|קומה|קרקע'), ('kitchen', 'מטבח|ארון|כיור|מזווה|מדיח|תנור|מקרר'),
 ('shop', 'מסעדה|חנות|מרכול|עסק|קפה'), ('office', 'משרד|בניין|מחסן|לוגיסטיקה|מפעל'), ('yard', 'חצר|גינה|עץ|עצי|גזם|פרי|גדר'),
 ('drop', 'גללים|צואה|קקי|פסים'), ('nose', 'ריח'), ('bite', 'נשיכה|ננשכ|שטיפה|חיטוי|רופא|פלסטר'), ('cat', 'חתול'),
 ('wave', 'אולטרסוני'), ('light', 'אור ו|אור '), ('ear', 'רעש|שומעים|שמעתם|קול|שריטות|ריצה|גרירה|כרסום|צעדים'),
 ('snow', 'חורף'), ('flower', 'אביב'), ('sun', 'קיץ'), ('leaf', 'סתיו'),
 ('moon', 'לילה|חצות|שקיעה|זריחה|ביום|שעה|שעות'), ('food', 'מזון|אוכל|דגנים|קמח|פיתיון|חמאת|שוקולד|נקניק|שאריות|פחים|קומפוסט'),
 ('phone', 'וואטסאפ|תאם|מתקשרים|לתאם'), ('eye', 'ראיתי|ראיתם|מצלמים|מזהים'), ('hand', 'ביד|ידיים|כפפות|לתפוס'),
 ('shield', 'מניעה|למנוע|מגן|בטוח|סכנ|סיכון'), ('clock', 'דקות|זמן|מהר'), ('rat', 'חולד|עכברוש'), ('mouse', 'עכבר'),
]
def pick(text, used=None):
    for k, rx in KW:
        if re.search(rx, text) and (used is None or k not in used):
            if used is not None: used.add(k)
            return k
    for k in ('search', 'shield', 'eye', 'clock', 'phone'):
        if used is None or k not in used:
            if used is not None: used.add(k)
            return k
    return 'search'
def kw(text, used):
    for k, rx in KW:
        if re.search(rx, text) and k not in used: return k
def svg(text, used=None, title=None):
    used = set() if used is None else used
    k = (kw(title, used) if title else None) or kw(text, used)
    if k: used.add(k); return _w(I[k])
    return _w(I[pick(text, used)])
CSS = ('<style id="ill-css">.ill{width:56px;height:56px;flex:none;display:block}'
       '.k-cards>div .ill,.k-mo>div .ill,.kv li .ill{float:left;margin:0 10px 6px 0;width:52px;height:52px}'
       '.k-pick button .ill,.k-tabs button .ill{width:40px;height:40px;margin:0 auto 6px}.k-pick button,.k-tabs button{display:flex;flex-direction:column;align-items:center;text-align:center}'
       '.k-tabs button .ill{width:30px;height:30px;margin:0 0 4px}'
       '.k-cmp h3 .ill,.k-met b .ill,.k-acc summary .ill{width:40px;height:40px;display:inline-block;vertical-align:middle;margin-inline-end:8px}'
       '.k-steps>div .ill{grid-row:span 2;width:48px;height:48px}'
       '.k-tl li .ill{width:44px;height:44px;margin:0 auto 6px}'
       '@media(max-width:700px){.k-tl li .ill{margin:0 0 6px}}</style>')
# בדיקה עצמית אינטראקטיבית: שאלה אחת בכל פעם, עם איור
QCSS = ('<style id="sc-css">.sc{border:3px solid var(--ink,#1d1d1b);border-radius:22px;background:#fff;margin:18px 0;overflow:hidden}'
        '.sc-top{display:flex;align-items:center;gap:10px;padding:12px 16px;background:var(--ink,#1d1d1b);color:#fff;font:700 15px Rubik,sans-serif}'
        '.sc-bar{flex:1;height:10px;border-radius:99px;background:#ffffff33;overflow:hidden}.sc-bar i{display:block;height:100%;width:0;background:var(--c2,#f2c94c);transition:width .3s}'
        '.sc-q{display:grid;grid-template-columns:110px 1fr;gap:16px;align-items:center;padding:20px 18px}.sc-q[hidden]{display:none}.sc-q .ill{width:110px;height:110px}'
        '.sc-q p{margin:0 0 14px;font:700 18px/1.55 Rubik,sans-serif}.sc-b{display:flex;gap:10px;flex-wrap:wrap}'
        '.sc-b button{flex:1;min-width:120px;font:800 17px Rubik,sans-serif;border:3px solid var(--ink,#1d1d1b);border-radius:14px;padding:12px;cursor:pointer;background:#fff}'
        '.sc-b button.y{background:var(--c1,#b5432f);color:#fff}.sc-b.col{flex-direction:column}.sc-b.col button{width:100%;font-size:16px;text-align:center}.sc-b button:hover{background:var(--c2,#f2c94c)}.sc-b button:active{transform:translateY(2px)}'
        '.sc-r{padding:20px 18px;text-align:center}.sc-r[hidden]{display:none}.sc-g{width:200px;max-width:70%;display:block;margin:0 auto 6px}'
        '.sc-r h3{font:900 22px Rubik,sans-serif;margin:4px 0 8px}.sc-r p{margin:0 auto 14px;max-width:560px;line-height:1.7}'
        '.sc-r a,.sc-r button{display:inline-block;font:800 16px Rubik,sans-serif;border:3px solid var(--ink,#1d1d1b);border-radius:14px;padding:10px 18px;margin:4px;text-decoration:none;cursor:pointer}'
        '.sc-r a{background:#25d366;color:#1d1d1b}.sc-r button{background:#fff}'
        '@media(max-width:560px){.sc-q{grid-template-columns:1fr;text-align:center;justify-items:center}.sc-q .ill{width:90px;height:90px}.sc-b{width:100%}}</style>')
QJS = ('<script id="sc-js">document.querySelectorAll(".scq").forEach(function(s){var q=s.querySelectorAll(".sc-q"),n=q.length,i=0,c=0,bar=s.querySelector(".sc-bar i"),st=s.querySelector(".sc-st"),r=s.querySelector(".sc-r"),R=JSON.parse(s.dataset.r);'
       'function show(){q.forEach(function(x,k){x.hidden=k!==i});bar.style.width=(i/n*100)+"%";st.textContent=i<n?"שאלה "+(i+1)+" מתוך "+n:"התוצאה שלכם"}'
       's.addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;if(b.dataset.v!==undefined){c+=+b.dataset.v;i++;if(i<n)return show();'
       'q.forEach(function(x){x.hidden=true});var t=R[0];R.forEach(function(x){if(c>=x[0])t=x});r.querySelector("h3").textContent=t[1];r.querySelector("p").textContent=t[2];'
       'r.querySelector(".nd").setAttribute("transform","rotate("+(-90+180*c/(+s.dataset.max||n))+" 100 100)");r.hidden=false;bar.style.width="100%";st.textContent="התוצאה שלכם"}'
       'else if(b.classList.contains("again")){i=0;c=0;r.hidden=true;show()}});show()});</script>')
GAUGE = ('<svg class="sc-g" viewBox="0 0 200 112" aria-hidden="true"><path d="M20 100a80 80 0 0 1 53-75" stroke="#7bc47f" stroke-width="18" fill="none"/>'
         '<path d="M78 23a80 80 0 0 1 44 0" stroke="#f2c94c" stroke-width="18" fill="none"/><path d="M127 25a80 80 0 0 1 53 75" stroke="#d9534f" stroke-width="18" fill="none"/>'
         '<g class="nd" transform="rotate(-90 100 100)"><path d="M100 100V34" stroke="#1d1d1b" stroke-width="6" stroke-linecap="round"/></g><circle cx="100" cy="100" r="9" fill="#1d1d1b"/></svg>')
def scan(qs, results, title='בדיקה מהירה', keep_id=''):
    import json, html as H
    used = set(); qh = []; mx = 0
    for k, q in enumerate(qs):
        if isinstance(q, str): q, opts = q, [('כן', 1), ('לא', 0)]
        else: q, opts = q
        mx += max(v for _, v in opts)
        yn = len(opts) == 2 and all(len(o) < 6 for o, _ in opts)
        bt = ''.join(f'<button type="button" data-v="{v}"{" class=y" if (yn and o == "כן") else ""}>{o}</button>' for o, v in opts)
        qh.append(f'<div class="sc-q"{"" if k == 0 else " hidden"}>{svg(q, used)}<div><p>{q}</p><div class="sc-b{"" if yn else " col"}">{bt}</div></div></div>')
    r = H.escape(json.dumps(results, ensure_ascii=False))
    return (f'<div class="scq"{(" id=" + chr(34) + keep_id + chr(34)) if keep_id else ""} data-r="{r}" data-max="{mx}"><div class="sc-top"><span>{title}</span><span class="sc-bar"><i></i></span><span class="sc-st"></span></div>'
            f'{"".join(qh)}<div class="sc-r" hidden>{GAUGE}<h3></h3><p></p><a href="https://wa.me/972559378507">שלחו לי תמונה בוואטסאפ</a><button type="button" class="again">לבדוק שוב</button></div></div>')
