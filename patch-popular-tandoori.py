#!/usr/bin/env python3
"""Add Tandoori Chicken Biryani to the Popular section (Biryani group).

Popular cards are generated: this inserts the new card after Beef Biryani
(rank 5), renumbers all pop-rank badges, and regenerates POPULAR_IDS
(30 -> 31 ids; 32 cards on the page incl. the Year Ending Offer card,
which is JS-injected first and left unchanged). Also adds the matching
POP_CHIPS / VA_DESC entries. All other Popular items/order unchanged.
Source item (regular Rice & Biryani card): Tandoori Chicken Biryani Rice,
1,090 yen, img/07c601630b78a448.webp, jp name with Rice suffix.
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
if "year-ending-offer" not in s:
    sys.exit("Year Ending Offer card code not found")

# --- regenerate POPULAR_IDS: insert after Beef Biryani (Biryani group) ---
m = re.search(r"const POPULAR_IDS=\[(.*?)\];", s, re.S)
ids = re.findall(r"'([^']+)'", m.group(1))
assert len(ids) == 30, len(ids)
assert ids[3] == "beef-biryani", ids[:5]
assert ID not in ids
new_ids = ids[:4] + [ID] + ids[4:]
s = s[:m.start(1)] + ",".join("'" + i + "'" for i in new_ids) + s[m.end(1):]

# --- insert generated Popular card after the Beef Biryani card ---
card = """<article class="pop-card" id="pop-dish-tandoori-chicken-biryani-rice"><div class="pop-photo"><img src="img/07c601630b78a448.webp" alt="タンドリーチキンビリヤニ" width="1024" height="640" loading="lazy" decoding="async" /><span class="pop-rank" aria-label="人気ランキング5位 / Rank 5">5</span></div><div class="pop-body"><div class="pop-en">Tandoori Chicken Biryani</div><div class="pop-jp">タンドリーチキンビリヤニ</div><div class="dish-foot pop-foot"><span class="price">1,090円 <small>税込</small></span><button class="add-btn" id="pop-add-tandoori-chicken-biryani-rice" onclick="changeQty('tandoori-chicken-biryani-rice',1)">追加 / Add</button><span class="stepper" id="pop-step-tandoori-chicken-biryani-rice"><button onclick="changeQty('tandoori-chicken-biryani-rice',-1)" aria-label="減らす">−</button><span class="qty" id="pop-qty-tandoori-chicken-biryani-rice">0</span><button onclick="changeQty('tandoori-chicken-biryani-rice',1)" aria-label="増やす">＋</button></span></div></div><div style="grid-column:1/-1;padding:0 11px 10px"><div style="font-size:12px;color:#777">材料：タンドリーチキン・バスマティ米・玉ねぎ・スパイス</div><div style="font-size:14px;font-weight:700;color:#0a7a42">窯焼きタンドリーチキンの香ばしさが広がる贅沢ビリヤニ！</div></div></article>"""
assert "{jp}" not in card and "{spice}" not in card
start = s.index('id="pop-dish-beef-biryani"')
end = s.index("</article>", start) + len("</article>")
s = s[:end] + card + s[end:]

# --- renumber every pop-rank badge in document order (1..31) ---
count = [0]

def rank(_mo):
    count[0] += 1
    n = count[0]
    return '<span class="pop-rank" aria-label="人気ランキング%d位 / Rank %d">%d</span>' % (n, n, n)

s = re.sub(r'<span class="pop-rank" aria-label="人気ランキング\d+位 / Rank \d+">\d+</span>', rank, s)
assert count[0] == 31, count[0]
assert s.count('class="pop-card"') == 31

# --- matching POP_CHIPS / VA_DESC entries, after Beef Biryani ---
s2 = re.sub(r"(\['beef-biryani','[^']*'\],)", r"\1['tandoori-chicken-biryani-rice','タンドリーチキンビリヤニ']," , s, count=1)
assert s2 != s, "POP_CHIPS anchor not found"
s = s2
s2 = re.sub(r"('beef-biryani':\{[^}]*\},)", r"\1'tandoori-chicken-biryani-rice':{ing:'タンドリーチキン・バスマティ米・玉ねぎ・スパイス',line:'窯焼きタンドリーチキンの香ばしさが広がる贅沢ビリヤニ！'}," , s, count=1)
assert s2 != s, "VA_DESC anchor not found"
s = s2

open(path, "w", encoding="utf-8").write(s)
print("OK: Popular now", len(new_ids), "ids; new rank 5:", ID)
