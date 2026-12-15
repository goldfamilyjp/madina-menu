#!/usr/bin/env python3
# Pre-render Popular cards statically into #pop-strip with small thumbs so they
# show immediately during load (Ali 2026-12-15). renderPopular() already
# returns early when strip has content; syncItemUI still wires quantities.
import sys, re, base64, io, html
path = sys.argv[1]
src = open(path, encoding='utf-8').read()
POP = ["mutton-kacchi-biryani","chicken-biryani","mutton-biryani","beef-biryani","chicken-kuttu","mutton-kuttu","beef-kuttu","ayam-pedas","nashigoreng-rendang","butter-chicken","chicken-curry","mutton-curry","beef-curry","beef-kala-bhuna","beef-rendang","nihari-mutton","keema-curry","aloo-keema","keema-palak","chicken-masala","mutton-masala","tandoori-chicken","chicken-tikka","sheek-kebab","garlic-nan","cheese-nan","chocolate-nan","plain-nan","parata","tandoori-roti"]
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

CHILI='<svg class="chili-svg" viewBox="0 0 24 24" width="22" height="22"><path d="M16.5 3.5c.8-1.2 2.4-1.7 3.8-1.2-.5 1.2-1.6 2-3 2.2C19 6 20 8.4 19.3 11 17.9 16.4 12 21 5.6 21.6c-1 .1-1.6-1.1-.9-1.9C8.6 15.4 13 11 15.2 6.4c.4-.9.8-1.9 1.3-2.9z" fill="#d92323"/></svg>'
def spice_html(mid, jp, en):
    btns = ''
    for i in range(1,6):
        btns += (f'<button type="button" role="radio" aria-checked="{"true" if i==3 else "false"}" '
                 f'class="sp-chili" aria-label="辛さレベル {i} / Spice level {i}" title="辛さ {i} / Spice level {i}" '
                 f'onclick="setDishSpice(\'{mid}\',{i})"><span class="sp-num">{i}</span> '
                 f'<span class="sp-peppers">{CHILI*i}</span></button>')
    return (f'<div class="dish-spice pop-spice"><span class="sp-lab">辛さ Spice</span>'
            f'<span class="sp-mini" role="radiogroup" aria-label="{html.escape(jp)}の辛さ / Spice level for {html.escape(en)}">'
            f'{btns}</span><span class="sp-now">3（中辛 / Medium）</span></div>')


DESC = {
"mutton-kacchi-biryani":"一度食べたら忘れられない、骨付きマトンの王様ビリヤニ！",
"chicken-biryani":"香りが食欲をそそる、人気No.1チキンビリヤニ！",
"mutton-biryani":"とろけるマトンと香辛料の至福の一皿！",
"beef-biryani":"濃厚ビーフの旨みがぎっしり詰まった一皿！",
"chicken-kuttu":"スリランカの屋台の味、そのまま日本で！",
"mutton-kuttu":"マトンの旨み爆発、スリランカ名物！",
"beef-kuttu":"ビーフ好き必食のスリランカ風炒め！",
"ayam-pedas":"辛いもの好きに挑戦状、激辛インドネシアチキン！",
"nashigoreng-rendang":"ルンダンの深いコク、やみつき激辛炒飯！",
"butter-chicken":"誰もが恋する、クリーミーな人気カレー！",
"chicken-curry":"毎日食べたい、定番の美味しさ！",
"mutton-curry":"柔らかマトンにスパイスが染み込んだ逸品！",
"beef-curry":"じっくり煮込んだ、深いコクのビーフ！",
"beef-kala-bhuna":"バングラデシュの誇り、濃厚スパイスビーフ！",
"beef-rendang":"世界一美味しい料理に選ばれたルンダン！",
"nihari-mutton":"とろける食感、伝統のマトンシチュー！",
"keema-curry":"ひき肉の旨みが止まらないスパイシーカレー！",
"aloo-keema":"ほくほくじゃがいもとひき肉の相性抜群！",
"keema-palak":"ほうれん草の緑とひき肉の旨みが絶妙！",
"chicken-masala":"濃厚マサラが絡む、スパイシーな人気カレー！",
"mutton-masala":"柔らかマトンに濃厚マサラ、食べ応え満点！",
"tandoori-chicken":"窯焼きの香ばしさ、ジューシーな一本！",
"chicken-tikka":"スパイス香る窯焼きチキン、ビールにも最高！",
"sheek-kebab":"肉汁あふれる窯焼きケバブ！",
"garlic-nan":"にんにくの香りがたまらない窯焼きナン！",
"cheese-nan":"とろ〜りチーズが伸びる幸せナン！",
"chocolate-nan":"デザート感覚の甘いチョコナン！",
"plain-nan":"カレーの最高の相棒、焼きたてナン！",
"parata":"サクサク層が楽しい焼きパン！",
"tandoori-roti":"ヘルシー全粒粉、窯焼きロティ！",
}

