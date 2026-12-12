#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('background:#111;color:#fff;border:6px solid #5d4037;border-radius:8px;padding:18px 16px',
 'background:radial-gradient(circle at 50% 30%,#2a2a2a,#111 70%);color:#fff;border:14px solid #6d1f1f;border-radius:6px;padding:22px 18px;font-family:Georgia,"Hiragino Mincho ProN",serif')
src=src.replace('font-size:26px;font-weight:900;margin-top:4px">TODAY\'S SPECIAL',
 'font-size:30px;font-weight:900;margin-top:4px;letter-spacing:.04em;text-shadow:0 0 2px #fff">✦ TODAY\'S SPECIAL ✦')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
