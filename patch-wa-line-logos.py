#!/usr/bin/env python3
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
wa='<svg width="34" height="34" viewBox="0 0 24 24" fill="#fff" style="vertical-align:middle;margin-right:8px"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.9-1.2-4.7-4.1-4.9-4.3-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.3 1.5 2.6 1.6.3.1.5.1.7-.1l1-1.2c.2-.3.4-.2.7-.1l2.1 1c.3.2.5.3.6.4 0 .1 0 .7-.2 1.3z"/></svg>'
line='<svg width="34" height="34" viewBox="0 0 24 24" style="vertical-align:middle;margin-right:8px"><rect x="2" y="2" width="20" height="20" rx="5" fill="#fff"/><text x="12" y="16" text-anchor="middle" font-size="8" font-weight="900" fill="#06C755" font-family="Arial">LINE</text></svg>'
old1='">WhatsAppで注文'
new1='">'+wa+'WhatsAppで注文'
old2='">LINEで注文'
new2='">'+line+'LINEで注文'
assert src.count(old1)==1 and src.count(old2)==1
src=src.replace(old1,new1).replace(old2,new2)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
