#!/usr/bin/env python3
"""Yellow offer box: Friday Jummah Anjo + Saturday buffet Toyota."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old='''        <div class="ob-offer">
          <span class="ob-offer-jp">🎁 セットご注文で、ナン1枚またはラッシーを無料サービス！冬限定でスープも選べます</span>
          <span class="ob-offer-en">Free plain naan or lassi with any set — winter soup available too!</span>
        </div>'''
new='''        <div class="ob-offer" style="text-align:left">
          <span class="ob-offer-jp" style="font-size:20px;color:#064d29;text-align:center;display:block">🎁 スペシャルオファー / SPECIAL OFFER 🎁</span>
          <span class="ob-offer-jp" style="font-size:17px">🕌 毎週金曜（ジュンマ）11:00〜14:00【安城店】</span>
          <span class="ob-offer-jp" style="font-size:19px;color:#b3001b">🍛 ビリヤニ持ち帰りスペシャル 800円 ／ ブッフェ 1,300円</span>
          <span class="ob-offer-en" style="font-size:14px">Every Friday (Jummah) 11:00-14:00, Anjo: Biryani Takeout Special 800 yen / Buffet 1,300 yen</span>
          <span class="ob-offer-jp" style="font-size:17px;margin-top:8px">🎉 毎週土曜【豊田店】スペシャルブッフェ</span>
          <span class="ob-offer-jp" style="font-size:19px;color:#b3001b">🍽 土曜ブッフェ 1,390円</span>
          <span class="ob-offer-en" style="font-size:14px">Every Saturday, Toyota: Special Buffet 1,390 yen</span>
        </div>'''
c=src.count(old); assert c==1,"count %d"%c
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
