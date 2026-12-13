#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>setTimeout(function(){var d=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay();if(d!==0)return;document.querySelectorAll("s").forEach(function(s){if(s.textContent.indexOf("790")>-1||s.textContent.indexOf("890")>-1){s.outerHTML=s.textContent;}});},1200);</script>\n'''
if 'outerHTML=s.textContent' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
