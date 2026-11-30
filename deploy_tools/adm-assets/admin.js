// ממשק הניהול – חיפוש עמודים, עורך עשיר, מונים לגוגל ועורך תפריט
(function () {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // חיפוש ברשימת העמודים
  const pq = $('#pq');
  if (pq) pq.addEventListener('input', () => { const q = pq.value.trim().toLowerCase(); let n = 0; $$('[data-q]').forEach(r => { r.hidden = !!q && !r.dataset.q.includes(q); if (!r.hidden) n++; }); const e = $('#pnone'); if (e) e.hidden = n > 0; });

  // לידים: חיפוש, סימון הכל, פעולות על המסומנים
  const lq = $('#lq');
  if (lq) lq.addEventListener('input', () => { const q = lq.value.trim().toLowerCase(); $$('.lead[data-q]').forEach(r => r.hidden = !!q && !r.dataset.q.includes(q)); });
  const lbulk = $('.lbulk'), lall = $('#lall');
  const syncBulk = () => { const n = $$('.lead input[name="ids[]"]:checked').length; if (lbulk) lbulk.hidden = n === 0; };
  if (lall) lall.addEventListener('change', () => { $$('.lead:not([hidden]) input[name="ids[]"]').forEach(c => c.checked = lall.checked); syncBulk(); });
  document.addEventListener('change', e => { if (e.target.matches('.lead input[name="ids[]"]')) syncBulk(); });

  // אישור לפני מחיקה
  document.addEventListener('click', e => { const b = e.target.closest('[data-confirm]'); if (b && !confirm(b.dataset.confirm)) e.preventDefault(); });

  // הודעת "נשמר" נעלמת לבד
  const toast = $('.toast'); if (toast) setTimeout(() => { toast.style.opacity = '0'; setTimeout(() => toast.remove(), 700); }, 6000);

  // מונים ותצוגת גוגל
  const upd = () => {
    $$('[data-count]').forEach(el => {
      const max = +el.dataset.count, n = el.value.length, c = $('.cnt[data-for="' + el.id + '"]');
      if (c) { c.textContent = n + ' תווים · מומלץ עד ' + max + (n > max ? ' – ארוך מדי, גוגל יקצר' : ''); c.className = 'cnt ' + (n > max ? 'warn' : n > max * 0.5 ? 'good' : ''); }
    });
    const t = $('#ti'), d = $('#de');
    if (t) $('.serp-t').textContent = t.value.length > 62 ? t.value.slice(0, 60) + '…' : t.value;
    if (d) $('.serp-d').textContent = d.value.length > 158 ? d.value.slice(0, 155) + '…' : d.value;
  };
  $$('[data-count]').forEach(el => el.addEventListener('input', upd)); upd();

  // אזהרה לפני יציאה בלי שמירה
  let dirty = false; const markDirty = () => dirty = true;
  $$('#editform input,#editform textarea').forEach(el => el.addEventListener('input', markDirty));
  window.addEventListener('beforeunload', e => { if (dirty) { e.preventDefault(); e.returnValue = ''; } });
  $$('form').forEach(f => f.addEventListener('submit', () => dirty = false));

  // עורך עשיר בעברית
  const ed = $('#ed');
  if (ed && window.tinymce) {
    const tk = ed.dataset.uploadTk;
    tinymce.init({
      selector: '#ed', license_key: 'gpl', language: 'he-IL', language_url: '/adm-assets/tinymce/langs/he_IL.js', directionality: 'rtl',
      base_url: '/adm-assets/tinymce', suffix: '.min', promotion: false, branding: false,
      height: Math.max(520, window.innerHeight - 220), min_height: 420,
      menubar: 'edit insert format table view',
      plugins: 'lists advlist link image table code fullscreen wordcount searchreplace visualblocks directionality charmap autolink media',
      toolbar: 'undo redo | blocks | bold italic underline | forecolor backcolor | alignright aligncenter alignleft | bullist numlist outdent indent | link image media table | removeformat | visualblocks code fullscreen',
      block_formats: 'פסקה=p; כותרת 2=h2; כותרת 3=h3; כותרת 4=h4',
      content_css: '/style.css', content_style: 'body{padding:16px 20px;background:#fff}',
      valid_elements: '*[*]', extended_valid_elements: '*[*]',
      valid_children: '+body[style|script|section|aside|svg|div|form|figure|nav],+a[div|span|img|svg|b|small|i|strong|em|p],+button[*],+p[div|svg],+span[div|svg],+label[*]',
      verify_html: false, protect: [/<script[\s\S]*?<\/script>/g, /<svg[\s\S]*?<\/svg>/g, /<style[\s\S]*?<\/style>/g],
      entity_encoding: 'raw', convert_urls: false, relative_urls: false, remove_script_host: false, element_format: 'html',
      xss_sanitization: false, sandbox_iframes: false, convert_unsafe_embeds: false, allow_unsafe_link_target: true,
      link_default_target: '', link_assume_external_targets: false, link_title: false,
      image_caption: false, image_dimensions: true, image_advtab: false, automatic_uploads: true, paste_data_images: true,
      images_file_types: 'jpg,jpeg,png,webp,gif', file_picker_types: 'image',
      images_upload_handler: (blob) => new Promise((ok, no) => {
        const fd = new FormData(); fd.append('file', blob.blob(), blob.filename());
        fetch('/admin/upload', { method: 'POST', body: fd, headers: { 'X-TK': tk } }).then(r => r.json()).then(j => j.location ? ok(j.location) : no(j.error || 'ההעלאה נכשלה')).catch(() => no('ההעלאה נכשלה'));
      }),
      setup: e => e.on('change input undo redo', markDirty)
    });
  }

  // עורך התפריט
  const tree = $('#mtree');
  if (tree) {
    let items = JSON.parse(tree.dataset.items || '[]');
    const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    const row = (it, path) => `<div class="mrow"><span class="grip" title="גררו כדי להזיז" aria-hidden="true">⋮⋮</span>
      <input class="mt" value="${esc(it.t)}" placeholder="שם בתפריט" aria-label="שם בתפריט" data-p="${path}">
      <input class="mu" value="${esc(it.u)}" list="pagelist" placeholder="עמוד או כתובת" aria-label="קישור" data-p="${path}">
      <span class="mbtns"><button type="button" data-a="up" data-p="${path}" title="למעלה">↑</button><button type="button" data-a="down" data-p="${path}" title="למטה">↓</button>${path.includes('.') ? `<button type="button" data-a="out" data-p="${path}" title="להוציא לתפריט הראשי">⇤</button>` : `<button type="button" data-a="in" data-p="${path}" title="להכניס כתת-פריט של הפריט שמעליו">⇥</button>`}<button type="button" class="del" data-a="del" data-p="${path}" title="מחיקה">✕</button></span></div>`;
    const get = p => { const [a, b] = p.split('.').map(Number); return b === undefined ? [items, a] : [items[a].c, b]; };
    const draw = () => {
      tree.innerHTML = items.map((it, i) => `<div class="mi" draggable="true" data-i="${i}">${row(it, String(i))}<div class="mkids">${(it.c || []).map((c, j) => `<div class="mi" draggable="true" data-i="${i}.${j}">${row(c, i + '.' + j)}</div>`).join('')}</div><button type="button" class="addkid" data-a="kid" data-p="${i}">+ תת-פריט</button></div>`).join('');
      $('#mpreview').innerHTML = items.map(it => `<span class="pi">${esc(it.t)}${it.c && it.c.length ? ' ▾<small>' + it.c.map(c => esc(c.t)).join(' · ') + '</small>' : ''}</span>`).join('');
      $('#menujson').value = JSON.stringify(items);
    };
    tree.addEventListener('input', e => { const p = e.target.dataset.p; if (!p) return; const [arr, i] = get(p); arr[i][e.target.classList.contains('mt') ? 't' : 'u'] = e.target.value; $('#menujson').value = JSON.stringify(items); $('#mpreview').innerHTML = items.map(it => `<span class="pi">${esc(it.t)}${it.c && it.c.length ? ' ▾<small>' + it.c.map(c => esc(c.t)).join(' · ') + '</small>' : ''}</span>`).join(''); dirty = true; });
    tree.addEventListener('click', e => {
      const b = e.target.closest('button[data-a]'); if (!b) return; const p = b.dataset.p, a = b.dataset.a; dirty = true;
      if (a === 'kid') { items[+p].c = items[+p].c || []; items[+p].c.push({ t: '', u: '' }); draw(); return; }
      const [arr, i] = get(p);
      if (a === 'up' && i > 0) [arr[i - 1], arr[i]] = [arr[i], arr[i - 1]];
      if (a === 'down' && i < arr.length - 1) [arr[i + 1], arr[i]] = [arr[i], arr[i + 1]];
      if (a === 'del' && confirm('למחוק את "' + (arr[i].t || 'הפריט') + '" מהתפריט?')) arr.splice(i, 1);
      if (a === 'in' && i > 0) { const it = arr.splice(i, 1)[0]; const kids = it.c || []; delete it.c; arr[i - 1].c = (arr[i - 1].c || []).concat([it], kids); }
      if (a === 'out') { const [ti] = p.split('.').map(Number); const it = arr.splice(i, 1)[0]; it.c = []; items.splice(ti + 1, 0, it); }
      draw();
    });
    let dragP = null;
    tree.addEventListener('dragstart', e => { const m = e.target.closest('.mi'); if (!m) return; dragP = m.dataset.i; m.classList.add('drag'); e.dataTransfer.effectAllowed = 'move'; e.stopPropagation(); });
    tree.addEventListener('dragend', () => { $$('.mi', tree).forEach(x => x.classList.remove('drag', 'over')); });
    tree.addEventListener('dragover', e => { const m = e.target.closest('.mi'); if (!m || dragP === null) return; const same = dragP.includes('.') === m.dataset.i.includes('.'); if (!same) return; e.preventDefault(); $$('.mi', tree).forEach(x => x.classList.remove('over')); m.classList.add('over'); });
    tree.addEventListener('drop', e => {
      const m = e.target.closest('.mi'); if (!m || dragP === null) return; e.preventDefault(); const to = m.dataset.i;
      if (dragP.includes('.') !== to.includes('.')) return;
      const [fa, fi] = get(dragP), [ta, ti] = get(to); const it = fa.splice(fi, 1)[0]; ta.splice(fa === ta && fi < ti ? ti : ti, 0, it); dragP = null; dirty = true; draw();
    });
    $('#madd').addEventListener('click', () => { items.push({ t: '', u: '', c: [] }); dirty = true; draw(); const ins = $$('.mt', tree); ins[ins.length - 1].focus(); });
    $('#menuform').addEventListener('submit', e => { $('#menujson').value = JSON.stringify(items); if (items.some(it => !it.t || !it.u)) { if (!confirm('יש פריטים בלי שם או בלי קישור – הם לא יישמרו. להמשיך?')) e.preventDefault(); } });
    draw();
  }
})();
