#!/usr/bin/env python3
"""Time Sale static card (JS injection failed silently)."""
import re, sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
scripts=list(re.finditer(r'<script>(.*?)</script>', src, re.S))
for m in scripts:
    if 'friday-chicken-biryani' in m.group(1):
        src=src[:m.start()]+src[m.end():]
        break
def rep(old,new):
    global src
    assert src.count(old)==1, old[:70]
    src=src.replace(old,new)
rep('      var MENU = [', '''      var MENU = [
        { id:"friday-chicken-biryani", cat:"lunch", jp:"金曜スペシャル チキンビリヤニ（持ち帰り）", en:"Friday Special Chicken Biryani (Takeout)", price:800, img:"" },
        { id:"friday-mutton-biryani", cat:"lunch", jp:"金曜スペシャル マトンビリヤニ（持ち帰り）", en:"Friday Special Mutton Biryani (Takeout)", price:800, img:"" },
        { id:"sunday-butter-chicken", cat:"lunch", jp:"日曜スペシャル バターチキン", en:"Sunday Special Butter Chicken", price:790, img:"" },''')
rep('''      function changeQty(id, delta){
        if (delta > 0 && !branch){ requireBranch(); return; }''',
'''      function changeQty(id, delta){
        if (delta > 0 && String(id).indexOf("friday-") === 0){
          var _n = new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"}));
          var _m = _n.getHours()*60 + _n.getMinutes();
          if (_n.getDay() !== 5 || _m < 660 || _m >= 840){ alert("金曜11:00〜14:00限定です。\\nFriday Special: Fridays 11:00-14:00 only."); return; }
        }
        if (delta > 0 && String(id).indexOf("sunday-") === 0){
          var _n2 = new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"}));
          if (_n2.getDay() !== 0){ alert("日曜限定です。\\nSunday Special: Sundays only."); return; }
        }
        if (delta > 0 && !branch){ requireBranch(); return; }''')
rep('''      function eatQty(key){
        var q = cart[key] || 0;''',
'''      function eatQty(key){
        if (String(key).indexOf("friday-") === 0) return 0;
        var q = cart[key] || 0;''')
def row(id,en,jp,price,regular,note,badge):
    return f'''<div style="display:flex;gap:12px;align-items:center;margin-top:12px;background:#fff;border-radius:14px;padding:12px">
<div style="flex:1"><span style="background:#b3001b;color:#fff;font-weight:900;font-size:15px;padding:4px 10px;border-radius:999px">⏰ TIME SALE {badge}</span>
<div style="font-size:20px;font-weight:900;margin-top:6px">{en}</div>
<div style="font-size:16px;font-weight:700;color:#555">{jp}</div>
<div style="font-size:26px;font-weight:900;color:#b3001b"><span style="font-size:17px;color:#888;text-decoration:line-through">{regular}</span> {price}円 <span style="font-size:14px;color:#333">{note}</span></div></div>
<div style="text-align:center"><button type="button" onclick="changeQty('{id}',1)" style="background:#1a7f37;color:#fff;border:none;border-radius:12px;padding:14px 16px;font-size:17px;font-weight:800;cursor:pointer">追加 / Add</button>
<div style="margin-top:8px;font-size:18px;font-weight:800"><button type="button" onclick="changeQty('{id}',-1)" style="width:38px;height:38px;font-size:20px;border-radius:10px">−</button> <span id="qty-{id}">0</span> <button type="button" onclick="changeQty('{id}',1)" style="width:38px;height:38px;font-size:20px;border-radius:10px">＋</button></div></div></div>'''
card=f'''<section id="cat-timesale" style="margin:14px;padding:16px;border:4px solid #b3001b;border-radius:18px;background:linear-gradient(180deg,#fff8e1,#ffe082);box-shadow:0 6px 18px rgba(179,0,27,.25)">
<div style="text-align:center;font-size:24px;font-weight:900;color:#b3001b">⏰ TIME SALE / タイムセール</div>
<div style="text-align:center;font-size:20px;font-weight:900;margin-top:10px">🕌 毎週金曜 11:00〜14:00 Friday Special Biryani</div>
<div style="text-align:center;font-size:15px;font-weight:700">安城店・持ち帰りのみ / Anjo only, Takeout only</div>
{row('friday-chicken-biryani','Chicken Biryani','チキンビリヤニ',800,'1,190円','Takeout Only / 持ち帰りのみ','33% OFF')}
{row('friday-mutton-biryani','Mutton Biryani','マトンビリヤニ',800,'1,190円','Takeout Only / 持ち帰りのみ','33% OFF')}
<div style="text-align:center;font-size:20px;font-weight:900;margin-top:18px">🍛 毎週日曜 Sunday Butter Chicken Offer</div>
{row('sunday-butter-chicken','Butter Chicken','バターチキン',790,'1,090円','Sunday Only / 日曜限定','28% OFF')}
</section>
'''
rep('    <!-- QUICK MENU TILES -->', card+'    <!-- QUICK MENU TILES -->')
rep('<div class="quick-grid">', '''<div class="quick-grid">
        <a class="qtile" href="#cat-timesale" style="background:linear-gradient(135deg,#b3001b,#e65100);color:#fff;border:3px solid #ffd54f">
          <div><div class="q-jp">⏰ タイムセール</div><div class="q-en">TIME SALE</div><div class="q-sub">金曜ビリヤニ33%OFF・日曜バターチキン28%OFF</div></div>
          <span class="q-arrow" aria-hidden="true">›</span>
        </a>''')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
