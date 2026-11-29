# מחזיר לעמודים שאינם ערים את התמונות שלהם מהאתר הישן
import json, re, os, hashlib, glob
from PIL import Image
from topics_cfg import T
d = json.load(open('/home/claude/mc/bk/mousecatcher-crawl.json'))['pages']
SKIP = re.compile(r'icon|logo|whatsapp|yehuda|license|sitelogo|banner', re.I)
def md5(p): return hashlib.md5(open(p, 'rb').read()).hexdigest()
# תמונות שכבר בשימוש בעמודי הערים ובדף הבית
usedh = set()
for p in glob.glob('c-*/img/*') + glob.glob('home/img/*'):
    try: usedh.add(md5(p))
    except Exception: pass
CSS = '<style id="pf-css">.pf{margin:22px auto;max-width:720px}.pf img{display:block;width:100%;height:auto;border:3px solid var(--ink,#1d1d1b);border-radius:18px;box-shadow:8px 8px 0 var(--c2,#f2c94c)}.pg{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:22px 0}.pg .pf{margin:0}.pg .pf figcaption{font-size:13.5px}.pf figcaption{font:700 15px Rubik,sans-serif;margin-top:10px;text-align:center;color:var(--mute,#555)}</style>'
rep = []
for t in T:
    dr = 'p-' + t['dir']; f = dr + '/index.html'
    s = open(f).read()
    if 'class="pf"' in s: continue
    old = d.get(t['url']) or d.get(t['url'] + '/')
    if not old: rep.append((t['h1'], 'אין עמוד ישן')); continue
    imgs, seen = [], set()
    for src, alt in re.findall(r'<img[^>]+src="([^"]+)"[^>]*alt="([^"]*)"', old['html']):
        if SKIP.search(src) or src in seen: continue
        seen.add(src); lp = '/home/claude/mc/imgs' + src
        if not os.path.exists(lp): continue
        h = md5(lp)
        if h in usedh: continue
        usedh.add(h); imgs.append((lp, alt.strip() or t['h1']))
    if not imgs: rep.append((t['h1'], 0)); continue
    os.makedirs(dr + '/img', exist_ok=True); figs = []
    for k, (lp, alt) in enumerate(imgs):
        im = Image.open(lp).convert('RGB')
        if im.width > 900: im = im.resize((900, round(im.height * 900 / im.width)))
        nm = f'pic{k + 1}.webp'; im.save(f'{dr}/img/{nm}', 'WEBP', quality=78)
        figs.append(f'<figure class="pf"><img src="img/{nm}" alt="{alt}" width="{im.width}" height="{im.height}" loading="lazy"><figcaption>{alt}</figcaption></figure>')
    # מפזרים את התמונות אחרי הפסקה הראשונה של כותרות התוכן
    hs = [m.end() for m in re.finditer(r'<h2 id="s\d+">.*?</h2>\s*<p>.*?</p>', s, flags=re.S)]
    if not hs: rep.append((t['h1'], 'אין מקום')); continue
    n = min(len(hs), len(figs)); groups = [figs[i::n] for i in range(n)]
    step = len(hs) / n; pos = [hs[int(i * step)] for i in range(n)]
    for p, g in sorted(zip(pos, groups), reverse=True):
        fg = g[0] if len(g) == 1 else '<div class="pg">' + ''.join(g) + '</div>'
        s = s[:p] + fg + s[p:]
    s = s.replace('</head>', CSS + '</head>', 1)
    open(f, 'w').write(s); rep.append((t['h1'], len(figs)))
print(rep)
