import sys, re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
pat=r'if \(channel === "line"\)\{.*?window\.open\("https://line\.me/ti/p/arHUoKCEv0", "_blank"\);\s*\}'
new='if (channel === "line"){ window.open("https://line.me/R/share?text=" + encodeURIComponent(r.waText), "_blank"); }'
s,n=re.subn(pat,new,s,count=1,flags=re.S)
assert n==1, n
open(p,'w',encoding='utf-8').write(s); print('patched OK')
