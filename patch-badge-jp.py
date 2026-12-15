import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('プレーン�バターナン1枚無料','プレーン バターナン1枚無料')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
