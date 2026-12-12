#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old='.cart-line{display:flex;align-items:center;gap:10px;padding:11px 0;border-bottom:1px dashed var(--line)}'
new='.cart-line{display:flex;align-items:center;gap:10px;padding:14px;margin:0 0 14px;border:3px solid #0a7a42;border-radius:16px;background:#fff;box-shadow:0 3px 10px rgba(0,0,0,.10);word-break:keep-all;overflow-wrap:normal}'
assert src.count(old)==1; src=src.replace(old,new)
css='h1,h2,h3,button,.q-jp,.q-en{word-break:keep-all;overflow-wrap:normal}\n'
assert css not in src
src=src.replace('</style>', css+'</style>', 1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
