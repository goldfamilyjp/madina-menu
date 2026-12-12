#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
pairs=[
 ("<div style=\"font-size:19px;font-weight:800;line-height:1.4;color:#8a5200\">お持ち帰り</div>",
  "<div style=\"font-size:25px;font-weight:900;line-height:1.5;margin-top:4px;color:#8a5200\">お持ち帰り</div>"),
 ("<div style=\"font-size:15px;font-weight:700;color:#8a5200\">Bawa pulang</div>",
  "<div style=\"font-size:16px;font-weight:700;line-height:1.5;margin-bottom:6px;color:#8a5200\">Bawa pulang</div>"),
]
for old,new in pairs:
    assert src.count(old)==1, old[:60]
    src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
