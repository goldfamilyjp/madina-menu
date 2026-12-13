#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>/*mobilefit*/@media(max-width:640px){body{overflow-x:hidden}img{max-width:100%}.pop-card{flex-wrap:wrap}.dish{max-width:100%}}</style>\n'
if 'mobilefit' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
