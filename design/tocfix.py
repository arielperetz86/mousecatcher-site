import re,sys
CSS='\n/* תוכן עניינים סגור כברירת מחדל */\n.toc summary{font:800 17px Rubik;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:10px}.toc summary::-webkit-details-marker{display:none}.toc summary::after{content:"";width:10px;height:10px;border-right:3px solid var(--ink);border-bottom:3px solid var(--ink);transform:rotate(45deg) translateY(-3px);transition:transform .2s;margin-inline-end:6px}.toc[open] summary::after{transform:rotate(-135deg) translateY(-3px)}\n'
def fix(s):
    s=re.sub(r'<nav class="toc" aria-label="תוכן העמוד"><b>בעמוד הזה</b>(<ol>[\s\S]*?</ol>)</nav>',r'<details class="toc"><summary>בעמוד הזה</summary>\1</details>',s)
    if 'תוכן עניינים סגור' not in s and '<details class="toc">' in s: s=s.replace('</style>',CSS+'</style>',1)
    return s

# "מה חדש" – כמו באתר הישן: העמודים שעודכנו לאחרונה (באתר החי ייבנה אוטומטית מתאריכי העדכון)
NEWS = [('הדברת חולדות', '/doc/הדברת-חולדות', '19.03.2026'), ('הדברת עכברים', '/doc/הדברת-עכברים', '16.03.2026'),
        ('אודות', '/doc/אודות', '23.02.2026'), ('נשיכת חולדה', '/doc/נשיכת-חולדה', '17.02.2026'),
        ('קקי של עכבר או חולדה', '/doc/קקי-של-עכבר-או-חולדה', '08.02.2026'), ('חולדה במזגן', '/doc/חולדה-במזגן', '08.02.2026')]
NEWS_CSS = '\n/* מה חדש */\n.news{border:3px solid var(--ink);border-radius:22px;background:#fff;padding:20px 22px;box-shadow:6px 6px 0 var(--beam)}.news h2{margin:2px 0 14px;font-size:clamp(22px,2vw,26px)}.news ol{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.news li a{display:flex;flex-direction:column;gap:4px;height:100%;padding:12px 14px;border:2px solid var(--line);border-radius:14px;color:var(--ink);text-decoration:none;transition:border-color .15s}.news li a:hover{border-color:var(--act2)}.news b{font:800 16.5px Rubik}.news time{font-size:13.5px;color:var(--mute)}@media(max-width:800px){.news ol{grid-template-columns:1fr 1fr}}@media(max-width:520px){.news{padding:16px}.news ol{grid-template-columns:1fr;gap:8px}.news li a{flex-direction:row;justify-content:space-between;align-items:center}}\n'
def news_html():
    return ('<section class="band newsband" style="padding-top:0"><div class="wrap"><div class="news"><p class="kicker">עמודים שעודכנו לאחרונה</p><h2>מה חדש באתר</h2><ol>'
            + ''.join(f'<li><a href="{u}"><b>{t}</b><time datetime="{d[6:]}-{d[3:5]}-{d[:2]}">עודכן {d}</time></a></li>' for t, u, d in NEWS) + '</ol></div></div></section>\n')
def add_news(s):
    if 'class="news"' in s: return s
    i = s.find('<div class="editor" id="editor">')
    if i >= 0:
        j = s.find('</section>', i) + len('</section>')
        s = s[:j] + '\n' + news_html() + s[j:]
    elif '<section class="band faq"' in s:
        s = s.replace('<section class="band faq"', news_html() + '<section class="band faq"', 1)
    else: return s
    return s.replace('</style>', NEWS_CSS + '</style>', 1)
_fix0 = fix
def fix(s): return add_news(_fix0(s))

if __name__=='__main__':
    for f in sys.argv[1:]:
        s=open(f,encoding='utf-8').read();t=fix(s)
        if t!=s: open(f,'w',encoding='utf-8').write(t);print('תוקן',f)
