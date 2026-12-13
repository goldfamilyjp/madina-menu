#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>/*spicevert*/.sp-mini{display:inline-flex!important;flex-direction:column!important;gap:3px!important;vertical-align:middle}.sp-mini button{width:28px!important;height:22px!important}</style>\n'
if 'spicevert' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
