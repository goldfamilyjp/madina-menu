#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('width:52px;height:52px;border:2px solid #0a7a42','width:44px;height:44px;border:2px solid #0a7a42')
src=src.replace('width:52px;height:52px;border:2px solid #e08a00','width:44px;height:44px;border:2px solid #e08a00')
old='.cart-line .lt{font-weight:900;font-size:15px;min-width:64px;text-align:right}'
new='.cart-line{flex-wrap:wrap}.cart-line .lt{font-weight:900;font-size:19px;flex:1 1 100%;text-align:right;margin-top:6px}'
assert src.count(old)==1; src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
