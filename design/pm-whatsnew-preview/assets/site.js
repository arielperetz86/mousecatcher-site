(function(){
  var ls={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
  // אישור עוגיות – פס קטן בתחתית, לא חוסם גלישה
  if(!ls.get('pm_cookies')){
    var c=document.createElement('div');c.className='ck';c.setAttribute('role','region');c.setAttribute('aria-label','הודעת עוגיות');
    c.innerHTML='<span>האתר משתמש בעוגיות לשיפור הגלישה. <a href="/מדיניות-פרטיות">מדיניות פרטיות</a></span><button type="button" class="ck-ok">אישור</button><button type="button" class="ck-no">רק הכרחיות</button>';
    document.body.appendChild(c);
    c.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;ls.set('pm_cookies',b.className==='ck-ok'?'all':'necessary');c.remove()});
  }
  // תפריט נגישות
  var opts=[['a11y-big','הגדלת טקסט'],['a11y-bigger','טקסט גדול מאוד'],['a11y-contrast','ניגודיות גבוהה'],['a11y-gray','גווני אפור'],['a11y-links','הדגשת קישורים'],['a11y-heads','הדגשת כותרות'],['a11y-font','גופן קריא'],['a11y-still','עצירת אנימציות']];
  var st={};try{st=JSON.parse(ls.get('pm_a11y')||'{}')}catch(e){}
  function apply(){opts.forEach(function(o){document.documentElement.classList.toggle(o[0],!!st[o[0]])})}
  apply();
  var w=document.createElement('div');w.className='a11y';
  var h='<button type="button" class="a11y-btn" aria-expanded="false" aria-controls="a11y-panel" aria-label="תפריט נגישות"><svg aria-hidden="true" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="4.5" r="1.8"></circle><path d="M5 8.5h14M12 8.5v6M12 14.5l-3.5 6M12 14.5l3.5 6"></path></svg></button><div id="a11y-panel" class="a11y-panel" hidden><strong>נגישות</strong>';
  opts.forEach(function(o){h+='<button type="button" data-k="'+o[0]+'" aria-pressed="false">'+o[1]+'</button>'});
  h+='<button type="button" data-k="reset">איפוס</button><a href="/הצהרת-נגישות">הצהרת נגישות</a></div>';
  w.innerHTML=h;document.body.appendChild(w);
  var btn=w.querySelector('.a11y-btn'),panel=w.querySelector('.a11y-panel');
  function sync(){panel.querySelectorAll('button[data-k]').forEach(function(b){if(b.dataset.k!=='reset')b.setAttribute('aria-pressed',st[b.dataset.k]?'true':'false')})}
  sync();
  btn.addEventListener('click',function(){var open=panel.hidden;panel.hidden=!open;btn.setAttribute('aria-expanded',open?'true':'false')});
  panel.addEventListener('click',function(ev){var b=ev.target.closest('button[data-k]');if(!b)return;var k=b.dataset.k;if(k==='reset')st={};else{st[k]=!st[k];if(k==='a11y-big'&&st[k])st['a11y-bigger']=false;if(k==='a11y-bigger'&&st[k])st['a11y-big']=false}ls.set('pm_a11y',JSON.stringify(st));apply();sync()});
  document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&!panel.hidden){panel.hidden=true;btn.setAttribute('aria-expanded','false');btn.focus()}});
})();