#!/usr/bin/env python3
import sys,re
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=re.sub(r'<div style="position:sticky;top:0;z-index:9999;background:#b3001b.*?</div></div>\n','',src,flags=re.S,count=1)
open(path,'w',encoding='utf-8').write(src)
print('patched OK', 'タイムセール！毎週金曜' in src)
