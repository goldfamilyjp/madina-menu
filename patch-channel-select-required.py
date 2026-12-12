#!/usr/bin/env python3
"""No default channel: customer must select WhatsApp / LINE / Email."""
import sys
path=sys.argv[1]
src=open(path,encoding='utf-8').read()
def rep(old,new,n=1):
    global src
    c=src.count(old); assert c==n,"count %d for %s"%(c,old[:70]); src=src.replace(old,new)
rep('var orderChannel = "wa";','var orderChannel = null; /* customer must select: wa | line | mail */')
rep('id="ch-wa" role="tab" aria-selected="true"','id="ch-wa" role="tab" aria-selected="false"')
rep('<label>注文の送信方法<span class="bi-en">Send My Order Via</span></label>',
    '<label>注文の送信方法（必須）<span class="bi-en">Send My Order Via — Please Select</span></label>')
old='''        if (!branch){ closeCart(); requireBranch(); return; }'''
new='''        if (!branch){ closeCart(); requireBranch(); return; }
        if (!orderChannel){
          alert("送信方法を選んでください（WhatsApp / LINE / Email）。\\nPlease select how to send your order: WhatsApp, LINE or Email.\\nPilih cara kirim: WhatsApp, LINE atau Email.");
          var chEl = byId("ch-wa"); if (chEl && chEl.scrollIntoView) chEl.scrollIntoView({behavior:"smooth", block:"center"});
          return;
        }'''
rep(old,new)
open(path,'w',encoding='utf-8').write(src)
print('patched OK',path)
