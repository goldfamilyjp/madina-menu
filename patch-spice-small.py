#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>/*spicesmall*/.sp-mini button{width:26px!important;height:26px!important;font-size:12px!important;padding:0!important}.sp-lab{font-size:11px!important}.sp-now{font-size:11px!important}</style>\n'
if 'spicesmall' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
