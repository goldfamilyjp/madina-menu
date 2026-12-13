#!/usr/bin/env python3
import sys,re
path=sys.argv[1]
lines=open(path,encoding='utf-8').readlines()
lines=[l for l in lines if 'names=d===0?["Butter Chicken"]' not in l]
open(path,'w',encoding='utf-8').writelines(lines)
print('patched OK')
