#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
if 'pickup-date' not in src:
    src=src.replace('<select id="pickup-time"></select>','<select id="pickup-date" style="font-size:20px;font-weight:800;padding:12px;width:100%;margin-bottom:8px"></select><select id="pickup-time"></select>',1)
src=src.replace('var day = jstTodayDay();','var _pd=byId("pickup-date");var _off=_pd?parseInt(_pd.value||"0",10):0;var day=(jstTodayDay()+_off)%7;')
src=src.replace('var effStart = Math.max(range.start, Math.ceil((nowMins + 30) / 30) * 30);','var effStart = _off>0?range.start:Math.max(range.start, Math.ceil((nowMins + 30) / 30) * 30);')
script='''<script>(function(){var s=document.getElementById("pickup-date");if(!s)return;var days=["日","月","火","水","木","金","土"];var now=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"}));for(var i=0;i<8;i++){var d=new Date(now);d.setDate(d.getDate()+i);var o=document.createElement("option");o.value=i;o.textContent=(i===0?"本日 Today ":i===1?"明日 Tomorrow ":"")+(d.getMonth()+1)+"/"+d.getDate()+" ("+days[d.getDay()]+")";s.appendChild(o);}s.addEventListener("change",function(){try{buildPickupSlots();}catch(e){}});})();</script>\n'''
if script not in src:
    src=src.replace('</body>',script+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
