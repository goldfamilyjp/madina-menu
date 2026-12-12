#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old="""              + '<button onclick="changeLineQty(\\'' + key + '\\',1)" aria-label="増やす">＋</button></span>'
"""
assert src.count(old)==1, src.count(old)
src=src.replace(old,'')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