ING = {"mutton-kacchi-biryani": "材料：骨付きマトン・バスマティ米・玉ねぎ・ヨーグルト・サフラン・スパイス", "chicken-biryani": "材料：チキン・バスマティ米・玉ねぎ・トマト・スパイス", "mutton-biryani": "材料：マトン・バスマティ米・玉ねぎ・スパイス", "beef-biryani": "材料：ビーフ・バスマティ米・玉ねぎ・スパイス", "chicken-kuttu": "材料：刻んだパラタ・チキン・玉ねぎ・卵・スパイス", "mutton-kuttu": "材料：刻んだパラタ・マトン・玉ねぎ・卵・スパイス", "beef-kuttu": "材料：刻んだパラタ・ビーフ・玉ねぎ・卵・スパイス", "ayam-pedas": "材料：チキン・唐辛子・玉ねぎ・トマト・スパイス", "nashigoreng-rendang": "材料：ご飯・ビーフルンダン・卵・唐辛子・スパイス", "butter-chicken": "材料：チキン・トマト・バター・生クリーム・スパイス", "chicken-curry": "材料：チキン・玉ねぎ・トマト・スパイス", "mutton-curry": "材料：マトン・玉ねぎ・トマト・スパイス", "beef-curry": "材料：ビーフ・玉ねぎ・トマト・スパイス", "beef-kala-bhuna": "材料：ビーフ・玉ねぎ・マスタードオイル・濃厚スパイス", "beef-rendang": "材料：ビーフ・ココナッツミルク・唐辛子・スパイス", "nihari-mutton": "材料：マトン・小麦粉・玉ねぎ・スパイス", "keema-curry": "材料：ひき肉・玉ねぎ・トマト・スパイス", "aloo-keema": "材料：ひき肉・じゃがいも・玉ねぎ・スパイス", "keema-palak": "材料：ひき肉・ほうれん草・玉ねぎ・スパイス", "chicken-masala": "材料：チキン・玉ねぎ・トマト・濃厚マサラスパイス", "mutton-masala": "材料：マトン・玉ねぎ・トマト・濃厚マサラスパイス", "tandoori-chicken": "材料：骨付きチキン・ヨーグルト・スパイス", "chicken-tikka": "材料：チキン・ヨーグルト・スパイス", "sheek-kebab": "材料：ひき肉・玉ねぎ・スパイス", "garlic-nan": "材料：小麦粉・にんにく・バター", "cheese-nan": "材料：小麦粉・チーズ・バター", "chocolate-nan": "材料：小麦粉・チョコレート・バター", "plain-nan": "材料：小麦粉・バター", "parata": "材料：小麦粉・油", "tandoori-roti": "材料：全粒粉"}
cards = ''
for rank, mid in enumerate(POP, 1):
    m = re.search(r'\{\s*id:"' + re.escape(mid) + r'",\s*cat:"([^"]+)",\s*jp:"([^"]+)",\s*en:"([^"]+)",\s*price:(\d+),\s*img:"(data:image/[^"]+)"', src)
    assert m, f'item not found: {mid}'
    cat, jp, en, price, img = m.group(1), m.group(2), m.group(3), int(m.group(4)), m.group(5)
    spice = spice_html(mid, jp, en) if cat in SPICY_CATS else ''
    flag = '🇮🇩 ' if mid in ('ayam-pedas','nashigoreng-rendang') else ('🇱🇰 ' if mid.endswith('-kuttu') else '')
    hot = ' <span style="color:#c62828">🌶🌶 VERY HOT</span>' if mid in ('ayam-pedas','nashigoreng-rendang') else ''
    CURRY = ('butter-chicken','chicken-curry','mutton-curry','beef-curry','beef-kala-bhuna','beef-rendang','nihari-mutton','keema-curry','aloo-keema','keema-palak','chicken-masala','mutton-masala')
    nanfree = '<div style="display:inline-block;background:#0a7a42;color:#fff;font-weight:800;font-size:13px;border-radius:8px;padding:2px 8px;margin:2px 0">🫓 プレーン バターナン1枚無料 / 1 pc Plain Butter Nan FREE</div>' if mid in CURRY else ''
    cards += (f'<article class="pop-card" id="pop-dish-{mid}">'
              f'<div class="pop-photo"><img src="{thumb(img)}" alt="{html.escape(jp)}" />'
              f'<span class="pop-rank" aria-label="人気ランキング{rank}位 / Rank {rank}">{rank}</span></div>'
              f'<div class="pop-body"><div class="pop-en">{flag}{en}{hot}</div><div class="pop-jp">{jp}</div>{nanfree}{spice}'
              f'<div class="dish-foot pop-foot"><span class="price">{price:,}円 <small>税込</small></span>'
              f'<button class="add-btn" id="pop-add-{mid}" onclick="changeQty(\'{mid}\',1)">追加 / Add</button>'
              f'<span class="stepper" id="pop-step-{mid}">'
              f'<button onclick="changeQty(\'{mid}\',-1)" aria-label="減らす">−</button>'
              f'<span class="qty" id="pop-qty-{mid}">0</span>'
              f'<button onclick="changeQty(\'{mid}\',1)" aria-label="増やす">＋</button>'
              f'</span></div></div><div style="grid-column:1/-1;padding:0 11px 10px"><div style="font-size:12px;color:#777">{ING.get(mid,"")}</div><div style="font-size:14px;font-weight:700;color:#0a7a42">{DESC.get(mid,"")}</div></div></article>')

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
