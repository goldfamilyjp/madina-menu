#!/usr/bin/env python3
"""Remove top Takeout/Eat-in/Both buttons; per-dish boxes decide. People row/time label follow derived mode."""
import sys
path = sys.argv[1]
src = open(path, encoding="utf-8").read()

def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, "count %d for %s" % (c, old[:70])
    src = src.replace(old, new)

# hide the mode selector field entirely (per-dish boxes are the selector now)
old = """      (function(){ var b = document.getElementById("mode-takeout"); var slot = document.getElementById("mode-slot"); if (b && slot) { var f = b.closest(".field"); if (f) slot.appendChild(f); } })();"""
new = """      (function(){ var b = document.getElementById("mode-takeout"); if (b) { var f = b.closest(".field"); if (f) f.style.display = "none"; } })();
      function syncDerivedModeUi(){
        var m = derivedMode();
        var row = byId("eatin-people-row"); if (row) row.style.display = m !== "takeout" ? "flex" : "none";
        var hint = byId("eatin-hint"); if (hint) hint.style.display = m !== "takeout" ? "block" : "none";
        var bh = byId("both-hint"); if (bh) bh.style.display = m === "both" ? "block" : "none";
        var lab = byId("pickup-time-label");
        if (lab) lab.innerHTML = m !== "takeout"
          ? 'ご来店希望時間（必須）<span class="bi-en">Arrival Time — Required</span>'
          : '受け取り希望時間（必須）<span class="bi-en">Pickup Time — Required</span>';
      }"""
rep(old, new)

# call it after every cart render
rep("wrap.innerHTML = html;", "wrap.innerHTML = html;\n        if (typeof syncDerivedModeUi === \"function\") syncDerivedModeUi();")

open(path, "w", encoding="utf-8").write(src)
print("patched OK", path)
