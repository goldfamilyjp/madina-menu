#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('🕌 毎週金曜 11:00〜14:00 Friday Special Biryani','<span style="display:inline-block;background:#6a1b9a;color:#fff;font-size:24px;font-weight:900;padding:8px 18px;border-radius:999px">🕌 FRIDAY TIME SALE / 金曜タイムセール</span><br>毎週金曜 11:00〜14:00 Friday Special Biryani')
src=src.replace('🍛 毎週日曜 Sunday Butter Chicken Offer','<span style="display:inline-block;background:#b3001b;color:#fff;font-size:24px;font-weight:900;padding:8px 18px;border-radius:999px">🍛 SUNDAY TIME SALE / 日曜タイムセール</span><br>毎週日曜 Sunday Butter Chicken Offer')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
