#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
for a,b in [
 ('毎週土曜 安城店・豊田店 スペシャルビュッフェ','毎週土曜 豊田店 スペシャルビュッフェ'),
 ('Every Saturday Anjo & Toyota Special Buffet','Every Saturday Toyota Special Buffet'),
 ('Setiap Sabtu Anjo & Toyota Buffet Spesial','Setiap Sabtu Toyota Buffet Spesial'),
 ('土曜 安城店・豊田店','土曜 豊田店'),
 ('Saturday Anjo & Toyota: Special Buffet','Saturday Toyota: Special Buffet'),
 ('Sabtu Anjo & Toyota: Buffet Spesial','Sabtu Toyota: Buffet Spesial'),
 ('madina-marquee 32s','madina-marquee 26s'),
]:
    src=src.replace(a,b)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
