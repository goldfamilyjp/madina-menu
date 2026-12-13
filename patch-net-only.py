#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=src.replace('チキンビリヤニ <s>1,090円</s> 890円','チキンビリヤニ <s>1,090円</s> 890円<br><span style="font-size:15px;color:#ffd54f">ネット注文のみ / Net Order Only</span>')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
