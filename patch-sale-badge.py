import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('p.innerHTML="<s style=color:#888>"+(p.dataset.orig||"")+"円</s> <b style=color:red>"+price.toLocaleString()+"円</b> <small>税込</small>"',
'p.innerHTML="<span style=\\"background:#b3001b;color:#fff;font-weight:900;padding:3px 8px;border-radius:999px;font-size:12px\\">"+badge+"</span> <s style=color:#888>"+(p.dataset.orig||"").replace(/[^0-9,]/g,"")+"円</s> <b style=color:red>"+price.toLocaleString()+"円</b> <small>税込</small>"',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
