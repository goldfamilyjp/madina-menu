#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='''<style>/*unify*/html,body{width:100%!important;max-width:100%!important;overflow-x:hidden!important}*{box-sizing:border-box}.marquee,.top-marquee{max-height:36px!important;overflow:hidden!important;font-size:14px!important}.pop-card{display:grid!important;grid-template-columns:120px 1fr!important;gap:12px!important;align-items:start!important;width:100%!important}.pop-photo{grid-column:1!important}.pop-photo img{width:120px!important;height:90px!important;object-fit:cover!important}</style>\n'''
if 'unify' not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
