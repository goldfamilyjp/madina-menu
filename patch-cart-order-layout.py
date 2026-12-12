#!/usr/bin/env python3
"""Add-more below items; WhatsApp/LINE selector on top; takeout JP = omochikaeri, bigger."""
import sys, re
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
def rep(old,new,n=1):
    global src
    c=src.count(old); assert c==n,"count %d for %s"%(c,old[:70]); src=src.replace(old,new)
# 1) move Add more button below cart lines
m=re.search(r'<button type="button" onclick="closeCart\(\)"[^>]*>＋ Add more items.*?</button>\n', src, re.S)
assert m, "add-more button not found"
btn=m.group(0)
src=src.replace(btn,'')
rep('<div id="cart-lines"></div>', '<div id="cart-lines"></div>\n        '+btn.strip())
# 2) channel selector to top (mode-slot)
old='''(function(){ var b = document.getElementById("mode-takeout"); if (b) { var f = b.closest(".field"); if (f) f.style.display = "none"; } })();'''
new='''(function(){ var b = document.getElementById("mode-takeout"); if (b) { var f = b.closest(".field"); if (f) f.style.display = "none"; } var ch = document.getElementById("ch-wa"); var slot = document.getElementById("mode-slot"); if (ch && slot) { var cf = ch.closest(".field"); if (cf) slot.appendChild(cf); } })();'''
rep(old,new)
# 3) takeout JP clearer + bigger
rep("'<div style=\"font-size:17px;font-weight:700;color:#8a5200\">テイクアウト</div>'",
    "'<div style=\"font-size:19px;font-weight:800;color:#8a5200\">お持ち帰り</div>'")
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
