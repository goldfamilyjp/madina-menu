#!/usr/bin/env python3
"""Box labels: clear spacing so JP text never sits between +/- buttons."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
def rep(old,new,n=1):
    global src
    c=src.count(old); assert c==n,"count %d for %s"%(c,old[:70]); src=src.replace(old,new)
rep("'<div style=\"font-size:17px;font-weight:700;color:#064d29\">店内飲食</div>'",
    "'<div style=\"font-size:19px;font-weight:800;line-height:1.4;color:#064d29\">店内飲食</div>'")
rep("'<div style=\"font-size:19px;font-weight:800;color:#8a5200\">お持ち帰り</div>'",
    "'<div style=\"font-size:19px;font-weight:800;line-height:1.4;color:#8a5200\">お持ち帰り</div>'")
# stepper rows: more top margin, both boxes
src=src.replace("justify-content:center;gap:10px;margin-top:8px","justify-content:center;gap:10px;margin-top:14px")
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
