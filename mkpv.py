import os, re, hashlib, shutil, urllib.parse, sys
S='/home/claude/mc/site/'; O='/home/claude/mc/sitepv/'; os.makedirs(O+'assets',exist_ok=True)
pages=[os.path.relpath(r,S) for r,_,f in os.walk(S) if 'index.html' in f and '/fonts' not in r]
pageset={('' if p=='.' else p) for p in pages}
new=set()
def asset(fp):
    h=hashlib.md5(open(fp,'rb').read()).hexdigest()[:10]; n=f'assets/{h}{os.path.splitext(fp)[1]}'
    if not os.path.exists(O+n): shutil.copy(fp,O+n); new.add(n)
    return n
LIC=asset(S+'img/license-yehuda.jpg'); cj=open(S+'common.js').read()
only=sys.argv[1:]
for p in pages:
    d='' if p=='.' else p
    if only and d not in only: continue
    depth=0 if not d else d.count('/')+1; up='../'*depth
    s=open(S+(d+'/' if d else '')+'index.html').read()
    def rw(m):
        attr,u=m.group(1),m.group(2); path=urllib.parse.unquote(u.split('#')[0]); frag=('#'+u.split('#')[1]) if '#' in u else ''; t=path.strip('/')
        if t in pageset: return f'{attr}="{up}{t+"/" if t else ""}index.html{frag}"'
        if os.path.isfile(S+t): return f'{attr}="{up}{asset(S+t)}"'
        return m.group(0)
    s=re.sub(r'(href|src)="(/[^"]*)"',rw,s)
    s=re.sub(r'url\(/fonts/','url('+up+'fonts/',s)
    cn=f'assets/common{depth}.js'
    if not os.path.exists(O+cn): open(O+cn,'w').write(re.sub(r'"/[^"]*img/license-yehuda\.jpg"', '"'+up+LIC+'"', cj)); new.add(cn)
    s=re.sub(r'src="(?:\.\./)*assets/[0-9a-f]+\.js"', f'src="{up}{cn}"', s)
    os.makedirs(O+d,exist_ok=True); open(O+(d+'/' if d else '')+'index.html','w').write(s)
print('NEW', sorted(new))
