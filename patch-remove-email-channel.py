#!/usr/bin/env python3
"""Restaurant order: WhatsApp/LINE only, no Email (email stays in Supershop)."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
def rep(old,new,n=1):
    global src
    c=src.count(old); assert c==n,"count %d for %s"%(c,old[:70]); src=src.replace(old,new)
rep('id="ch-mail" role="tab" aria-selected="false" onclick="setChannel(\'mail\')"',
    'id="ch-mail" role="tab" aria-selected="false" style="display:none" onclick="setChannel(\'mail\')"')
rep('alert("送信方法を選んでください（WhatsApp / LINE / Email）。\\nPlease select how to send your order: WhatsApp, LINE or Email.\\nPilih cara kirim: WhatsApp, LINE atau Email.");',
    'alert("送信方法を選んでください（WhatsApp / LINE）。\\nPlease select how to send your order: WhatsApp or LINE.\\nPilih cara kirim: WhatsApp atau LINE.");')
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
