#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
js='''<style>#notice-board s{color:#bbb}#notice-board{color:#fff}</style><script>/*realprice*/setTimeout(function(){var d=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay();if(d!==0||typeof MENU==="undefined")return;MENU.forEach(function(m){if(m.id==="butter-chicken")m.price=790;if(m.id==="chicken-biryani")m.price=890;});if(typeof renderMenu==="function")renderMenu();if(typeof renderPopular==="function")renderPopular();},600);</script>\n'''
if 'realprice' not in src: src=src.replace('</body>',js+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
