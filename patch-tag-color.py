#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace("font-size:11px;font-weight:900;padding:3px 8px","font-size:12px;font-weight:900;padding:5px 10px;letter-spacing:.05em;box-shadow:0 2px 6px rgba(0,0,0,.4)",1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
