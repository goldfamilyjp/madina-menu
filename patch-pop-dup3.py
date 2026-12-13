#!/usr/bin/env python3
import sys,re
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*popdup3*/setInterval(function(){document.querySelectorAll(".pop-foot,.pop-card .price").forEach(function(c){c.innerHTML=c.innerHTML.replace(/(890円)(<[^>]+>)*890/g,"$1").replace(/(790円)(<[^>]+>)*790/g,"$1");});},600);</script>\n'''
if 'popdup3' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
