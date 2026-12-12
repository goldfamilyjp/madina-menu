#!/usr/bin/env python3
"""Big Add more items button in cart sheet -> back to menu."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old='<div id="mode-slot"></div>'
new='''<button type="button" onclick="closeCart()" style="display:block;width:100%;margin:10px 0;background:#fff;color:#064d29;border:3px solid #0a7a42;border-radius:16px;padding:14px;font-size:20px;font-weight:800;cursor:pointer;min-height:64px">＋ Add more items<br><span style="font-size:16px">メニューに戻って追加</span><br><span style="font-size:14px">Tambah menu lain</span></button>
        <div id="mode-slot"></div>'''
assert src.count(old)==1, src.count(old)
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
