#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('790円（28% OFF）<br>チキンビリヤニ','790円（28% OFF） チキンビリヤニ')
src=src.replace('890円<br><span','890円 <span')
css='<style>/*mqfix*/body>div:first-of-type{height:38px!important;max-height:38px!important;overflow:hidden!important;padding:8px 0!important}</style>\n'
if 'mqfix' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
