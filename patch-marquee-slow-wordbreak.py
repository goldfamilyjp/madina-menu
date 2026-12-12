#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('madina-marquee 22s linear infinite','madina-marquee 32s linear infinite')
css='<style>p,li,.desc,.card-desc{word-break:keep-all;overflow-wrap:anywhere;line-break:strict}</style>\n'
if css not in src:
    src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
