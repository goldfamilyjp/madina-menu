#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>/*overflowfix*/html,body{overflow-x:hidden!important;width:100vw!important}body>*{max-width:100vw!important}.pop-card{max-width:calc(100vw - 24px)!important;margin-left:auto!important;margin-right:auto!important}</style>\n'
if 'overflowfix' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
