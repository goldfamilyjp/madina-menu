#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*popdup2*/setInterval(function(){document.querySelectorAll(".pop-card").forEach(function(c){if(c.innerHTML.indexOf("890円890")>-1)c.innerHTML=c.innerHTML.replace("890円890","890");if(c.innerHTML.indexOf("790円790")>-1)c.innerHTML=c.innerHTML.replace("790円790","790");});},600);</script>\n'''
if 'popdup2' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
