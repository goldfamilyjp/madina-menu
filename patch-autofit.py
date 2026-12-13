#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('font-size:22px;font-weight:900;padding:10px 16px;white-space:nowrap;letter-spacing:.02em','font-size:clamp(15px,5.2vw,22px);font-weight:900;padding:10px 12px;white-space:nowrap;letter-spacing:.01em;max-width:100%;box-sizing:border-box')
css='<style>#cat-timesale{overflow:hidden}#cat-timesale div{max-width:100%;box-sizing:border-box}</style>\n'
if css not in src: src=src.replace('</body>',css+'</body>',1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
