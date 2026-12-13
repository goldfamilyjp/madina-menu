#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
style='<style>/*hideoffers*/#notice-board{display:none!important}.ticker,.marquee-wrap,#ticker{display:none!important}</style>\n'
if 'hideoffers' not in src: src=src.replace('</head>',style+'</head>',1)
script='<script>/*hideoffers2*/setInterval(function(){var n=document.getElementById("notice-board");if(n)n.style.display="none";document.querySelectorAll("div").forEach(function(e){if(e.textContent.indexOf("タイムセール！毎週金曜")>=0&&e.textContent.length<600)e.style.display="none";});},500);</script>\n'
if 'hideoffers2' not in src: src=src.replace('</body>',script+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
