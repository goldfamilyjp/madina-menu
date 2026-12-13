#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*popprice*/setInterval(function(){[["butter-chicken",790],["chicken-biryani",890]].forEach(function(x){document.querySelectorAll("[id$='"+x[0]+"']").forEach(function(b){var card=b.closest(".pop-card");if(card){var p=card.querySelector(".price")||card.querySelector(".pop-foot");if(p&&p.innerHTML.indexOf(x[1])<0&&/1,090/.test(p.innerHTML))p.innerHTML=p.innerHTML.replace(/¥?1,090[^<]*/,"<s style=color:#999>1,090円</s> <b style=color:red>"+x[1]+"円</b>");if(card.innerHTML.indexOf("TIME SALE")<0){var bd=document.createElement("div");bd.textContent="⏰ TIME SALE";bd.style.cssText="background:red;color:#fff;font-weight:900;text-align:center;border-radius:8px;padding:2px";card.prepend(bd);}}});});},900);</script>\n'''
if 'popprice' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
