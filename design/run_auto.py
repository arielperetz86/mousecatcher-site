import sys, re, html, json
sys.path.insert(0, '/home/claude/mc/design')
import build_auto as A
from cities_cfg import C
only = sys.argv[1:]
rep = {}
for n, cfg in enumerate(C):
    if only and cfg['dir'] not in only: continue
    try:
        p = A.build(n, cfg)
    except Exception as e:
        print('X', cfg['city'], repr(e)); continue
    s = open(p, encoding='utf-8').read()
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script(?![^>]*ld)[\s\S]*?</script>|<style[\s\S]*?</style>', '', s)))
    bad = []
    for k in ['אנחנו', 'שלנו', 'אנו ', 'נגיע', 'אצלנו', 'אלינו', '24 שעות', '24/7', 'u003c', 'ש"ח', '15 שנ', 'מאיתנו', 'אותנו', 'נשמח', 'ביממה']:
        bad += [k + ': ' + ' '.join(m.split()) for m in re.findall('.{0,45}' + re.escape(k) + '.{0,20}', t)]
    bad = [b for b in bad if 'שאנחנו פוגשים בשטח' not in b]
    low = re.findall(r'(?<!\d)([1-3]\d\d) ₪', t)
    rep[cfg['city']] = (len(t.split()), bad, low)
    print(cfg['city'], len(t.split()), 'מילים', 'נמוך:' + ','.join(low) if low else '', *bad, sep='\n  ' if bad else ' ')
