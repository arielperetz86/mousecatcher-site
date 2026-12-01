{
const LOGO='<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="22" fill="#ffd24a"/><circle cx="24" cy="24" r="15" fill="none" stroke="#0f1c26" stroke-width="3"/><path d="M24 2v8M24 38v8M2 24h8M38 24h8" stroke="#0f1c26" stroke-width="3" stroke-linecap="round"/><path d="M15 28c0-5 4-9 9-9 3 0 5 1 6 3l4-2-1 5c1 1 1 2 1 3 0 2-2 3-4 3H18c-2 0-3-1-3-3z" fill="#0f1c26"/><circle cx="31" cy="25" r="1.3" fill="#ffd24a"/><path d="M15 29c-3 1-5 3-4 6" fill="none" stroke="#0f1c26" stroke-width="2" stroke-linecap="round"/></svg>';
const H='index.html',X='#';
const top=`<header class="top"><div class="wrap">
<a class="logo" href="${H}">${LOGO}<span>הלוכד<small>לכידת עכברים וחולדות 24/6</small></span></a>
<nav class="menu" id="menu" aria-label="תפריט ראשי">
<a href="${H}">דף הבית</a><a href="${X}">אודות</a>
<div class="dd"><a href="${X}">הדברת מכרסמים</a><button type="button" class="ddb" aria-expanded="false" aria-label="תת-תפריט הדברת מכרסמים">▾</button><ul><li><a href="${X}">הדברת חולדות</a></li><li><a href="${X}">הדברת עכברים</a></li><li><a href="${X}">הדברת חפרפרת</a></li><li><a href="${X}">חולדות בגג רעפים</a></li></ul></div>
<div class="dd"><a href="${X}">לוכד חולדות</a><button type="button" class="ddb" aria-expanded="false" aria-label="תת-תפריט לוכד חולדות">▾</button><ul><li><a href="${X}">חולדה ברכב</a></li><li><a href="${X}">חולדה במטבח</a></li><li><a href="${X}">חולדות בבניין</a></li><li><a href="${X}">חולדה באסלה</a></li><li><a href="${X}">חולדה במזגן</a></li></ul></div>
<div class="dd"><a href="${X}">הרחקת מכרסמים</a><button type="button" class="ddb" aria-expanded="false" aria-label="תת-תפריט הרחקת מכרסמים">▾</button><ul><li><a href="${X}">הרחקת חולדות</a></li><li><a href="${X}">הרחקת עכברים</a></li></ul></div>
<div class="dd"><a href="${X}">פינוי פגרים</a><button type="button" class="ddb" aria-expanded="false" aria-label="תת-תפריט פינוי פגרים">▾</button><ul><li><a href="${X}">פינוי עכבר מת</a></li></ul></div>
<a href="${X}">מחירון</a><a href="${X}">אזורי שירות</a><a href="${X}">המלצות</a><a href="${X}">מדריכים</a><a href="${X}">צור קשר</a></nav>
<a class="tel" href="tel:0559706833">055-970-6833 ☎</a>
<button class="burger" type="button" aria-label="פתיחת תפריט" aria-controls="menu">☰</button>
</div></header>`;
const col=(t,items,l)=>`<div><h2 class="fh2">${l?`<a href="${X}">${t}</a>`:t}</h2><ul>${items.map(i=>`<li><a href="${X}">${i}</a></li>`).join('')}</ul></div>`;
const foot=`<div class="tape" aria-hidden="true"></div><footer><div class="wrap"><div class="cols">
<div><a class="logo" href="${H}">${LOGO}<span>הלוכד</span></a><p style="margin:14px 0 10px;max-width:30ch">לכידת עכברים וחולדות בבית ובעסק, 24 שעות ביממה, כל השבוע חוץ משבת, בכל הארץ.</p><ul><li><a href="tel:0559706833">055-970-6833</a></li><li><a href="${X}">הלוכד - לכידת עכברים</a></li><li><a href="${X}">אודות</a></li><li><a href="${X}">צור קשר</a></li></ul></div>
${col('שירותים',['לוכד חולדות','הדברת עכברים','הדברת חולדות','הדברת מכרסמים','פינוי פגרים','פינוי עכבר מת','מחירון'])}
${col('אזורי שירות',['לוכד עכברים בתל אביב','לוכד עכברים בירושלים','לוכד עכברים בחיפה','לוכד עכברים בראשון לציון','לוכד עכברים בבאר שבע','לוכד עכברים בנתניה','כל האזורים'],1)}
${col('מדריכים',['איך יודעים שיש עכבר בבית','קקי של עכבר או חולדה','האם עכברים חוזרים','רעל עכברים','מלכודת עכברים','שסתום אל חוזר','כל המדריכים'],1)}
</div><div class="legal"><span>© הלוכד</span><a href="${X}">הצהרת נגישות</a><a href="${X}">תנאי שימוש</a><a href="${X}">מדיניות פרטיות</a></div></div></footer>
<div class="mbar"><a href="tel:0559706833">☎ חייגו עכשיו</a><a href="https://wa.me/972559378507?text=%D7%94%D7%99%D7%99%20%D7%94%D7%92%D7%A2%D7%AA%D7%99%20%D7%9E%D7%94%D7%90%D7%AA%D7%A8%20%D7%A9%D7%9C%20%D7%94%D7%9C%D7%95%D7%9B%D7%93">וואטסאפ</a></div>
<button class="a11y" aria-label="תפריט נגישות">♿</button>
<div class="cookie" id="ck"><span>האתר משתמש בעוגיות לשיפור הגלישה. <a href="${X}">מדיניות פרטיות</a></span><button type="button">הבנתי</button></div>`;
document.querySelector('.burger').addEventListener('click',()=>document.getElementById('menu').classList.toggle('open'));
for(const d of document.querySelectorAll('.dd>.ddb'))d.addEventListener('click',()=>{const o=d.parentNode.classList.toggle('open');d.setAttribute('aria-expanded',o)});
document.querySelector('#ck button').addEventListener('click',()=>document.getElementById('ck').remove());
const T0=Date.now();for(const f of document.querySelectorAll('form.form'))f.addEventListener('submit',async e=>{e.preventDefault();if(f.dataset.busy)return;f.dataset.busy=1;const b=f.querySelector('button[type=submit]');if(b)b.disabled=true;const fd=new FormData(f);fd.append('t',T0);fd.append('w','');const h=document.querySelector('h1');fd.append('pg',(h?h.textContent:document.title).trim());let ok=false;try{const r=await fetch('/lead.php',{method:'POST',body:fd});ok=(await r.json()).ok}catch(x){}if(ok){f.classList.add('sent');return}delete f.dataset.busy;if(b)b.disabled=false;let m=f.querySelector('.ferr');if(!m){m=document.createElement('p');m.className='ferr';m.style.cssText='color:#b3261e;font-weight:700;margin:8px 0 0';f.appendChild(m)}m.innerHTML='השליחה לא הצליחה. אפשר להתקשר: <a href="tel:0559706833">055-970-6833</a>'});
for(const c of document.querySelectorAll('[data-car]')){const t=c.querySelector('.track');const step=()=>t.firstElementChild.getBoundingClientRect().width+18;
c.querySelector('.next').addEventListener('click',()=>t.scrollBy({left:-step(),behavior:'smooth'}));
c.querySelector('.prev').addEventListener('click',()=>t.scrollBy({left:step(),behavior:'smooth'}))}
for(const b of document.querySelectorAll('[data-lic]'))b.addEventListener('click',e=>{e.preventDefault();let d=document.getElementById('licd');if(!d){document.body.insertAdjacentHTML('beforeend','<dialog class="licd" id="licd" aria-label="רישיון מדביר"><img src="/img/license-yehuda.jpg" alt="רישיון מדביר במבנים ובשטח פתוח של יהודה פוזאילוב, מספר 3639" width="900" height="573"><button type="button">סגירה</button></dialog>');d=document.getElementById('licd');d.querySelector('button').onclick=()=>d.close();d.onclick=ev=>{if(ev.target===d)d.close()}}d.showModal()});
}

