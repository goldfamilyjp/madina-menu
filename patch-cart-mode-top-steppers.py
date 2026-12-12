#!/usr/bin/env python3
"""Mode selector on top of cart; takeout box gets -/+ (can add more); eat-in + adds when no takeout left."""
import sys
path = sys.argv[1]
src = open(path, encoding="utf-8").read()

def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, "count %d for %s" % (c, old[:70])
    src = src.replace(old, new)

# 1) steppers logic
old = """      function setLineEat(key, d){
        lineEat[key] = Math.max(0, Math.min(cart[key] || 0, eatQty(key) + d));
        renderCartLines();
      }"""
new = """      function setLineEat(key, d){
        var q = cart[key] || 0, e = eatQty(key);
        if (d > 0 && e >= q) { cart[key] = q + 1; lineEat[key] = e + 1; }
        else lineEat[key] = Math.max(0, Math.min(q, e + d));
        renderCartLines(); syncCartBar();
      }
      function setLineTake(key, d){
        var q = cart[key] || 0, e = eatQty(key), t = q - e;
        if (d > 0) { cart[key] = q + 1; lineEat[key] = e; }
        else if (t > 0 && q > 1) { cart[key] = q - 1; lineEat[key] = e; }
        renderCartLines(); syncCartBar();
      }"""
rep(old, new)

# 2) takeout box: - n + buttons
old = """              + '<div style="margin-top:8px;height:52px;line-height:52px;font-size:26px;font-weight:800;color:#8a5200">' + (cart[key] - eatQty(key)) + '</div>'"""
new = """              + '<div style="display:flex;align-items:center;justify-content:center;gap:10px;margin-top:8px">'
              + '<button onclick="setLineTake(\\'' + key + '\\',-1)" style="width:52px;height:52px;border:2px solid #e08a00;background:#fff;color:#8a5200;border-radius:12px;font-size:26px;font-weight:800;cursor:pointer">−</button>'
              + '<span style="min-width:34px;text-align:center;font-size:26px;font-weight:800;color:#8a5200">' + (cart[key] - eatQty(key)) + '</span>'
              + '<button onclick="setLineTake(\\'' + key + '\\',1)" style="width:52px;height:52px;border:2px solid #e08a00;background:#e08a00;color:#fff;border-radius:12px;font-size:26px;font-weight:800;cursor:pointer">＋</button>'
              + '</div>'"""
rep(old, new)

# 3) move mode selector field above cart lines (top of checkout)
old = """        <div id="cart-lines"></div>"""
new = """        <div id="mode-slot"></div>
        <div id="cart-lines"></div>"""
rep(old, new)

old = """      function setOrderMode(m){"""
new = """      (function(){ var b = document.getElementById("mode-takeout"); var slot = document.getElementById("mode-slot"); if (b && slot) { var f = b.closest(".field"); if (f) slot.appendChild(f); } })();
      function setOrderMode(m){"""
rep(old, new)

open(path, "w", encoding="utf-8").write(src)
print("patched OK", path)
