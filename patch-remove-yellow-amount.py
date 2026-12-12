#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
i=src.find('<div class="ob-offer"')
assert i>=0
j=src.find('</div>', src.find('Special Buffet', i))+len('</div>')
src=src[:i]+src[j:]
old="""              + '<span class="lt">' + yen(m.price * cart[key]) + "</span></div>";"""
assert src.count(old)==1, src.count(old)
src=src.replace(old, """              + "</div>";""")
old2='金曜ビリヤニ33%OFF・日曜バターチキン28%OFF'
assert src.count(old2)==1
src=src.replace(old2,'金曜33%OFF・日曜28%OFF')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
