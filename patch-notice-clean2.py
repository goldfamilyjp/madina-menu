#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*noticeclean2*/setTimeout(function(){var nb=document.getElementById("notice-board");if(nb)nb.innerHTML="<div style=\\"font-size:22px;color:#ffd54f\\">TODAY SPECIAL</div><div style=\\"font-size:19px;line-height:1.7\\">日曜スペシャル<br>バターチキン <s>1,090円</s> 790円（28% OFF）<br>チキンビリヤニ <s>1,090円</s> 890円<br>ネット注文のみ / Net Order Only</div>";},2500);</script>\n'''
if 'noticeclean2' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
