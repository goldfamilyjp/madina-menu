#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>/*mqsmall*/#marquee,#top-marquee,.marquee{font-size:13px!important}</style>\n'
if 'mqsmall' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
