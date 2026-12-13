#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
css='<style>[data-lang="id"]{display:none!important}</style>\n'
if css not in src: src=src.replace('</body>',css+'</body>',1)
src=src.replace('バターチキン <s>1,090円</s> 790円（28% OFF）','バターチキン <s>1,090円</s> 790円（28% OFF）<br>チキンビリヤニ <s>1,090円</s> 890円')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
