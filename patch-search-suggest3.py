import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
old='var VA_ITEMS = '
assert old in s
s=s.replace(old,'var VA_ITEMS = window.VA_ITEMS = ',1)
open(p,'w',encoding='utf-8').write(s); print('patched OK')
