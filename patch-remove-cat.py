#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>/*removecat*/#cat-timesale{display:none!important}a[href="#cat-timesale"]{display:none!important}</style>\n'
if 'removecat' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
