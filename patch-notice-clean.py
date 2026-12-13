#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>setTimeout(function(){var d=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay();if(d!==0)return;var nb=document.getElementById("notice-board");if(nb)nb.innerHTML="<div style=\\"font-size:22px;color:#ffd54f\\">✦ TODAY\\'S SPECIAL ✦</div><div style=\\"font-size:19px;line-height:1.7\\">日曜スペシャル<br>バターチキン <s>1,090円</s> 790円（28% OFF）<br>チキンビリヤニ <s>1,090円</s> 890円<br><span style=\\"color:#ffd54f\\">ネット注文のみ / Net Order Only</span></div>";},2000);</script>\n'''
if 'TODAY' not in src or '2000);</script>' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
