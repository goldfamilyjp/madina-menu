#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*popdup*/setInterval(function(){document.querySelectorAll(".pop-card *").forEach(function(e){if(e.children.length===0){e.textContent=e.textContent.replace(/(890円)\\s*890円/g,"$1").replace(/(790円)\\s*790円/g,"$1");}});},700);</script>\n'''
if 'popdup' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
