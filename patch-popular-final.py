#!/usr/bin/env python3
# Pre-render Popular cards statically into #pop-strip with small thumbs so they
# show immediately during load (Ali 2026-12-15). renderPopular() already
# returns early when strip has content; syncItemUI still wires quantities.
import sys, re, base64, io, html
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
POP = ["mutton-kacchi-biryani","chicken-biryani","mutton-biryani","beef-biryani","chicken-kuttu","mutton-kuttu","beef-kuttu","ayam-pedas","nashigoreng-rendang","butter-chicken","chicken-curry","mutton-curry","beef-curry","beef-kala-bhuna","beef-rendang","nihari-mutton","keema-curry","aloo-keema","keema-palak","tandoori-chicken","chicken-tikka","sheek-kebab","garlic-nan","cheese-nan","chocolate-nan","plain-nan","parata","tandoori-roti"]
SPICY_CATS = {"mutton","beef","veg","chicken"}
try:
    from PIL import Image
    HAVE_PIL = True
except Exception:
    HAVE_PIL = False

def thumb(data_uri):
    if not HAVE_PIL:
        return data_uri
    try:
        raw = base64.b64decode(data_uri.split(',',1)[1])
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        im.thumbnail((480,480))
        buf = io.BytesIO(); im.save(buf,'JPEG',quality=72)
        return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()
    except Exception:
        return data_uri

def spice_html(mid, jp, en):
    btns = ''
    for i in range(1,6):
        btns += (f'<button type="button" role="radio" aria-checked="{"true" if i==3 else "false"}" '
                 f'class="sp-chili" aria-label="辛さレベル {i} / Spice level {i}" title="辛さ {i} / Spice level {i}" '
                 f'onclick="setDishSpice(\'{mid}\',{i})"><span class="sp-num">{i}</span> '
                 f'<span class="sp-peppers">{"🌶"*i}</span></button>')
    return (f'<div class="dish-spice pop-spice"><span class="sp-lab">辛さ Spice</span>'
            f'<span class="sp-mini" role="radiogroup" aria-label="{html.escape(jp)}の辛さ / Spice level for {html.escape(en)}">'
            f'{btns}</span><span class="sp-now">3（中辛 / Medium）</span></div>')


DESC = {
"mutton-kacchi-biryani":"骨付きマトンと香り高いバスマティ米の王様ビリヤニ",
"chicken-biryani":"スパイスで炊き込んだチキンとバスマティ米",
"mutton-biryani":"柔らかマトンと香辛料の炊き込みご飯",
"beef-biryani":"濃厚ビーフとバスマティ米のビリヤニ",
"chicken-kuttu":"刻んだパラタとチキンのスリランカ風炒め",
"mutton-kuttu":"刻んだパラタとマトンのスリランカ風炒め",
"beef-kuttu":"刻んだパラタとビーフのスリランカ風炒め",
"ayam-pedas":"激辛チキンのインドネシア風煮込み",
"nashigoreng-rendang":"ルンダン風味のインドネシア炒飯、激辛",
"butter-chicken":"クリーミーなトマトとバターの人気カレー",
"chicken-curry":"定番のチキンカレー、スパイス香る",
"mutton-curry":"柔らかマトンの濃厚カレー",
"beef-curry":"じっくり煮込んだビーフカレー",
"beef-kala-bhuna":"濃厚スパイスのバングラデシュ風ビーフ",
"beef-rendang":"ココナッツで煮込んだインドネシア風ビーフ",
"nihari-mutton":"とろけるマトンの伝統シチュー",
"keema-curry":"ひき肉のスパイシーカレー",
"aloo-keema":"じゃがいもとひき肉のカレー",
"keema-palak":"ほうれん草とひき肉のカレー",
"tandoori-chicken":"窯焼きスパイシーチキン",
"chicken-tikka":"窯焼きチキンの串焼き",
"sheek-kebab":"ひき肉の窯焼きケバブ",
"garlic-nan":"にんにく香る窯焼きナン",
"cheese-nan":"チーズたっぷりの窯焼きナン",
"chocolate-nan":"チョコレート入りの甘いナン",
"plain-nan":"シンプルな窯焼きナン",
"parata":"層になった焼きパン",
"tandoori-roti":"全粒粉の窯焼きロティ",
}

cards = ''
for rank, mid in enumerate(POP, 1):
    m = re.search(r'\{\s*id:"' + re.escape(mid) + r'",\s*cat:"([^"]+)",\s*jp:"([^"]+)",\s*en:"([^"]+)",\s*price:(\d+),\s*img:"(data:image/[^"]+)"', src)
    assert m, f'item not found: {mid}'
    cat, jp, en, price, img = m.group(1), m.group(2), m.group(3), int(m.group(4)), m.group(5)
    spice = spice_html(mid, jp, en) if cat in SPICY_CATS else ''
    flag = '🇮🇩 ' if mid in ('ayam-pedas','nashigoreng-rendang') else ('🇱🇰 ' if mid.endswith('-kuttu') else '')
    hot = ' <span style="color:#c62828">🌶🌶 VERY HOT</span>' if mid in ('ayam-pedas','nashigoreng-rendang') else ''
    CURRY = ('butter-chicken','chicken-curry','mutton-curry','beef-curry','beef-kala-bhuna','beef-rendang','nihari-mutton','keema-curry','aloo-keema','keema-palak')
    nanfree = '<div style="display:inline-block;background:#0a7a42;color:#fff;font-weight:800;font-size:13px;border-radius:8px;padding:2px 8px;margin:2px 0">🫓 プレーン�バターナン1枚無料 / 1 pc Plain Butter Nan FREE</div>' if mid in CURRY else ''
    cards += (f'<article class="pop-card" id="pop-dish-{mid}">'
              f'<div class="pop-photo"><img src="{thumb(img)}" alt="{html.escape(jp)}" />'
              f'<span class="pop-rank" aria-label="人気ランキング{rank}位 / Rank {rank}">{rank}</span></div>'
              f'<div class="pop-body"><div class="pop-en">{flag}{en}{hot}</div><div class="pop-jp">{jp}</div><div style="font-size:13px;color:#555;margin:2px 0">{DESC.get(mid,"")}</div>{nanfree}{spice}'
              f'<div class="dish-foot pop-foot"><span class="price">{price:,}円 <small>税込</small></span>'
              f'<button class="add-btn" id="pop-add-{mid}" onclick="changeQty(\'{mid}\',1)">追加 / Add</button>'
              f'<span class="stepper" id="pop-step-{mid}">'
              f'<button onclick="changeQty(\'{mid}\',-1)" aria-label="減らす">−</button>'
              f'<span class="qty" id="pop-qty-{mid}">0</span>'
              f'<button onclick="changeQty(\'{mid}\',1)" aria-label="増やす">＋</button>'
              f'</span></div></div></article>')

import re as _re
src = _re.sub(r'<div class="pop-strip" id="pop-strip">.*?</div>\s*</section>',
              '<div class="pop-strip" id="pop-strip"><!--popularfast-->' + cards + '</div></section>',
              src, count=1, flags=_re.S)
import re as _r2
ids = ', '.join('"%s"' % p for p in POP)
src, n = _r2.subn(r'var POPULAR_IDS = \[[^\]]+\]', 'var POPULAR_IDS = [' + ids + ']', src, count=1)
assert n == 1
open(path, 'w', encoding='utf-8').write(src)
print('patched OK, PIL:', HAVE_PIL, 'cards bytes:', len(cards))