/* תפריט נופל רחב (בעמודה של אזורי שירות ומדריכים): כשיש יותר מ-8 קישורים הם מוצגים בעמודות. בנייד הרשימה נפתחת בלחיצה על החץ */
{
const s=document.createElement('style');
s.textContent='nav.menu{position:relative}.dd:has(li:nth-child(9)){position:static}.dd:has(li:nth-child(9)) ul{grid-template-columns:repeat(3,minmax(0,1fr));gap:2px 6px;inset-inline-start:auto;inset-inline-end:0;margin-top:0;width:min(720px,94vw);max-height:70vh;overflow-y:auto}.dd:has(li:nth-child(9)):hover ul,.dd:has(li:nth-child(9)):focus-within ul,.dd.open:has(li:nth-child(9)) ul{display:grid}.dd:has(li:nth-child(9)) ul a{padding:7px 10px;font-size:15px}@media(max-width:1180px){nav.menu.open .dd:has(li:nth-child(9)) ul,nav.menu.open .dd:has(li:nth-child(9)):hover ul,nav.menu.open .dd:has(li:nth-child(9)):focus-within ul{display:none;grid-template-columns:repeat(2,minmax(0,1fr));width:auto;max-height:none;overflow:visible}nav.menu.open .dd.open:has(li:nth-child(9)) ul{display:grid}}';
document.head.appendChild(s);
}
