#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>/*containerfix*/.wrap,.container,main,section{max-width:100%!important;width:100%!important;padding-left:12px!important;padding-right:12px!important;box-sizing:border-box!important}</style>\n'
if 'containerfix' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
