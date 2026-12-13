import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<script>setTimeout(function(){var d=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay();if(d===0){var nb=document.getElementById("notice-board");if(nb){var t=nb.querySelector("div:last-child")||nb;t.innerHTML="日曜スペシャル<br>バターチキン <s>1,090円</s> 790円（28% OFF）<br>チキンビリヤニ <s>1,090円</s> 890円<br><span style=\\"color:#ffd54f\\">ネット注文のみ / Net Order Only</span>";}}document.querySelectorAll("*").forEach(function(e){if(e.children.length===0&&e.textContent.trim()==="1,090円"){e.innerHTML="<s>1,090円</s> 790円";}});},800);</script>\n'''
if '日曜スペシャル<br>' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
