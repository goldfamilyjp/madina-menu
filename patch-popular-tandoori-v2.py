#!/usr/bin/env python3
"""Add Tandoori Chicken Biryani to the Popular section (Biryani group).

Inserts the generated Popular card after Beef Biryani (rank 5), renumbers
all pop-rank badges, regenerates POPULAR_IDS (30 -> 31 ids; 32 cards on
the page incl. the Year Ending Offer card, JS-injected first, unchanged),
and adds matching POP_CHIPS / VA_DESC entries. Other items/order unchanged.
Source item: Tandoori Chicken Biryani Rice, 1,090 yen,
img/07c601630b78a448.webp (1024x640).
"""
import re
import sys

path = "index.html"
s = open(path, encoding="utf-8").read()
ID = "tandoori-chicken-biryani-rice"

if 'id="dish-' + ID + '"' not in s:
    sys.exit("regular menu item missing: " + ID)
if 'id="pop-dish-' + ID + '"' in s:
    sys.exit("already in Popular: " + ID)

# --- regenerate POPULAR_IDS: insert after Beef Biryani (Biryani group) ---
m = re.search(r'var POPULAR_IDS = \[(.*?)\];', s, re.S)
assert m, "POPULAR_IDS not found"
ids = re.findall(r'"([^"]+)"', m.group(1))
assert len(ids) == 30, len(ids)
assert ids[3] == "beef-biryani", ids[:5]
assert ID not in ids
new_ids = ids[:4] + [ID] + ids[4:]
regen = 'var POPULAR_IDS = [' + ", ".join('"' + i + '"' for i in new_ids) + '];'
s = s[:m.start()] + regen + s[m.end():]

# --- insert generated Popular card after the Beef Biryani card ---
card = """<article class="pop-card" id="pop-dish-tandoori-chicken-biryani-rice"><div class="pop-photo"><img src="img/07c601630b78a448.webp" alt="タンドリーチキンビリヤニ" width="1024" height="640" loading="lazy" decoding="async" /><span class="pop-rank" aria-label="人気ランキング5位 / Rank 5">5</span></div><div class="pop-body"><div class="pop-en">Tandoori Chicken Biryani</div><div class="pop-jp">タンドリーチキンビリヤニ</div><div class="dish-foot pop-foot"><span class="price">1,090円 <small>税込</small></span><button class="add-btn" id="pop-add-tandoori-chicken-biryani-rice" onclick="changeQty('tandoori-chicken-biryani-rice',1)">追加 / Add</button><span class="stepper" id="pop-step-tandoori-chicken-biryani-rice"><button onclick="changeQty('tandoori-chicken-biryani-rice',-1)" aria-label="減らす">−</button><span class="qty" id="pop-qty-tandoori-chicken-biryani-rice">0</span><button onclick="changeQty('tandoori-chicken-biryani-rice',1)" aria-label="増やす">＋</button></span></div></div><div style="grid-column:1/-1;padding:0 11px 10px"><div style="font-size:12px;color:#777">材料：タンドリーチキン・バスマティ米・玉ねぎ・スパイス</div><div style="font-size:14px;font-weight:700;color:#0a7a42">窯焼きタンドリーチキンの香ばしさが広がる贅沢ビリヤニ！</div></div></article>"""
assert "{jp}" not in card and "{spice}" not in card
before = s.count('class="pop-card"')
start = s.index('id="pop-dish-beef-biryani"')
end = s.index("</article>", start) + len("</article>")
s = s[:end] + card + s[end:]
assert s.count('class="pop-card"') == before + 1

# --- renumber every static pop-rank badge in document order (1..31) ---
count = [0]

def rank(_mo):
    count[0] += 1
    n = count[0]
    return '<span class="pop-rank" aria-label="人気ランキング%d位 / Rank %d">%d</span>' % (n, n, n)

s = re.sub(r'<span class="pop-rank" aria-label="人気ランキング\d+位 / Rank \d+">\d+</span>', rank, s)
assert count[0] == 31, count[0]

# --- matching POP_CHIPS / VA_DESC entries, after Beef Biryani ---
chip = '["タンドリーチキンビリヤニは？", "item:Tandoori Chicken Biryani Rice"], '
s2 = re.sub(r'(\["ビーフビリヤニは？", "item:Beef Biryani"\], )', r'\1' + chip, s, count=1)
assert s2 != s, "POP_CHIPS anchor not found"
s = s2
desc = '"Tandoori Chicken Biryani Rice": "窯焼きタンドリーチキンの香ばしさが広がる贅沢ビリヤニ！材料：タンドリーチキン、バスマティ米、玉ねぎ、スパイス。", '
s2 = re.sub(r'("Beef Biryani": "[^"]*", )', r'\1' + desc, s, count=1)
assert s2 != s, "VA_DESC anchor not found"
s = s2

open(path, "w", encoding="utf-8").write(s)
print("OK: Popular now", len(new_ids), "ids; new rank 5:", ID)
