#!/usr/bin/env python3
import sys,re
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
src=re.sub(r'<script>/\*popprice\*/.*?</script>\n','',src)
src=re.sub(r'<script>/\*badgeunify\*/.*?</script>\n','',src)
open(path,'w',encoding='utf-8').write(src)
print('patched OK')
