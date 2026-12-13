#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
script='<script>/*cancelbanners*/setInterval(function(){document.querySelectorAll("*").forEach(function(e){if(e.children.length===0&&(e.textContent.indexOf("TIME SALE")>=0||e.textContent.indexOf("28% OFF")>=0||e.textContent.indexOf("33% OFF")>=0)){var p=e.closest(".marquee,#notice-board,.notice-board");if(p)p.style.display="none";}});},600);</script>\n'
if 'cancelbanners' not in src: src=src.replace('</body>',script+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
