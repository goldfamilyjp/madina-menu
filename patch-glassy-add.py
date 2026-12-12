#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old='style="background:#1a7f37;color:#fff;border:none;border-radius:12px;padding:14px 16px;font-size:17px;font-weight:800;cursor:pointer"'
new='style="background:linear-gradient(180deg,#66bb6a 0%,#1a7f37 45%,#145c28 100%);color:#fff;border:2px solid rgba(255,255,255,.7);border-radius:14px;padding:14px 18px;font-size:17px;font-weight:900;cursor:pointer;box-shadow:0 6px 14px rgba(20,92,40,.45),inset 0 2px 3px rgba(255,255,255,.8),inset 0 -3px 6px rgba(0,0,0,.25);text-shadow:0 1px 2px rgba(0,0,0,.4)"'
assert src.count(old)==3, src.count(old)
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
