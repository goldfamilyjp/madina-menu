#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*cardprice*/setInterval(function(){[["butter-chicken",790],["chicken-biryani",890]].forEach(function(x){var b=document.getElementById("add-"+x[0]);if(b){var f=b.closest(".dish-foot");if(f){var p=f.querySelector(".price");if(p&&p.innerHTML.indexOf(x[1])<0)p.innerHTML="<s style=color:#999>1,090円</s> <b style=color:red>"+x[1]+"円</b> <small>税込</small>";}}});},800);</script>\n'''
if 'cardprice' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
