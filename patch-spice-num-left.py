#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('"><span class=\\"sp-peppers\\">" + chilies + "</span> <span class=\\"sp-num\\">" + i + "</span></button>"','"><span class=\\"sp-num\\">" + i + "</span> <span class=\\"sp-peppers\\">" + chilies + "</span></button>"',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
