import os,re
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A=os.path.join(R,'assets')
# png -> webp copies
for f in os.listdir(A):
    if f.endswith('.png'):
        w=os.path.join(A,f[:-4]+'.webp')
        if not os.path.exists(w): Image.open(os.path.join(A,f)).save(w,quality=88,method=6)
m={}
for f in sorted(os.listdir(A)):
    k=f.split('.')[0]
    if k not in m or f.endswith('.webp'): m[k]=f
src=open(os.path.join(R,'_fonte','Main.dc.html')).read()
def build(prefix,extra=''):
    s=re.sub(r'/_blob/([a-f0-9]{32})',lambda x:prefix+'assets/'+m[x.group(1)],src)
    head=('<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<meta name="theme-color" content="#0B1018">\n'+extra+
      '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
      '<link rel="preload" href="./vendor/react.production.min.js" as="script">\n<link rel="preload" href="./vendor/react-dom.production.min.js" as="script">\n'
      f'<link rel="preload" href="{prefix}assets/{m["b33c7e22bc0f72feabb6c04364d6a0f3"]}" as="image" fetchpriority="high">')
    s=s.replace('<meta charset="utf-8">',head,1)
    s=s.replace('<script src="./support.js"></script>',f'<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">\n<script src="./support.js"></script>',1)
    return s
open(os.path.join(R,'index.html'),'w').write(build(''))
open(os.path.join(R,'teste','index.html'),'w').write(build('../','<meta name="robots" content="noindex">\n'))
