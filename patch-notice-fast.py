#!/usr/bin/env python3
import sys,re
path=sys.argv[1]
lines=open(path,encoding='utf-8').readlines()
out=[]
for l in lines:
    if 'noticeclean2' in l or 'realprice' in l: continue
    if l.startswith('<script>setTimeout(function(){var d=new Date') and 'notice-board' in l: continue
    if 'noticebullet' in l: l=l.replace('setTimeout(function()','setTimeout(function()').replace('},3000)','},0)')
    out.append(l)
open(path,'w',encoding='utf-8').writelines(out)
print('patched OK')
