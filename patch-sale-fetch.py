import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('https://goldfamilyjp.github.io/madina-supershop/products.json','https://shop.goldfamily.jp/products.json')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
