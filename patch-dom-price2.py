#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*domprice2*/setInterval(function(){document.querySelectorAll("*").forEach(function(e){if(e.children.length===0&&e.textContent.trim().match(/1,090/)){var p=e;for(var i=0;i<6&&p;i++){p=p.parentElement;if(p&&p.innerText){if(p.innerText.indexOf("Butter Chicken")>-1&&p.innerText.length<500){e.innerHTML="<s style=color:#999>1,090円</s> <b style=color:red>790円</b>";break;}if(p.innerText.indexOf("Chicken Biryani")>-1&&p.innerText.length<500){e.innerHTML="<s style=color:#999>1,090円</s> <b style=color:red>890円</b>";break;}}}}});},1200);</script>\n'''
if 'domprice2' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
