#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old='width:80px;height:104px;object-fit:cover;border-radius:12px;flex:0 0 80px'
new='width:128px;height:88px;object-fit:cover;border-radius:12px;flex:0 0 128px'
assert src.count(old)==1
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
