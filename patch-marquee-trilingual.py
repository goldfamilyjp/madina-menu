#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
old="""⏰ TIME SALE! 毎週金曜 11:00〜14:00 ビリヤニ 800円（33% OFF・安城店・持ち帰りのみ）　🍛 毎週日曜 バターチキン 790円（28% OFF）　🕌 金曜ビュッフェ 1,300円　🎉 土曜 豊田店スペシャルビュッフェ 1,390円　
⏰ TIME SALE! Friday Biryani 800 yen (33% OFF)　Sunday Butter Chicken 790 yen (28% OFF)　"""
new="""⏰ タイムセール！毎週金曜 11:00〜14:00 安城店 ビリヤニ 800円（33% OFF・持ち帰りのみ）・金曜ビュッフェ 1,300円　🎉 毎週土曜 安城店・豊田店 スペシャルビュッフェ 1,390円　🍛 毎週日曜 バターチキン 790円（28% OFF）　
⏰ TIME SALE! Every Friday 11:00-14:00 Anjo Biryani 800 yen (33% OFF, takeout only) / Friday Buffet 1,300 yen　Every Saturday Anjo & Toyota Special Buffet 1,390 yen　Every Sunday Butter Chicken 790 yen (28% OFF)　
⏰ PROMO! Setiap Jumat 11:00-14:00 Anjo Biryani 800 yen (33% OFF, bawa pulang) / Buffet Jumat 1,300 yen　Setiap Sabtu Anjo & Toyota Buffet Spesial 1,390 yen　Setiap Minggu Butter Chicken 790 yen (28% OFF)　"""
assert src.count(old)==1, src.count(old)
src=src.replace(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
