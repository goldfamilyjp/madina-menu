import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('/*saleadmin-off*/if(false)fetch','/*saleadmin-on*/fetch',1)
s=re.sub(r'<script>/\*canceloffers\*/.*?</script>','',s,flags=re.S)
# orig price capture from DOM before sale replace
s=s.replace('var p=f.querySelector(".price");if(p)p.innerHTML=',
'var p=f.querySelector(".price");if(p&&!p.dataset.orig)p.dataset.orig=p.textContent;if(p)p.innerHTML=',1)
s=s.replace('(window.__orig&&window.__orig[id]?window.__orig[id].toLocaleString():"")','(p.dataset.orig||"")')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
