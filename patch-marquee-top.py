#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
marquee='''<body>
<div style="position:sticky;top:0;z-index:9999;background:#b3001b;color:#fff;overflow:hidden;padding:10px 0;border-bottom:3px solid #ffd54f">
<div style="display:inline-block;white-space:nowrap;font-size:19px;font-weight:900;animation:madina-marquee 22s linear infinite">
⏰ TIME SALE! 毎週金曜 11:00〜14:00 ビリヤニ 800円（33% OFF・安城店・持ち帰りのみ）　🍛 毎週日曜 バターチキン 790円（28% OFF）　🕌 金曜ビュッフェ 1,300円　🎉 土曜 豊田店スペシャルビュッフェ 1,390円　
⏰ TIME SALE! Friday Biryani 800 yen (33% OFF)　Sunday Butter Chicken 790 yen (28% OFF)　
</div></div>
<style>@keyframes madina-marquee{from{transform:translateX(100vw)}to{transform:translateX(-100%)}}</style>'''
assert src.count('<body>')==1
src=src.replace('<body>',marquee)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
