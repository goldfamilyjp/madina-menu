#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>/*poplayout*/.pop-card{display:flex!important;gap:12px;align-items:center}.pop-photo img{width:120px!important;height:90px!important;aspect-ratio:4/3!important;object-fit:cover!important;border-radius:12px}</style>\n'
if 'poplayout' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
