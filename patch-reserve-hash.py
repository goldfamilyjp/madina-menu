#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
script='<script>if(location.hash==="#reserve"){window.addEventListener("load",function(){setTimeout(function(){if(typeof openReservation==="function")openReservation();},600);});}</script>\n'
assert script not in src
src=src.replace('</body>', script+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
