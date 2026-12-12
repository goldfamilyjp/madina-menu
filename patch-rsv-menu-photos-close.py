#!/usr/bin/env python3
"""Reservation menu popup: dish photos + clear close option."""
import sys
path = sys.argv[1]
src = open(path, encoding="utf-8").read()

def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, "count %d for %s" % (c, old[:70])
    src = src.replace(old, new)

old = '''rsv-menu-btn").addEventListener("click", function(){
var list = document.getElementById("rsv-menu-list");
list.style.display = list.style.display === "none" ? "block" : "none";
});'''
new = '''rsv-menu-btn").addEventListener("click", function(){
var list = document.getElementById("rsv-menu-list");
var open = list.style.display === "none";
list.style.display = open ? "block" : "none";
this.innerHTML = open ? "\\u2715 \\u9589\\u3058\\u308b / Close \\u25b2" : "\\ud83c\\udf7d \\u30e1\\u30cb\\u30e5\\u30fc\\u3092\\u9078\\u3076 / Choose menu \\u25bc";
if (open && !list.getAttribute("data-photos")) {
  list.setAttribute("data-photos", "1");
  list.querySelectorAll(":scope > div").forEach(function(row){
    var span = row.querySelector("span");
    if (!span) return;
    var name = span.textContent.split(" /")[0].trim();
    var item = null;
    for (var i = 0; i < MENU.length; i++) { if (MENU[i].en === name) { item = MENU[i]; break; } }
    if (item && item.img) {
      var im = document.createElement("img");
      im.src = item.img; im.alt = name;
      im.style.cssText = "width:64px;height:64px;object-fit:cover;border-radius:10px;flex:0 0 64px";
      row.insertBefore(im, span);
    }
  });
  var closeBtn = document.createElement("button");
  closeBtn.type = "button";
  closeBtn.innerHTML = "\\u2715 \\u9589\\u3058\\u308b / Close";
  closeBtn.style.cssText = "display:block;width:100%;margin-top:12px;background:#064d29;color:#fff;border:0;border-radius:14px;padding:15px;font-size:19px;font-weight:800;cursor:pointer;min-height:58px";
  closeBtn.addEventListener("click", function(){
    list.style.display = "none";
    document.getElementById("rsv-menu-btn").innerHTML = "\\ud83c\\udf7d \\u30e1\\u30cb\\u30e5\\u30fc\\u3092\\u9078\\u3076 / Choose menu \\u25bc";
  });
  list.appendChild(closeBtn);
}
});'''
rep(old, new)

open(path, "w", encoding="utf-8").write(src)
print("patched OK", path)
