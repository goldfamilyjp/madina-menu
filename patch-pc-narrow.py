import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
s=s.replace('.wrap,.popular,.find-wrap,.catnav-inner{max-width:920px;','.wrap,.popular,.find-wrap,.catnav-inner{max-width:780px;')
open(p,'w',encoding='utf-8').write(s); print('patched OK')
