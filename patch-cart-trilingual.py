#!/usr/bin/env python3
"""Cart eat-in/takeout: chair icon + EN/JP/ID stacked labels."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
def rep(old,new,n=1):
    global src
    c=src.count(old); assert c==n,"count %d for %s"%(c,old[:70]); src=src.replace(old,new)
# split boxes (repo state: plate icon)
rep('<div style="font-size:18px;font-weight:800;color:#064d29"><span style="font-size:28px">🍽</span> 店内飲食</div>\'\n              + \'<div style="font-size:15px;font-weight:700;color:#064d29">Eat-in</div>\'',
    '<div style="font-size:20px;font-weight:800;color:#064d29"><span style="font-size:28px">🪑🍽</span> Eat-in</div>\'\n              + \'<div style="font-size:17px;font-weight:700;color:#064d29">店内飲食</div>\'\n              + \'<div style="font-size:15px;font-weight:700;color:#064d29">Makan di tempat</div>\'')
rep('<div style="font-size:18px;font-weight:800;color:#8a5200"><span style="font-size:28px">🥡</span> テイクアウト</div>\'\n              + \'<div style="font-size:15px;font-weight:700;color:#8a5200">Takeout</div>\'',
    '<div style="font-size:20px;font-weight:800;color:#8a5200"><span style="font-size:28px">🥡</span> Takeout</div>\'\n              + \'<div style="font-size:17px;font-weight:700;color:#8a5200">テイクアウト</div>\'\n              + \'<div style="font-size:15px;font-weight:700;color:#8a5200">Bawa pulang</div>\'')
# mode buttons EN/JP/ID
rep('<span style="font-size:21px">🥡 テイクアウト</span><br><span style="font-size:17px">Takeout</span>',
    '<span style="font-size:20px">🥡 Takeout</span><br><span style="font-size:17px">テイクアウト</span><br><span style="font-size:14px">Bawa pulang</span>')
rep('<span style="font-size:21px">🍽 店内飲食</span><br><span style="font-size:17px">Eat-in</span>',
    '<span style="font-size:20px">🪑🍽 Eat-in</span><br><span style="font-size:17px">店内飲食</span><br><span style="font-size:14px">Makan di tempat</span>')
rep('<span style="font-size:21px">🍽🥡 両方</span><br><span style="font-size:17px">Both</span>',
    '<span style="font-size:20px">🪑🥡 Both</span><br><span style="font-size:17px">両方</span><br><span style="font-size:14px">Keduanya</span>')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
