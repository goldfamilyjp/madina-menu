#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*popclean*/setInterval(function(){document.querySelectorAll(".pop-card").forEach(function(c){c.innerHTML=c.innerHTML.replace(/890円890円/g,"890円").replace(/790円790円/g,"790円");c.querySelectorAll("div").forEach(function(d){if(d.textContent.trim()==="⏰ TIME SALE")d.style.cssText="background:red;color:#fff;font-weight:900;text-align:center;border-radius:999px;padding:2px 10px;font-size:12px;display:inline-block;margin:4px";});});},1000);</script>\n'''
if 'popclean' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
