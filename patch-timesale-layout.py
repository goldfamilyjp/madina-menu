#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='''<style>#cat-timesale{border:4px dashed #6a1b9a!important;background:linear-gradient(180deg,#f3e5f5,#fff3e0)!important;border-radius:22px!important;box-shadow:0 8px 22px rgba(106,27,154,.3)!important}</style>\n'''
if css not in src:
    src=src.replace('</body>',css+'</body>',1)
script='''<script>(function(){var d=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay();function dis(id,off){document.querySelectorAll('[onclick*="'+id+'"]').forEach(function(b){if(off){b.style.opacity=.35;b.style.pointerEvents="none";}});}dis("friday-",d!==5);dis("sunday-butter-chicken",d!==0);})();</script>\n'''
if script not in src:
    src=src.replace('</body>',script+'</body>',1)
badge='''<script>(function(){var d=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay();var names=d===0?["Butter Chicken"]:d===5?["Chicken Biryani","Mutton Biryani"]:[];names.forEach(function(n){document.querySelectorAll("*").forEach(function(el){if(el.children.length===0&&el.textContent.trim()===n&&!el.dataset.tsb){el.dataset.tsb=1;var b=document.createElement("span");b.textContent=" ⏰ TIME SALE";b.style.cssText="background:#b3001b;color:#fff;font-size:12px;font-weight:900;padding:3px 8px;border-radius:999px;margin-left:6px";el.appendChild(b);}});});})();</script>\n'''
if badge not in src:
    src=src.replace('</body>',badge+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
