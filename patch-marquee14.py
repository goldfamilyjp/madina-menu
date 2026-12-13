#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('font-size:19px;font-weight:900;animation:madina-marquee','font-size:14px;font-weight:900;animation:madina-marquee')
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
