#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*domprice3*/setInterval(function(){document.querySelectorAll("*").forEach(function(e){if(e.children.length===0&&/1,090/.test(e.textContent)&&e.textContent.length<20){var p=e;for(var i=0;i<8&&p;i++){p=p.parentElement;if(p&&p.innerText&&p.innerText.length<1200){if(/Butter Chicken/.test(p.innerText)){e.innerHTML="<s style=color:#999>1,090円</s> <b style=color:red>790円</b>";break;}if(/Chicken Biryani/.test(p.innerText)){e.innerHTML="<s style=color:#999>1,090円</s> <b style=color:red>890円</b>";break;}}}}});},1000);</script>\n'''
if 'domprice3' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
