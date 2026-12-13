#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>/*noticebullet*/setTimeout(function(){var nb=document.getElementById("notice-board");if(nb)nb.innerHTML="<div style=\\"font-size:22px;color:#ffd54f\\">TODAY SPECIAL</div><div style=\\"font-size:19px;line-height:1.8;text-align:left;display:inline-block\\">• 日曜スペシャル<br>• バターチキン <s style=color:#bbb>1,090円</s> <b style=color:#ff5252>790円</b>（28% OFF）<br>• チキンビリヤニ <s style=color:#bbb>1,090円</s> <b style=color:#ff5252>890円</b><br>• ネット注文のみ / Net Order Only</div>";},3000);</script>\n'''
if 'noticebullet' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
