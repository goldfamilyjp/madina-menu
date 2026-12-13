#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
anchor='      var branch = null;'
code='''      /* Sunday Time Sale cart prices */
      (function(){var d=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay();if(d===0){MENU.forEach(function(m){if(m.id==="butter-chicken")m.price=790;if(m.id==="chicken-biryani")m.price=890;});}})();
'''
if 'Sunday Time Sale cart prices' not in src: src=src.replace(anchor,code+anchor,1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
