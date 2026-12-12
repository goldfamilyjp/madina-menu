#!/usr/bin/env python3
"""Time Sale category + percent-off badges."""
import sys
path=sys.argv[1]
src=open(path,encoding="utf-8").read()
old='        +\'<div style="font-size:24px;font-weight:900;color:#b3001b"><span style="font-size:17px;color:#888;text-decoration:line-through">\'+regular+\'</span> \'+price+\'円'
new='        +\'<div><span style="background:#b3001b;color:#fff;font-weight:900;font-size:15px;padding:4px 10px;border-radius:999px">⏰ TIME SALE \'+Math.round((1-price/parseInt(regular.replace(/[^0-9]/g,\'\')))*100)+\'% OFF</span></div>\'\n        +\'<div style="font-size:24px;font-weight:900;color:#b3001b"><span style="font-size:17px;color:#888;text-decoration:line-through">\'+regular+\'</span> \'+price+\'円'
assert src.count(old)==1, old[:60]
src=src.replace(old,new)
old='    root.insertBefore(card,root.firstChild);'
new='    card.id=\'cat-timesale\';\n    root.insertBefore(card,root.firstChild);\n    var nav=document.querySelector(\'nav .cat-nav, .cat-nav, nav\');\n    if(nav){\n      var a=document.createElement(\'a\');\n      a.href=\'#cat-timesale\';\n      a.innerHTML=\'⏰ タイムセール <span class="cen">TIME SALE</span>\';\n      a.style.cssText=\'background:#b3001b;color:#fff;font-weight:900;border-radius:999px;padding:6px 12px\';\n      nav.insertBefore(a,nav.firstChild);\n    }'
assert src.count(old)==1, old[:60]
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
