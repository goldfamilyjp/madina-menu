#!/usr/bin/env python3
import sys
path=sys.argv[1]
lines=open(path,encoding='utf-8').readlines()
out=[]
for i,l in enumerate(lines,1):
    if 'querySelectorAll("s")' in l and '790' in l: continue
    if '日曜 790円' in l: continue
    out.append(l)
open(path,'w',encoding='utf-8').writelines(out)
print('patched OK')
