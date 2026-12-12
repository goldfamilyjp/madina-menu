import sys, re
path = sys.argv[1]
src = open(path, encoding='utf-8').read()

# 1) rows: checkbox -> quantity stepper (regex over generated rows)
row_re = re.compile(
 r'<label style="display:flex;align-items:center;gap:12px;padding:13px 14px;border:2px solid #cfe8d8;border-radius:12px;margin-top:8px;font-size:18px;font-weight:600;cursor:pointer;min-height:52px">'
 r'<input type="checkbox" class="rsv-menu-check" value="([^"]+)" style="width:26px;height:26px;flex:none">'
 r'<span style="flex:1">[^<]+</span><span style="color:#0a7a42;font-weight:800">([^<]*)</span></label>')
def row_sub(m):
    name, price = m.group(1), m.group(2)
    return ('<div style="display:flex;align-items:center;gap:10px;padding:10px 14px;border:2px solid #cfe8d8;border-radius:12px;margin-top:8px;font-size:18px;font-weight:600;min-height:56px">'
      '<span style="flex:1">%s<br><span style="color:#0a7a42;font-weight:800;font-size:16px">%s</span></span>'
      '<button type="button" class="rsv-qty-btn" data-name="%s" data-d="-1" style="width:48px;height:48px;border:2px solid #0a7a42;background:#eafaf1;color:#064d29;border-radius:12px;font-size:24px;font-weight:800;cursor:pointer">−</button>'
      '<span class="rsv-qty-num" data-name="%s" style="min-width:30px;text-align:center;font-size:20px;font-weight:800">0</span>'
      '<button type="button" class="rsv-qty-btn" data-name="%s" data-d="1" style="width:48px;height:48px;border:2px solid #0a7a42;background:#0a7a42;color:#fff;border-radius:12px;font-size:24px;font-weight:800;cursor:pointer">＋</button></div>'
      % (name, price, name, name, name))
src, n = row_re.subn(row_sub, src)
assert n == 15, "rows %d" % n

# 2) JS: menu text + summary from quantities
old_js_start = 'function rsvMenuText(){'
old_js_end = 'document.getElementById("rsv-submit-wa").addEventListener'
i = src.find(old_js_start); j = src.find(old_js_end)
assert i != -1 and j != -1 and i < j
new_js = """var rsvQty = {};
function rsvPicked(){
var picked = [];
document.querySelectorAll(".rsv-qty-num").forEach(function(el){
var q = rsvQty[el.getAttribute("data-name")] || 0;
if (q > 0) picked.push(el.getAttribute("data-name") + " ×" + q);
});
return picked;
}
function rsvMenuText(){
var picked = rsvPicked();
var note = document.getElementById("rsv-menu").value.trim();
if (note) picked.push(note);
return picked.join(", ");
}
document.getElementById("rsv-menu-btn").addEventListener("click", function(){
var list = document.getElementById("rsv-menu-list");
list.style.display = list.style.display === "none" ? "block" : "none";
});
document.querySelectorAll(".rsv-qty-btn").forEach(function(b){
b.addEventListener("click", function(){
var name = b.getAttribute("data-name");
var q = Math.max(0, Math.min(50, (rsvQty[name] || 0) + parseInt(b.getAttribute("data-d"), 10)));
rsvQty[name] = q;
document.querySelectorAll(".rsv-qty-num").forEach(function(el){
if (el.getAttribute("data-name") === name) el.textContent = q;
});
var picked = rsvPicked();
var sum = document.getElementById("rsv-menu-summary");
if (picked.length){ sum.textContent = "✓ " + picked.join(", "); sum.style.display = "block"; }
else sum.style.display = "none";
});
});
"""
src = src[:i] + new_js + src[j:]
open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
