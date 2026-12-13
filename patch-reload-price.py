#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('if(old!==nw&&old!==null){location.reload();return;}','if(old!==nw&&old!==null&&!sessionStorage.getItem("sale_reloaded")){sessionStorage.setItem("sale_reloaded","1");location.reload();return;}',1)
# saleadmin price show original struck + sale: need original map
src=src.replace('p.innerHTML="<b style=color:red>"+price.toLocaleString()+"円</b> <small>税込</small>";','p.innerHTML="<s style=color:#888>"+(window.__orig&&window.__orig[id]?window.__orig[id].toLocaleString():"")+"円</s> <b style=color:red>"+price.toLocaleString()+"円</b> <small>税込</small>";',1)
script='<script>/*origprice*/window.__orig={"butter-chicken":1090,"chicken-biryani":1090};</script>\n'
if 'origprice' not in src: src=src.replace('</body>',script+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
