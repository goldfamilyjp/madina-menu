#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>.cart-line .line-spice{flex-wrap:nowrap}.cart-line .line-spice .sp-label{white-space:nowrap;word-break:keep-all}.cart-line .line-spice .sp-mini{flex-wrap:nowrap}</style>\n'
if css not in src:
    src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
