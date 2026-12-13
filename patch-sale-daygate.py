#!/usr/bin/env python3
import sys,re
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
# gate cardprice + kacchilabel sale tags to Sunday JST
src=src.replace('<script>/*cardprice*/setInterval','<script>/*cardprice*/if(new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay()===0)setInterval',1)
# kacchilabel: wrap sale tags - simplest: if not Sunday, remove TIME SALE tags after load
script='<script>/*daygate*/if(new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay()!==0){setTimeout(function(){document.querySelectorAll(".madina-tag").forEach(function(t){if(t.textContent.indexOf("TIME SALE")>=0)t.remove();});},800);}</script>\n'
if 'daygate' not in src: src=src.replace('</body>',script+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
