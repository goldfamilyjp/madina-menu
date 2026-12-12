#!/usr/bin/env python3
"""Reservation: bigger full-view dish photos; time restricted 11:00-20:30."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
def rep(old,new,n=1):
    global src
    c=src.count(old); assert c==n,"count %d for %s"%(c,old[:70]); src=src.replace(old,new)
rep('im.style.cssText = "width:64px;height:64px;object-fit:cover;border-radius:10px;flex:0 0 64px";',
    'im.style.cssText = "width:80px;height:104px;object-fit:cover;border-radius:12px;flex:0 0 80px";')
rep('<input type="time" id="rsv-time" step="900">',
    '<input type="time" id="rsv-time" step="1800" min="11:00" max="20:30">')
old='''if (d.date && d.date < rsvTomorrow()){'''
new='''if (d.time && (d.time < "11:00" || d.time > "20:30")){
err.textContent = "Reservation time: 11:00 - 20:30 only. / ご予約時間は11:00〜20:30です。";
err.style.display = "block";
return;
}
if (d.date && d.date < rsvTomorrow()){'''
rep(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
