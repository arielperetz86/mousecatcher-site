# בונה מ-site/ גרסת פריסה ל-uPress: כל העמודים תחת p/, ונתב אחד ב-index.php
import os, re, shutil
SRC='/home/claude/mc/site'; OUT='/home/claude/mc/deploy'
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT+'/p'); os.makedirs(OUT+'/_app')
ROOT_KEEP={'img','assets','fonts'}
pagedirs=[d for d in os.listdir(SRC) if os.path.isdir(f'{SRC}/{d}') and d not in ROOT_KEEP]
for d in pagedirs: shutil.copytree(f'{SRC}/{d}', f'{OUT}/p/{d}')
shutil.copy(f'{SRC}/index.html', f'{OUT}/p/index.html')
for d in ROOT_KEEP:
    if os.path.isdir(f'{SRC}/{d}'): shutil.copytree(f'{SRC}/{d}', f'{OUT}/{d}')
for f in ['style.css','common.js','favicon.svg','favicon.ico','apple-touch-icon.png','og.jpg','404.html','sitemap.xml','robots.txt']: shutil.copy(f'{SRC}/{f}', f'{OUT}/{f}')
shutil.copy(f'{SRC}/lead.php', f'{OUT}/_app/lead.php')
import urllib.parse as U
pref='|'.join([re.escape('/'+d+'/') for d in pagedirs]+[re.escape('/'+U.quote(d)+'/') for d in pagedirs])
pat=re.compile(r'((?:src|href|content|srcset)=\\?["\'])(' + pref + r')([^"\'\\]*?\.(?:jpe?g|webp|png|svg|gif|css|js|woff2?|avif))(\\?["\'])')
abs_pat=re.compile(r'(https://www\.mousecatcher\.co\.il)(' + pref + r')([^"\s]*?\.(?:jpe?g|webp|png|svg|gif|avif))')
n=0
for r,_,fs in os.walk(OUT+'/p'):
    for f in fs:
        if not f.endswith(('.html','.js','.css')): continue
        p=os.path.join(r,f); s=open(p).read()
        s2,k=pat.subn(lambda m:m.group(1)+'/p'+m.group(2)+m.group(3)+m.group(4),s)
        s2,k2=abs_pat.subn(lambda m:m.group(1)+'/p'+m.group(2)+m.group(3),s2)
        n+=k+k2
        if s2!=s: open(p,'w').write(s2)
# הטפסים שולחים ל-/lead
for p in [f'{OUT}/common.js']+[os.path.join(r,f) for r,_,fs in os.walk(OUT) for f in fs if f.endswith('.js')]:
    s=open(p).read()
    if "'/lead.php'" in s: open(p,'w').write(s.replace("'/lead.php'","'/lead'"))
rb=open(f'{OUT}/robots.txt').read().replace('Disallow: /admin/','Disallow: /admin/\nDisallow: /p/*.html\nDisallow: /_app/')
open(f'{OUT}/robots.txt','w').write(rb)
os.remove(OUT+'/_app/lead.php') if False else None
shutil.copy('/home/claude/mc/deploy_tools/index.php', OUT+'/index.php')
print('pagedirs',len(pagedirs),'rewritten refs',n)
