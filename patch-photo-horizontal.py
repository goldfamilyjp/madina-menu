#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>/*photoh*/.dish img,.pop-photo img,.card img{width:100%!important;height:auto!important;aspect-ratio:4/3!important;object-fit:cover!important}</style>\n'
if 'photoh' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
