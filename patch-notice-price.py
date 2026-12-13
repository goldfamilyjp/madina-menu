#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('バターチキン 790円（28% OFF）','バターチキン <s>1,090円</s> 790円（28% OFF）')
src=src.replace('ビリヤニ 800円（33% OFF）','ビリヤニ <s>1,190円</s> 800円（33% OFF）')
src=src.replace('Butter Chicken 790 yen (28% OFF)','Butter Chicken <s>1,090 yen</s> 790 yen (28% OFF)')
src=src.replace('Biryani 800 yen','Biryani <s>1,190 yen</s> 800 yen')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
