#!/usr/bin/env python3
"""Time Sale card above quick tiles + category tile."""
import sys
path=sys.argv[1]
src=open(path,encoding="utf-8").read()
old='    card.id=\'cat-timesale\';\n    root.insertBefore(card,root.firstChild);\n    var nav=document.querySelector(\'nav .cat-nav, .cat-nav, nav\');\n    if(nav){\n      var a=document.createElement(\'a\');\n      a.href=\'#cat-timesale\';\n      a.innerHTML=\'⏰ タイムセール <span class="cen">TIME SALE</span>\';\n      a.style.cssText=\'background:#b3001b;color:#fff;font-weight:900;border-radius:999px;padding:6px 12px\';\n      nav.insertBefore(a,nav.firstChild);\n    }'
new='    card.id=\'cat-timesale\';\n    var quick=document.querySelector(\'.quick\');\n    if(quick && quick.parentElement){ quick.parentElement.insertBefore(card,quick); }\n    else { root.insertBefore(card,root.firstChild); }\n    var grid=document.querySelector(\'.quick-grid\');\n    if(grid){\n      var a=document.createElement(\'a\');\n      a.className=\'qtile\';\n      a.href=\'#cat-timesale\';\n      a.innerHTML=\'<div><div class="q-jp">⏰ タイムセール</div><div class="q-en">TIME SALE</div><div class="q-sub">金曜ビリヤニ33%OFF・日曜バターチキン28%OFF</div></div><span class="q-arrow" aria-hidden="true">›</span>\';\n      a.style.cssText=\'background:linear-gradient(135deg,#b3001b,#e65100);color:#fff;border:3px solid #ffd54f\';\n      a.onclick=function(ev){ ev.preventDefault(); card.scrollIntoView({behavior:\'smooth\',block:\'start\'}); return false; };\n      grid.insertBefore(a,grid.firstChild);\n    }'
assert src.count(old)==1, old[:60]
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
