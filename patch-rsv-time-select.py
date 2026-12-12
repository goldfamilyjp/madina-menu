#!/usr/bin/env python3
"""Reservation time: dropdown 11:00-20:30 only (iPhone wheel ignores min/max)."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
opts=''.join('<option value="%02d:%02d">%02d:%02d</option>'%(h,m,h,m) for h in range(11,21) for m in (0,30))
old='<input type="time" id="rsv-time" step="1800" min="11:00" max="20:30">'
new='<select id="rsv-time"><option value="">--:--</option>'+opts+'</select>'
c=src.count(old); assert c==1,"count %d"%c
src=src.replace(old,new)
# style select like other rsv inputs if rule targets input only
old2='#rsv-overlay input{'
if src.count(old2)==1:
    src=src.replace(old2,'#rsv-overlay input,#rsv-overlay select{')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
