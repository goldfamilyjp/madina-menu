#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
meta='<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate"><meta http-equiv="Pragma" content="no-cache"><meta http-equiv="Expires" content="0">\n'
if 'no-store' not in src: src=src.replace('<meta name="viewport"',meta+'<meta name="viewport"',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
