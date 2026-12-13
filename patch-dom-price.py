#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*domprice*/setInterval(function(){document.querySelectorAll("*").forEach(function(e){if(e.children.length===0){if(e.textContent.indexOf("1,090")>-1&&(e.textContent.indexOf("税込")>-1)){var card=e.closest("div");var t=card?card.parentElement.innerText:"";if(t.indexOf("Butter Chicken")>-1)e.innerHTML="<s style=color:#999>1,090円</s> <b style=color:red>790円</b>";else if(t.indexOf("Chicken Biryani")>-1)e.innerHTML="<s style=color:#999>1,090円</s> <b style=color:red>890円</b>";}}});},1500);</script>\n'''
if 'domprice' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
