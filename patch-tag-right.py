#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace("top:6px;left:6px;background:","top:6px;right:6px;background:",1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
