#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old='background:#25D366;color:#fff;border:none;border-radius:14px;padding:16px 8px;font-size:19px;font-weight:800;cursor:pointer">WhatsApp'
new='background:linear-gradient(180deg,#128C7E 0%,#075E54 50%,#05473F 100%);color:#fff;border:2px solid rgba(255,255,255,.6);border-radius:14px;padding:16px 8px;font-size:19px;font-weight:900;cursor:pointer;box-shadow:0 6px 14px rgba(7,94,84,.5),inset 0 2px 3px rgba(255,255,255,.7)">WhatsApp'
assert src.count(old)==1
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
