#!/usr/bin/env python3
"""Cart eat-in/takeout: bigger bilingual labels, clear two-box layout."""
import sys
path = sys.argv[1]
src = open(path, encoding="utf-8").read()

def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, "count %d for %s" % (c, old[:70])
    src = src.replace(old, new)

# --- mode buttons: bigger JP + EN ---
for jp, en in [("🥡 テイクアウト", "Takeout"), ("🍽 店内飲食", "Eat-in"), ("🍽🥡 両方", "Both")]:
    rep(jp + '<br><span style="font-size:14px">' + en + "</span>",
        '<span style="font-size:21px">' + jp + '</span><br><span style="font-size:17px">' + en + "</span>")
src = src.replace("min-height:62px", "min-height:76px")

# --- per-dish split row: two big clear boxes ---
old = """              + '<div style="display:flex;align-items:center;gap:8px;margin-top:8px;flex-wrap:wrap">'
              + '<span style="font-size:15px;font-weight:800;color:#064d29">🍽 店内</span>'
              + '<button onclick="setLineEat(\\'' + key + '\\',-1)" style="width:44px;height:44px;border:2px solid #0a7a42;background:#eafaf1;color:#064d29;border-radius:10px;font-size:22px;font-weight:800;cursor:pointer">−</button>'
              + '<span style="min-width:26px;text-align:center;font-size:19px;font-weight:800">' + eatQty(key) + '</span>'
              + '<button onclick="setLineEat(\\'' + key + '\\',1)" style="width:44px;height:44px;border:2px solid #0a7a42;background:#0a7a42;color:#fff;border-radius:10px;font-size:22px;font-weight:800;cursor:pointer">＋</button>'
              + '<span style="font-size:15px;font-weight:800;color:#555">🥡 テイクアウト ' + (cart[key] - eatQty(key)) + '</span></div>'"""
new = """              + '<div style="display:flex;gap:8px;margin-top:10px">'
              + '<div style="flex:1;background:#eafaf1;border:2px solid #0a7a42;border-radius:14px;padding:10px 6px;text-align:center">'
              + '<div style="font-size:18px;font-weight:800;color:#064d29"><span style="font-size:28px">🍽</span> 店内飲食</div>'
              + '<div style="font-size:15px;font-weight:700;color:#064d29">Eat-in</div>'
              + '<div style="display:flex;align-items:center;justify-content:center;gap:10px;margin-top:8px">'
              + '<button onclick="setLineEat(\\'' + key + '\\',-1)" style="width:52px;height:52px;border:2px solid #0a7a42;background:#fff;color:#064d29;border-radius:12px;font-size:26px;font-weight:800;cursor:pointer">−</button>'
              + '<span style="min-width:34px;text-align:center;font-size:26px;font-weight:800;color:#064d29">' + eatQty(key) + '</span>'
              + '<button onclick="setLineEat(\\'' + key + '\\',1)" style="width:52px;height:52px;border:2px solid #0a7a42;background:#0a7a42;color:#fff;border-radius:12px;font-size:26px;font-weight:800;cursor:pointer">＋</button>'
              + '</div></div>'
              + '<div style="flex:1;background:#fff4e5;border:2px solid #e08a00;border-radius:14px;padding:10px 6px;text-align:center">'
              + '<div style="font-size:18px;font-weight:800;color:#8a5200"><span style="font-size:28px">🥡</span> テイクアウト</div>'
              + '<div style="font-size:15px;font-weight:700;color:#8a5200">Takeout</div>'
              + '<div style="margin-top:8px;height:52px;line-height:52px;font-size:26px;font-weight:800;color:#8a5200">' + (cart[key] - eatQty(key)) + '</div>'
              + '</div></div>'"""
rep(old, new)

open(path, "w", encoding="utf-8").write(src)
print("patched OK", path)
