#!/usr/bin/env python3
"""Reservation time select: big font."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old='<select id="rsv-time">'
new='<select id="rsv-time" style="font-size:22px;font-weight:700;padding:14px">'
c=src.count(old); assert c==1,"count %d"%c
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
