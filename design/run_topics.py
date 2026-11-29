import sys, re, html, os
sys.path.insert(0, '/home/claude/mc/design')
import build_auto as A
from topics_cfg import T
for n, c in enumerate(T):
    try: p = A.build_topic(n, c)
    except Exception as e: print('X', c['h1'], repr(e)); continue
    t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<script(?![^>]*ld)[\s\S]*?</script>|<style[\s\S]*?</style>', '', open(p, encoding='utf-8').read())))
    bad = [k + ': ' + ' '.join(m.split()) for k in ['אנחנו', 'שלנו', 'אנו ', 'נגיע', 'אצלנו', 'אלינו', '24 שעות', 'ביממה', 'מובטח', '100%', '15 שנ', 'הזול ביותר', 'רק אנ', 'בשבת', 'סופי שבוע'] for m in re.findall('.{0,40}' + re.escape(k) + '.{0,20}', t) if 'שאנחנו פוגשים' not in m and 'משלנו' not in m]
    print(c['h1'], len(t.split()), *bad, sep=' | ')
