#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*badgeunify*/setTimeout(function(){document.querySelectorAll(".pop-card").forEach(function(c){c.querySelectorAll("div").forEach(function(d){if(d.textContent.trim().indexOf("TIME SALE")>-1&&d.children.length<3){d.style.cssText="background:#d32f2f;color:#fff;font-weight:900;border-radius:999px;padding:3px 12px;font-size:13px;display:inline-block;margin:0 0 6px";}});});document.querySelectorAll(".price,.pop-foot").forEach(function(p){p.style.whiteSpace="nowrap";p.style.fontSize="15px";});},2500);</script>\n'''
if 'badgeunify' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
