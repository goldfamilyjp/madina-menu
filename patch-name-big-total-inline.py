#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('width:44px;height:44px;border:2px solid #0a7a42','width:38px;height:38px;border:2px solid #0a7a42')
src=src.replace('width:44px;height:44px;border:2px solid #e08a00','width:38px;height:38px;border:2px solid #e08a00')
pairs=[
 ('.cart-line .nm .jp{font-weight:700;font-size:14.5px}','.cart-line .nm .jp{font-weight:900;font-size:21px;line-height:1.35}'),
 ('.cart-line .nm .pr{font-size:12px;color:var(--ink-2)}','.cart-line .nm .pr{font-size:17px;font-weight:700;color:var(--ink-2)}'),
 ('.cart-line{flex-wrap:wrap}.cart-line .lt{font-weight:900;font-size:19px;flex:1 1 100%;text-align:right;margin-top:6px}',
  '.cart-line{flex-wrap:wrap}.cart-line .lt{font-weight:900;font-size:21px;color:#b3001b;margin-left:10px}'),
]
for old,new in pairs:
    assert src.count(old)==1, old[:60]
    src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
