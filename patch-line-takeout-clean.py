#!/usr/bin/env python3
import re, sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
pat=re.compile(r"\s*\+ '<span class=\"mini-stepper\">.*?</span>'", re.S)
m=pat.search(src)
assert m
src=src[:m.start()]+src[m.end():]
old='background:#06C755;color:#fff;border:none;border-radius:14px;padding:16px 8px;font-size:19px;font-weight:800;cursor:pointer'
new='background:linear-gradient(180deg,#0bbf6e 0%,#04914a 55%,#036b37 100%);color:#fff;border:2px solid rgba(255,255,255,.6);border-radius:14px;padding:16px 8px;font-size:19px;font-weight:900;cursor:pointer;box-shadow:0 6px 14px rgba(4,145,74,.5),inset 0 2px 3px rgba(255,255,255,.7)'
assert src.count(old)==1; src=src.replace(old,new)
old2='flex:1;background:#fff4e5;border:2px solid #e08a00;border-radius:14px;padding:10px 6px;text-align:center'
new2='flex:1;background:linear-gradient(180deg,#fff7e6,#ffe3b3);border:3px solid #e65100;border-radius:16px;padding:12px 6px;text-align:center;box-shadow:0 4px 12px rgba(230,81,0,.25)'
assert src.count(old2)==1; src=src.replace(old2,new2)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
