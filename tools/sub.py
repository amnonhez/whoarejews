import re,glob,subprocess
from fontTools.ttLib import TTCollection
O='/home/claude/deploy/fonts/';C='/usr/share/fonts/opentype/noto/'
CV=open('/home/claude/deploy/lang/convert.js',encoding='utf8').read()
CVL=lambda l:re.search(r'^'+l+r':(.*)$',CV,re.M)[1]+MD.split('\n'+l+':{')[1].split('\nko:{')[0]
MD=open('/home/claude/deploy/lang/made.js',encoding='utf8').read()
base=open('/home/claude/deploy/index.html',encoding='utf8').read()+open('/home/claude/deploy/lang/news.js',encoding='utf8').read()+CV+MD+open('/home/claude/film/tr6.txt',encoding='utf8').read()+''.join(chr(i) for i in range(32,383))+'日月火水木金土年曜午前後時分秒월일년요화수목금토오전후시분초한국어日本語‘’“”„«»…–—·×→←↑↓✓✗●○■□、。・「」『』（）！？：；％〜ー'
for l,tag,pre in(('ja','JP','ja'),('ko','KR','ko')):
    t=set(base+open(f'/home/claude/deploy/lang/{l}.js',encoding='utf8').read());t={c for c in t if not 0x590<=ord(c)<0x700}
    if l=='ja':t|={chr(i) for i in range(0x3041,0x3100)}
    own=set(open(f'/home/claude/deploy/lang/{l}.js',encoding='utf8').read()+CVL(l))|set('日月火水木金土年曜午前後時分秒国語日本');t={c for c in t if not 0x4e00<=ord(c)<0xa000 or c in own}
    if l=='ja':t={c for c in t if not 0xac00<=ord(c)<0xd7a4}
    open('/tmp/t.txt','w',encoding='utf8').write(''.join(sorted(t)))
    for fam,wt,w,n in(('Serif','Bold',700,'noto-serif'),('Sans','Regular',400,'noto-sans'),('Sans','Bold',600,'noto-sans')):
        p=f'{C}Noto{fam}CJK-{wt}.ttc';tc=TTCollection(p);i=[k for k,f in enumerate(tc.fonts) if f['name'].getDebugName(1).startswith(f'Noto {fam} CJK {tag}')][0]
        subprocess.run(['pyftsubset',p,f'--font-number={i}','--text-file=/tmp/t.txt','--flavor=woff2',f'--output-file={O}{n}-{tag.lower()}-{w}.woff2'],check=True)
css=open(O+'fonts.css').read()
if 'Noto Serif JP' not in css:
    lat=re.search(r'frank-ruhl-libre-latin-500.*?unicode-range:([^}]*)}',css)[1];gr='U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF'
    r=lambda f,w,u,ur='':f"@font-face{{font-family:'{f}';font-weight:{w};font-display:swap;src:url({u}) format('woff2');{'unicode-range:'+ur if ur else ''}}}\n"
    a=''
    for f,n,ws in(('Noto Serif','noto-serif',(500,800)),('Noto Sans','noto-sans',(400,600,700))):
        for s,ur in(('greek',gr),('latin',lat)):
            for w in ws:a+=r(f,w,f'{n}-{s}-{w}-normal.woff2',ur)
    for t in('JP','KR'):
        a+=r(f'Noto Serif {t}',700,f'noto-serif-{t.lower()}-700.woff2')
        for w in(400,600):a+=r(f'Noto Sans {t}',w,f'noto-sans-{t.lower()}-{w}.woff2')
    open(O+'fonts.css','w').write(css.rstrip()+'\n'+a)
