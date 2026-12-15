#!/usr/bin/env python3
# Pickup time up + highlighted; takeout/eat-in buttons smaller (Ali 2026-12-15)
import re, sys
path = sys.argv[1]
src = open(path, encoding='utf-8').read()

# 1) shrink mode buttons
src = src.replace('padding:16px 4px;border-radius:14px', 'padding:8px 2px;border-radius:12px')
src = src.replace('min-height:76px', 'min-height:54px')
src = src.replace('<span style="font-size:20px">🥡 Takeout</span><br><span style="font-size:17px">テイクアウト</span><br><span style="font-size:14px">Bawa pulang</span>',
'<span style="font-size:16px">🥡 Takeout</span> <span style="font-size:14px">テイクアウト</span>')
src = src.replace('<span style="font-size:20px">🪑🍽 Eat-in</span><br><span style="font-size:17px">店内飲食</span><br><span style="font-size:14px">Makan di tempat</span>',
'<span style="font-size:16px">🪑 Eat-in</span> <span style="font-size:14px">店内飲食</span>')
src = src.replace('<span style="font-size:20px">🪑🥡 Both</span><br><span style="font-size:17px">両方</span><br><span style="font-size:14px">Keduanya</span>',
'<span style="font-size:16px">🥡🪑 Both</span> <span style="font-size:14px">両方</span>')

# 2) highlight pickup field + bigger selects
old_label = '<label for="pickup-time" id="pickup-time-label">受け取り希望時間（必須）<span class="bi-en">Pickup Time — Required</span></label>'
new_label = '<label for="pickup-time" id="pickup-time-label" style="font-size:20px;font-weight:900;color:#064d29">⏰ 受け取り時間 <span style="background:#c0392b;color:#fff;border-radius:8px;padding:2px 8px;font-size:14px">必須</span><span class="bi-en">Pickup Time — Required</span></label>'
assert old_label in src; src = src.replace(old_label, new_label, 1)
old_sel = '<select id="pickup-date" style="font-size:20px;font-weight:800;padding:12px;width:100%;margin-bottom:8px"></select><select id="pickup-time"></select>'
new_sel = '<div style="display:flex;gap:8px"><select id="pickup-date" style="flex:1;font-size:19px;font-weight:800;padding:14px;border:3px solid #d4a017;border-radius:12px;background:#fff8e1"></select><select id="pickup-time" style="flex:1;font-size:22px;font-weight:900;padding:14px;border:3px solid #d4a017;border-radius:12px;background:#fff8e1;color:#064d29"></select></div>'
assert old_sel in src; src = src.replace(old_sel, new_sel, 1)

# 3) move pickup field above mode field
m_pick = re.search(r'          <div class="field">\n            <label for="pickup-time".*?</div>\n', src, re.S)
assert m_pick, 'pickup field not found'
pick = m_pick.group(0)
src = src.replace(pick, '', 1)
anchor = '          <div class="field">\n            <label>ご利用方法'
assert anchor in src
pick_box = pick.replace('<div class="field">', '<div class="field" style="border:3px solid #d4a017;background:#fffdf3;border-radius:16px;padding:14px">', 1)
src = src.replace(anchor, pick_box + anchor, 1)
open(path, 'w', encoding='utf-8').write(src)
print('patched OK')
