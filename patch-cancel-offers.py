#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
script='<script>/*canceloffers*/localStorage.removeItem("madina_sale");setInterval(function(){document.querySelectorAll(".madina-tag,.sale-tag").forEach(function(t){if(t.textContent.indexOf("TIME SALE")>=0||t.textContent.indexOf("SALE")>=0)t.remove();});},500);</script>\n'
if 'canceloffers' not in src: src=src.replace('</body>',script+'</body>',1)
# disable saleadmin fetch apply
src=src.replace('/*saleadmin*/fetch','/*saleadmin-off*/if(false)fetch',1)
src=src.replace('/*cardprice*/if(','/*cardprice-off*/if(false&&',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
