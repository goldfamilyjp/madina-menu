#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
board='''<div id="notice-board" style="margin:14px auto;max-width:520px;background:#111;color:#fff;border:6px solid #5d4037;border-radius:8px;padding:18px 16px;text-align:center;box-shadow:0 8px 20px rgba(0,0,0,.35)">
<div style="font-size:15px;letter-spacing:.3em;color:#ffd54f;font-weight:900">本日のおすすめ</div>
<div style="font-size:26px;font-weight:900;margin-top:4px">TODAY'S SPECIAL</div>
<div id="notice-today" style="font-size:21px;font-weight:900;line-height:1.6;margin-top:10px;color:#fff"></div>
</div>
<script>(function(){var d=new Date(new Date().toLocaleString("en-US",{timeZone:"Asia/Tokyo"})).getDay();var t="";if(d===5)t="🕌 金曜 安城店<br>ビリヤニ 800円（33% OFF）<br>ビュッフェ 1,300円<br><span style=\\"font-size:17px\\">Friday Anjo: Biryani 800 yen / Buffet 1,300 yen<br>Jumat Anjo: Biryani 800 yen / Buffet 1,300 yen</span>";else if(d===6)t="🎉 土曜 安城店・豊田店<br>スペシャルビュッフェ 1,390円<br><span style=\\"font-size:17px\\">Saturday Anjo & Toyota: Special Buffet 1,390 yen<br>Sabtu Anjo & Toyota: Buffet Spesial 1,390 yen</span>";else if(d===0)t="🍛 日曜<br>バターチキン 790円（28% OFF）<br><span style=\\"font-size:17px\\">Sunday: Butter Chicken 790 yen (28% OFF)<br>Minggu: Butter Chicken 790 yen (28% OFF)</span>";else t="🍱 ランチセット 790円〜<br><span style=\\"font-size:17px\\">Lunch Sets from 790 yen<br>Set Makan Siang mulai 790 yen</span>";document.getElementById("notice-today").innerHTML=t;})();</script>
'''
anchor='    <!-- HERO -->'
assert board not in src and src.count(anchor)==1
src=src.replace(anchor, board+anchor)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
