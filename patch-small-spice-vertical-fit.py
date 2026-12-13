#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('width:38px;height:38px;border:2px solid #0a7a42','width:32px;height:32px;border:2px solid #0a7a42')
src=src.replace('width:38px;height:38px;border:2px solid #e08a00','width:32px;height:32px;border:2px solid #e08a00')
css='<style>.cart-line .line-spice{flex-direction:column;align-items:flex-start;flex-wrap:wrap}.cart-line .line-spice .sp-mini{flex-wrap:wrap}.cart-line{max-width:100%;box-sizing:border-box;overflow:hidden}.cart-line .nm{min-width:0;overflow-wrap:anywhere}img,div,button{max-width:100%}</style>\n'
if css not in src:
    src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
