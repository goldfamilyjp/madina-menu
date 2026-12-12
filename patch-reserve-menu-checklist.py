import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
items = [
 ("Classic Lunch / クラシックランチ", "790円"),
 ("Business Lunch / ビジネスランチ", "990円"),
 ("Masala Lunch / マサラランチ", "1,290円"),
 ("Indo Lunch / インドランチ", "1,190円"),
 ("Chicken Biryani / チキンビリヤニ", "1,090円"),
 ("Mutton Biryani / マトンビリヤニ", "1,190円"),
 ("Premium Biryani Set / プレミアムビリヤニセット", "1,390円"),
 ("Madina Special Biryani Set / マディナスペシャルビリヤニセット", "1,590円"),
 ("Butter Chicken / バターチキン", "1,090円"),
 ("Beef Kala Bhuna / ビーフ・カラブナ", "1,490円"),
 ("Tandoori Chicken / タンドリーチキン", "550円"),
 ("Garlic Nan / ガーリックナン", "350円"),
 ("Cheese Nan / チーズナン", "690円"),
 ("Mango Lassi / マンゴーラッシー", "450円"),
 ("Buffet / バイキング", ""),
]
rows = "\n".join(
 '<label style="display:flex;align-items:center;gap:12px;padding:13px 14px;border:2px solid #cfe8d8;border-radius:12px;margin-top:8px;font-size:18px;font-weight:600;cursor:pointer;min-height:52px">'
 '<input type="checkbox" class="rsv-menu-check" value="%s" style="width:26px;height:26px;flex:none">'
 '<span style="flex:1">%s</span><span style="color:#0a7a42;font-weight:800">%s</span></label>' % (n, n, p)
 for n, p in items)
old = '<input type="text" id="rsv-menu" placeholder="Buffet, course, biryani… / バイキング、コースなど">'
new = old + """
<button type="button" id="rsv-menu-btn" style="display:block;width:100%;margin-top:10px;background:#eafaf1;color:#064d29;border:2px solid #0a7a42;border-radius:14px;padding:15px;font-size:19px;font-weight:800;cursor:pointer;min-height:58px">🍽 メニューを選ぶ / Choose menu ▼</button>
<div id="rsv-menu-list" style="display:none;margin-top:4px">
""" + rows + """
</div>
<div id="rsv-menu-summary" style="display:none;margin-top:10px;background:#eafaf1;border-radius:10px;padding:12px;font-size:16px;font-weight:700;color:#064d29"></div>"""
assert src.count(old) == 1
src = src.replace(old, new)

old2 = 'menu: document.getElementById("rsv-menu").value,'
new2 = 'menu: rsvMenuText(),'
assert src.count(old2) == 1
src = src.replace(old2, new2)

old3 = 'document.getElementById("rsv-submit-wa").addEventListener'
new3 = """function rsvMenuText(){
var picked = [];
document.querySelectorAll(".rsv-menu-check:checked").forEach(function(c){ picked.push(c.value); });
var note = document.getElementById("rsv-menu").value.trim();
if (note) picked.push(note);
return picked.join(", ");
}
document.getElementById("rsv-menu-btn").addEventListener("click", function(){
var list = document.getElementById("rsv-menu-list");
list.style.display = list.style.display === "none" ? "block" : "none";
});
document.querySelectorAll(".rsv-menu-check").forEach(function(c){
c.addEventListener("change", function(){
var picked = [];
document.querySelectorAll(".rsv-menu-check:checked").forEach(function(x){ picked.push(x.value); });
var sum = document.getElementById("rsv-menu-summary");
if (picked.length){ sum.textContent = "✓ " + picked.join(", "); sum.style.display = "block"; }
else sum.style.display = "none";
});
});
document.getElementById("rsv-submit-wa").addEventListener"""
assert src.count(old3) == 1
src = src.replace(old3, new3)
open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
