#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('font-size:24px;font-weight:900;padding:8px 18px','font-size:19px;font-weight:900;padding:8px 14px;white-space:nowrap')
css='<style>#cat-timesale span{word-break:keep-all}</style>\n'
if css not in src: src=src.replace('</body>',css+'</body>',1)
src=src.replace('el.appendChild(b);','b.style.display="block";b.style.width="fit-content";b.style.margin="0 0 4px 0";el.parentNode.insertBefore(b,el);')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
