import sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
name = "Mutton Kacchi Biryani / マトンカッチビリヤニ"
row = ('<div style="display:flex;align-items:center;gap:10px;padding:10px 14px;border:2px solid #f0c040;background:#fff8e6;border-radius:12px;margin-top:8px;font-size:18px;font-weight:600;min-height:56px">'
 '<span style="flex:1">%s <span style="background:#d92323;color:#fff;border-radius:8px;padding:2px 8px;font-size:13px;font-weight:800;vertical-align:middle">NEW</span><br>'
 '<span style="color:#0a7a42;font-weight:800;font-size:16px">1,490円</span></span>'
 '<button type="button" class="rsv-qty-btn" data-name="%s" data-d="-1" style="width:48px;height:48px;border:2px solid #0a7a42;background:#eafaf1;color:#064d29;border-radius:12px;font-size:24px;font-weight:800;cursor:pointer">−</button>'
 '<span class="rsv-qty-num" data-name="%s" style="min-width:30px;text-align:center;font-size:20px;font-weight:800">0</span>'
 '<button type="button" class="rsv-qty-btn" data-name="%s" data-d="1" style="width:48px;height:48px;border:2px solid #0a7a42;background:#0a7a42;color:#fff;border-radius:12px;font-size:24px;font-weight:800;cursor:pointer">＋</button></div>\n'
 % (name, name, name, name))
anchor = '<div id="rsv-menu-list" style="display:none;margin-top:4px">\n'
assert src.count(anchor) == 1
src = src.replace(anchor, anchor + row)
open(path, 'w', encoding='utf-8').write(src)
print("patched OK", path)
