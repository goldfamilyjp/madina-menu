#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
for name,id_ in [('Chicken Biryani','ts-chicken'),('Mutton Biryani','ts-mutton'),('Butter Chicken','ts-butter')]:
    old=f'<div style="font-size:17px;font-weight:900;margin-top:6px">{name}</div>'
    if old in src and id_ not in src:
        src=src.replace(old,f'<img id="{id_}" alt="{name}" style="width:110px;height:82px;object-fit:cover;border-radius:12px;display:block;margin-bottom:6px">'+old,1)
script='''<script>(function(){function find(n){try{for(var i=0;i<MENU.length;i++){if(MENU[i].name===n&&MENU[i].img)return MENU[i].img;}}catch(e){}return "";}var m={"ts-chicken":"Chicken Biryani","ts-mutton":"Mutton Biryani","ts-butter":"Butter Chicken"};for(var k in m){var el=document.getElementById(k);var s=find(m[k]);if(el&&s)el.src=s;}})();</script>\n'''
if script not in src:
    src=src.replace('</body>',script+'</body>',1)
note='''<script>(function(){var d=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay();if(d!==0)return;document.querySelectorAll("*").forEach(function(el){if(el.children.length===0&&el.textContent.trim()==="1,090円"){el.innerHTML='<span style="text-decoration:line-through;color:#888">1,090円</span> <span style="color:#b3001b;font-weight:900">日曜 790円</span>';}});})();</script>\n'''
if note not in src:
    src=src.replace('</body>',note+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
