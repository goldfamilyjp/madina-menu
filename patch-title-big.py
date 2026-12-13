#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('font-size:19px;font-weight:900;padding:8px 14px;white-space:nowrap','font-size:22px;font-weight:900;padding:10px 16px;white-space:nowrap;letter-spacing:.02em')
css='<style>#notice-board{word-break:keep-all}#notice-today{font-size:19px!important;line-height:1.7!important}#notice-today s{color:#ffd54f}</style>\n'
if css not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
