#!/usr/bin/env python3
import sys,re
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
for m in ['popclean','popdup','popdup2','popdup3']:
    src=re.sub(r'<script>/\*'+m+r'\*/.*?</script>\n','',src)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
